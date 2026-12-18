#!/usr/bin/env python3
"""Modo verbatim da forja-vsl: reescreve uma VSL do swipe trecho a trecho com a sequência de prompts do autor do método.

Uma conversa por modelo, nesta ordem:
  1. papel (prompt 01) e exemplo (prompt 02) do usuário, intactos, com a resposta em cache (a mesma da forja-ads)
  2. a VSL doadora limpa (sem marcações de tempo) -> estrutura invisível (prompt 03, intacto)
  3. modelagem (prompt 04, intacto) com {DADOS} = ficha de VSL + parágrafo de entrega (10-vsl-entrega.md),
     que pede só o trecho 1
  4. um pedido curto por trecho seguinte (11-vsl-proximo.md)
  5. portões em código depois de cada trecho, todos num pedido só, no máximo 2 passadas, devolvendo só o trecho:
     tamanho (piso -15%, teto +20% sobre o trecho da doadora), posição (produto e mecanismos fora do lugar),
     dinheiro (lista branca da ficha; nenhum valor antes da oferta), forma (scan da forja-ads; nos trechos de oferta
     e fechamento, dinheiro, CTA, escassez e "o programa" ficam liberados) e vocabulário da doadora
  6. conferência no fim (12-vsl-conferir.md): o modelo lista o que não está na ficha, sem reescrever;
     o código insere [CONFIRMAR: ...] depois da frase
Sem critique, sem polish, sem checagem de fato.

As chamadas aos modelos (Sonnet pelo Claude Code, DeepSeek pela API, GPT pelo Codex) vêm do modelar.py da forja-ads,
importado sem alteração. O modo de anúncio não muda.

Uso:
  modelar_vsl.py --doadora VSL-SAU-017 --ficha ficha.md --pasta saida/ --motor claude|deepseek|codex
                 [--copy arquivo.md] [--cortes 02:36,05:03] [--revelacao 11:07] [--oferta 11:07]
                 [--folga "3=0.6"] [--alvo "5=900"] [--uma-vez] [--so-estrutura] [--refazer]

Ficha (tópicos secos; linhas que o código lê):
  Só a partir da revelação: nome do produto, marca, ...
  Fora do trecho 1: nome do mecanismo, ...
  Não usar: vocabulário da doadora, ...
  Valores permitidos: R$ 597; 12x de R$ 30,72; ...
"""
import argparse, json, pathlib, re, subprocess, sys, time, unicodedata

AQUI = pathlib.Path(__file__).resolve().parent.parent          # forja-vsl/verbatim
PROMPTS_VSL = AQUI / "prompts"
# instalação padrão primeiro; depois as pastas vizinhas desta skill
FA_BIN = next((p for p in (pathlib.Path.home() / ".claude/skills/forja-ads/modelagem/bin",
                           AQUI.parents[1] / "forja-ads/modelagem/bin",)
               if (p / "modelar.py").exists()), None)
SWIPE = next((p for p in (pathlib.Path.home() / ".claude/skills/swipe-vsl/swipe",
                          AQUI.parents[1] / "swipe-vsl/swipe",
                          AQUI.parent / "swipe",  # cópia do swipe dentro da própria skill (repositório)
)
              if (p / "_selecao.md").exists()), None)
if FA_BIN is None or SWIPE is None:
    sys.exit("erro: forja-ads/modelagem/bin ou swipe-vsl/swipe não encontrados")
sys.path.insert(0, str(FA_BIN))
import modelar as M  # noqa: E402  (chamadas, cache da abertura, limpeza, scan e Slop)


class _Sub:
    """Texto longo demora mais: o mesmo subprocess do modelar.py, com tempo limite de 30 minutos."""
    TimeoutExpired = subprocess.TimeoutExpired
    PIPE = subprocess.PIPE

    @staticmethod
    def run(*a, **k):
        if "timeout" in k:
            k["timeout"] = max(k["timeout"], 1800)
        return subprocess.run(*a, **k)


M.subprocess = _Sub

PISO, TETO = 0.15, 0.20
TS = re.compile(r"^\[(\d{1,2}):(\d{2})(?::(\d{2}))?\]\s*")
LIBERADOS_OFERTA = {"dinheiro", "CTA nua", "escassez sem dossiê", "destino como produto"}
MAX_PALAVRAS_EXTRACAO = 4500


# ---------- doadora ----------

def seg(mm, ss, hh=None):
    return int(mm) * 60 + int(ss) if hh is None else int(mm) * 3600 + int(ss) * 60 + int(hh)


def ts_txt(s):
    return f"{s // 60:02d}:{s % 60:02d}"


def ficha_swipe(cod):
    achado = sorted(SWIPE.glob(f"*/{cod}-*.md")) or sorted(SWIPE.glob(f"*/{cod}.md"))
    if not achado:
        sys.exit(f"erro: {cod} não está em {SWIPE}")
    return achado[0].read_text(encoding="utf-8")


def roteiro_da_ficha(txt):
    """Tradução PT-BR (quando a VSL é de outra língua) ou o script completo; sem cercas de código."""
    for titulo in (r"#+ Tradução PT-BR", r"#+ (\d+\. )?Script completo"):
        m = re.search(rf"^{titulo}[^\n]*\n(.*?)(?=^## |\Z)", txt, re.M | re.S)
        if m:
            corpo = m.group(1)
            if titulo.startswith("#+ (") and "### Tradução PT-BR" in corpo:
                corpo = corpo.split("### Tradução PT-BR")[0]
            corpo = re.sub(r"^```[a-zA-Z]*\s*$", "", corpo, flags=re.M).strip()
            if len(corpo.split()) > 300:
                return corpo
    sys.exit("erro: a ficha não tem tradução PT-BR nem script completo com texto")


def posicoes_dos_blocos(txt):
    """Da tabela do diagnóstico: {número do bloco: (início, fim)} em segundos."""
    pos = {}
    for m in re.finditer(r"^\|\s*(\d)\s*\|[^|]*\|[^|]*\|\s*(\d{1,2}):(\d{2})\s*a\s*(\d{1,2}):(\d{2})", txt, re.M):
        pos[int(m.group(1))] = (seg(m.group(2), m.group(3)), seg(m.group(4), m.group(5)))
    return pos


def linhas_com_tempo(roteiro):
    """[(segundo ou None, texto sem marcação)]"""
    out = []
    for l in roteiro.splitlines():
        l = l.strip()
        if not l:
            continue
        m = TS.match(l)
        out.append((seg(*[g for g in m.groups() if g is not None]) if m else None, TS.sub("", l)))
    return out


def palavras(t):
    return len(t.split())


def fatiar(linhas, cortes, minimo=250, alvo=550, maximo=700):
    """Trechos de 400 a 700 palavras, cortados nas posições dos blocos quando há marcação de tempo."""
    tem_tempo = any(s is not None for s, _ in linhas)
    grupos, atual = [], []
    for s, t in linhas:
        if atual and tem_tempo and s is not None and s in cortes:
            grupos.append(atual)
            atual = []
        atual.append((s, t))
    if atual:
        grupos.append(atual)
    if not tem_tempo:  # sem marcação: parágrafos
        grupos = [[x] for x in linhas]
    # divide o que passou do máximo, no ponto mais perto do alvo
    fatias = []
    for g in grupos:
        while sum(palavras(t) for _, t in g) > maximo:
            total, acc, corte = sum(palavras(t) for _, t in g), 0, 1
            partes = max(2, round(total / alvo))
            meta = total / partes
            for i, (_, t) in enumerate(g):
                acc += palavras(t)
                if acc >= meta:
                    corte = i + 1
                    break
            fatias.append(g[:corte])
            g = g[corte:]
        fatias.append(g)
    # junta o que ficou curto demais com o vizinho de trás (ou da frente, no primeiro), sem cruzar um corte forçado
    juntas = []
    for f in fatias:
        n = sum(palavras(t) for _, t in f)
        inicio = f[0][0]
        forcado = tem_tempo and inicio in cortes.get("forcados", set()) if isinstance(cortes, dict) else False
        if juntas and n < minimo and not forcado and sum(palavras(t) for _, t in juntas[-1]) + n <= maximo + 150:
            juntas[-1] = juntas[-1] + f
        else:
            juntas.append(f)
    if len(juntas) > 1 and sum(palavras(t) for _, t in juntas[0]) < minimo:
        juntas[1] = juntas[0] + juntas[1]
        juntas.pop(0)
    return juntas


# ---------- ficha ----------

def lista(ficha, rotulo):
    m = re.search(rf"^\W*{rotulo}\s*:\s*(.+)$", ficha, re.I | re.M)
    if not m:
        return []
    return [x.strip().rstrip(".") for x in re.split(r"[;,](?![^()]*\))", m.group(1)) if x.strip()]


def sem_acento(t):
    return unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode()


def sem_acento_caixa(t):
    return unicodedata.normalize("NFD", t).encode("ascii", "ignore").decode()


def presentes(texto, termos):
    # Nome próprio (termo que começa com maiúscula) só casa com maiúscula: "Sono no Berço" (produto)
    # não pode barrar "sono no berço" dito em frase comum. Termo minúsculo casa em qualquer caixa.
    c, cc = sem_acento(texto), sem_acento_caixa(texto)
    achou = []
    for t in termos:
        if t[:1].isupper():
            ok = re.search(r"(?<!\w)" + re.escape(sem_acento_caixa(t)) + r"(?!\w)", cc)
        else:
            ok = re.search(r"(?<!\w)" + re.escape(sem_acento(t)) + r"(?!\w)", c)
        if ok:
            achou.append(t)
    return achou


DINHEIRO = re.compile(r"R\$ ?\d[\d.]*(?:,\d{2})?|\b\d[\d.,]* ?(?:mil )?(?:reais|euros?|d[óo]lares)\b|\b\d+ ?x (?:de )?R\$ ?\d[\d.]*(?:,\d{2})?", re.I)


def chave_valor(v):
    return re.sub(r"[^\d]", "", v.split("R$")[-1]) if "R$" in v else re.sub(r"[^\d]", "", v)


def valores_fora(texto, permitidos):
    ok = {chave_valor(v) for p in permitidos for v in DINHEIRO.findall(p) or [p]}
    ok |= {k.rstrip("0") for k in ok if k.endswith("00")}  # R$ 597 e R$ 597,00 são o mesmo valor
    fora = []
    for v in DINHEIRO.findall(texto):
        k = chave_valor(v)
        if k not in ok and k.rstrip("0") not in ok:
            fora.append(v.strip())
    return fora


NUM_PALAVRA = r"(?:dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|quinze|vinte|trinta|quarenta|cinquenta|cem|mil)"
UNIDADES = r"(?:horas?|noites?|dias?|semanas?|meses|mês|minutos?|anos?|vezes|mães|famílias|clientes|pessoas|despertares)"


def numeros_e_nomes_fora(texto, ficha):
    """Lista para o relatório (não reescreve): número com unidade e nome próprio que a ficha não traz."""
    f = sem_acento(ficha)
    nums = set()
    for m in re.finditer(rf"\b(\d[\d.,]*|{NUM_PALAVRA})\s+{UNIDADES}\b", texto, re.I):
        if sem_acento(m.group(0)) not in f and sem_acento(m.group(1)) not in f:
            nums.add(m.group(0))
    nomes = set()
    for m in re.finditer(r"(?<![.!?:]\s)(?<!^)(?<!\n)\b([A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]{2,})\b", texto):
        if sem_acento(m.group(1)) not in f:
            nomes.add(m.group(1))
    return sorted(nums), sorted(nomes)


# ---------- texto ----------

def limpar(t):
    t, trocas = M.limpar(t)
    t = re.sub(r"(?m)^\s*\[(\d{1,2}:\d{2})\]\s*", "", t)
    t = re.sub(r"(?mi)^\s*(\[?BLOCO[^\n]*\]?|TRECHO \d+[^\n]*|Trecho \d+[^\n]*:)\s*$", "", t)
    t = re.sub(r"(?m)^#+\s*", "", t)
    t = re.sub(r"(?m)^\s*[-*•]\s+", "", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip(), trocas


def prompt_vsl(nome, **campos):
    t = (PROMPTS_VSL / nome).read_text(encoding="utf-8").strip()
    for k, v in campos.items():
        t = t.replace("{" + k + "}", str(v))
    return t


def achados_forma(texto, liberar):
    return [a for a in M.achados(texto) if a.split(":", 1)[0] not in liberar]


# ---------- principal ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doadora", required=True, help="código do swipe-vsl (ex.: VSL-SAU-017) ou nome, com --copy")
    ap.add_argument("--copy", default="", help="arquivo com o roteiro da doadora, no lugar da ficha do swipe")
    ap.add_argument("--ficha", default="")
    ap.add_argument("--pasta", required=True)
    ap.add_argument("--motor", choices=["claude", "deepseek", "codex"], default="claude")
    ap.add_argument("--modelo-claude", default="sonnet")
    ap.add_argument("--modelo-deepseek", default="deepseek-flash")
    ap.add_argument("--modelo-gpt", default="gpt-5.6-sol")
    ap.add_argument("--esforco-gpt", default="low")
    ap.add_argument("--cortes", default="", help="mm:ss separados por vírgula; padrão: início de cada bloco da tabela")
    ap.add_argument("--revelacao", default="", help="mm:ss em que a doadora nomeia o produto; padrão: início do bloco 8")
    ap.add_argument("--oferta", default="", help="mm:ss do início da oferta; padrão: início do bloco 8")
    ap.add_argument("--revelacao-trecho", type=int, default=0, help="sem marcação de tempo: trecho da revelação")
    ap.add_argument("--oferta-trecho", type=int, default=0, help="sem marcação de tempo: primeiro trecho da oferta")
    ap.add_argument("--folga", action="append", default=[], help='"N=0.6": teto do trecho N (padrão 0.2)')
    ap.add_argument("--alvo", action="append", default=[], help='"N=palavras": alvo do trecho N')
    ap.add_argument("--uma-vez", action="store_true", help="braço de controle: a VSL inteira numa mensagem só")
    ap.add_argument("--so-estrutura", action="store_true", help="passo 0: só a extração")
    ap.add_argument("--refazer", action="store_true")
    ap.add_argument("--plano", action="store_true", help="só mostra os trechos, sem chamar modelo")
    a = ap.parse_args()

    M.MOTOR, M.MODELO_CLAUDE, M.MODELO = a.motor, a.modelo_claude, a.modelo_deepseek
    M.MODELO_GPT, M.ESFORCO_GPT = a.modelo_gpt, a.esforco_gpt
    M.KEY = M.chave() if a.motor == "deepseek" else None
    nome_modelo = {"deepseek": M.MODELO, "claude": M.MODELO_CLAUDE, "codex": M.MODELO_GPT}[a.motor]
    pasta = pathlib.Path(a.pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    t_ini = time.time()

    # doadora
    if a.copy:
        txt_ficha, roteiro = "", pathlib.Path(a.copy).read_text(encoding="utf-8")
    else:
        txt_ficha = ficha_swipe(a.doadora)
        roteiro = roteiro_da_ficha(txt_ficha)
    linhas = linhas_com_tempo(roteiro)
    limpo = "\n".join(t for _, t in linhas)
    blocos = posicoes_dos_blocos(txt_ficha)
    tempos = sorted({s for s, _ in linhas if s is not None})

    def perto(s):  # o tempo de linha mais próximo de s
        return min(tempos, key=lambda x: abs(x - s)) if tempos else None

    def mmss(v):
        return seg(*v.split(":")) if v else None

    rev = mmss(a.revelacao) or (blocos.get(8, (None,))[0])
    ofe = mmss(a.oferta) or (blocos.get(8, (None,))[0])
    cortes = {perto(mmss(c)) for c in a.cortes.split(",") if c.strip()} if a.cortes else \
             {perto(ini) for ini, _ in blocos.values() if ini}
    forcados = {perto(x) for x in (rev, ofe, blocos.get(9, (None,))[0]) if x is not None and tempos}
    cortes = {c for c in cortes | forcados if c}
    cortes_d = dict.fromkeys(cortes, True)
    cortes_d["forcados"] = forcados
    trechos = [[(None, limpo)]] if a.uma_vez else fatiar(linhas, cortes_d)
    T = len(trechos)

    def faixa(f):
        ss = [s for s, _ in f if s is not None]
        return f"{ts_txt(ss[0])} a {ts_txt(ss[-1])}" if ss else "-"

    def idx_de(s, por_trecho):
        if por_trecho:
            return por_trecho
        if s is None or not tempos:
            return 0
        alvo_s = perto(s)
        for i, f in enumerate(trechos, 1):
            if any(x == alvo_s for x, _ in f):
                return i
        return 0

    i_rev = 1 if a.uma_vez else idx_de(rev, a.revelacao_trecho)
    i_ofe = 1 if a.uma_vez else idx_de(ofe, a.oferta_trecho)
    folgas = {int(k): float(v) for k, v in (x.split("=") for x in a.folga)}
    alvos = {int(k): int(v) for k, v in (x.split("=") for x in a.alvo)}
    textos_doadora = ["\n".join(t for _, t in f) for f in trechos]

    plano = [f"# Plano de trechos de {a.doadora} ({nome_modelo})", "",
             f"Doadora limpa: {palavras(limpo)} palavras, {T} trechos. Revelação no trecho {i_rev or '?'}, oferta a partir do trecho {i_ofe or '?'}.", "",
             "| Trecho | Tempo na doadora | Palavras | Alvo | Faixa aceita |", "|---|---|---|---|---|"]
    for i, t in enumerate(textos_doadora, 1):
        al = alvos.get(i, palavras(t))
        plano.append(f"| {i} | {faixa(trechos[i - 1])} | {palavras(t)} | {al} | {int(al * (1 - PISO))} a {int(al * (1 + folgas.get(i, TETO)))} |")
    M.salvar(pasta, "PLANO-TRECHOS.md", "\n".join(plano))
    print("\n".join(plano))
    if a.plano:
        return

    # ficha
    ficha = pathlib.Path(a.ficha).read_text(encoding="utf-8").strip() if a.ficha else ""
    if not ficha and not a.so_estrutura:
        sys.exit("erro: falta --ficha")
    so_depois = lista(ficha, "Só a partir da revelação")
    fora_lead = lista(ficha, "Fora do trecho 1")
    nao_usar = lista(ficha, "Não usar")
    permitidos = lista(ficha, "Valores permitidos")
    mc = re.search(r"^\W*Máximo de casos\s*:\s*(\d+)", ficha, re.I | re.M)
    max_casos = int(mc.group(1)) if mc else 0  # casos de cliente com [NOME] na VSL inteira; 0 = sem limite

    # abertura (01 e 02), com o cache da forja-ads
    sufixo = {"deepseek": f"-{M.MODELO}", "claude": f"-{M.MODELO_CLAUDE}", "codex": f"-{M.MODELO_GPT}"}[a.motor]
    cache = M.AQUI / "cache" / f"abertura{sufixo}.json"
    p1, p2 = M.prompt("01-papel.md"), M.prompt("02-exemplo.md")
    salvo = json.loads(cache.read_text()) if cache.exists() else {}
    if salvo.get("p1") != p1 or salvo.get("p2") != p2:
        m = [{"role": "user", "content": p1}]
        r1 = M.chamar(m, "papel")
        r2 = M.chamar(m + [{"role": "assistant", "content": r1}, {"role": "user", "content": p2}], "exemplo")
        salvo = {"p1": p1, "p2": p2, "r1": r1, "r2": r2}
        cache.parent.mkdir(exist_ok=True)
        cache.write_text(json.dumps(salvo, ensure_ascii=False))
    h = [{"role": "user", "content": p1}, {"role": "assistant", "content": salvo["r1"]},
         {"role": "user", "content": p2}, {"role": "assistant", "content": salvo["r2"]}]
    if a.motor == "claude":
        M.chamar_claude(h[:-1], "abertura")
        M.SESSOES[M._chave(h)] = M.SESSOES[M._chave(h[:-1]) + ":sid"]

    # extração (03): a doadora inteira até 4.500 palavras; acima disso, o 03 por parte
    guardada = AQUI / f"estruturas{sufixo}" / f"{a.doadora}.md"
    partes = [limpo]
    if palavras(limpo) > MAX_PALAVRAS_EXTRACAO:
        n = -(-palavras(limpo) // 4000)
        ls = limpo.splitlines()
        tam = -(-len(ls) // n)
        partes = ["\n".join(ls[i:i + tam]) for i in range(0, len(ls), tam)]
    estruturas = []
    reaproveitar = guardada.exists() and not a.refazer and a.motor == "deepseek"
    if reaproveitar:
        salvas = guardada.read_text(encoding="utf-8").split("\n\n<!-- parte -->\n\n")
        if len(salvas) == len(partes):
            for p, e in zip(partes, salvas):
                h += [{"role": "user", "content": M.prompt("03-extrair.md", ANUNCIO=p)}, {"role": "assistant", "content": e}]
            estruturas = salvas
            M.LOG.append(f"estrutura: reaproveitada de {guardada.name}")
    if not estruturas:
        for i, p in enumerate(partes, 1):
            conteudo = p if len(partes) == 1 else f"[Parte {i} de {len(partes)} da mesma VSL]\n\n{p}"
            h += [{"role": "user", "content": M.prompt("03-extrair.md", ANUNCIO=conteudo)}]
            e = M.chamar(h, f"estrutura {i}/{len(partes)}")
            h += [{"role": "assistant", "content": e}]
            estruturas.append(e)
        guardada.parent.mkdir(exist_ok=True)
        guardada.write_text("\n\n<!-- parte -->\n\n".join(estruturas), encoding="utf-8")
    estrutura = "\n\n".join(estruturas)
    M.salvar(pasta, f"{a.doadora}-estrutura.md",
             f"# Estrutura invisível de {a.doadora} ({nome_modelo})\n\n{estrutura}")
    ultima = [l for l in limpo.splitlines() if palavras(l) >= 4][-1]
    cobertura = "sim" if sem_acento(" ".join(ultima.split()[:4])) in sem_acento(estrutura) else "não encontrada"
    if a.so_estrutura:
        resumo = [f"# Passo 0: extração de {a.doadora} ({nome_modelo})", "",
                  f"- Doadora limpa: {palavras(limpo)} palavras, {len(partes)} parte(s)",
                  f"- Estrutura: {palavras(estrutura)} palavras",
                  f"- Última frase da doadora na estrutura: {cobertura}",
                  f"- Tempo total: {time.time() - t_ini:.0f}s", "", "## Chamadas", *[f"- {l}" for l in M.LOG]]
        M.salvar(pasta, "PASSO-0.md", "\n".join(resumo))
        print("\n".join(resumo))
        return

    # trechos
    saidas, relatorio = [], []
    for i, doador in enumerate(textos_doadora, 1):
        if i == 1:
            entrega = prompt_vsl("10-vsl-entrega.md", TOTAL=T, TRECHO=doador) if not a.uma_vez else \
                prompt_vsl("10-vsl-entrega-inteira.md")
            h += [{"role": "user", "content": M.prompt("04-modelar.md", DADOS=ficha + "\n\n" + entrega)}]
        else:
            h += [{"role": "user", "content": prompt_vsl("11-vsl-proximo.md", N=i, TOTAL=T, TRECHO=doador)}]
        texto, trocas = limpar(M.chamar(h, f"trecho {i}/{T}"))
        h += [{"role": "assistant", "content": texto}]
        al = alvos.get(i, palavras(doador))
        lo, hi = int(al * (1 - PISO)), int(al * (1 + folgas.get(i, TETO)))
        na_oferta = i_ofe and i >= i_ofe
        passes = 0

        def problemas(t):
            pr = []
            n = palavras(t)
            if True:
                if n < lo:
                    pr.append(f"O trecho ficou com {n} palavras e o trecho do exemplo tem {al}. Escreva com pelo menos {lo} "
                              "palavras, seguindo movimento por movimento o trecho do exemplo, sem pular nenhum.")
                elif n > hi:
                    pr.append(f"O trecho ficou com {n} palavras, acima do limite de {hi}. Corte o que só enche: repetição, "
                              "explicação a mais, frase que repete a anterior.")
            if not a.uma_vez:
                fora = (presentes(t, so_depois) if i_rev and i < i_rev else []) + (presentes(t, fora_lead) if i == 1 else [])
                if fora:
                    pr.append("Ainda não é hora de citar: " + ", ".join(dict.fromkeys(fora)) +
                              ". Tire do trecho sem trocar por outro nome; deixe a curiosidade.")
                if i_ofe and i < i_ofe and DINHEIRO.search(t):
                    pr.append("Nenhum valor em dinheiro antes da oferta: tire " + ", ".join(DINHEIRO.findall(t)) + ".")
            casos = sum(s.count("[NOME]") for s in saidas) + t.count("[NOME]")
            if max_casos and casos > max_casos and t.count("[NOME]"):
                pr.append(f"A VSL inteira pode ter no máximo {max_casos} casos de cliente com [NOME]; com este trecho são {casos}. "
                          "Junte ou corte casos neste trecho, sem trocar por outro tipo de prova.")
            vf = valores_fora(t, permitidos) if (a.uma_vez or na_oferta) else []
            if vf:
                pr.append("Só estes valores podem aparecer: " + "; ".join(permitidos) + ". Tire ou troque: " + ", ".join(vf) + ".")
            voc = presentes(t, nao_usar)
            if voc:
                pr.append("Estas palavras são do exemplo e não da minha oferta: " + ", ".join(voc) + ". Troque pelo equivalente da oferta ou corte.")
            ruins = achados_forma(t, LIBERADOS_OFERTA if (na_oferta or a.uma_vez) else set())
            if ruins:
                pr.append("Regras de forma quebradas nestes pontos: " + "; ".join(ruins) +
                          ". Oposição \"não é X, é Y\" e variantes viram afirmação direta do que a coisa é; fórmula batida, "
                          "palavra-vício, CTA nua ou dinheiro saem ou viram frase concreta.")
            return pr

        pr = problemas(texto)
        while pr and passes < 2:
            passes += 1
            alvo_txt = "a VSL inteira" if a.uma_vez else f"o trecho {i}"
            pedido = (f"Ajuste {alvo_txt} que você acabou de escrever:\n- " + "\n- ".join(pr) +
                      f"\nNão mexa no resto. Devolva só o texto falado d{'a VSL inteira' if a.uma_vez else 'o trecho ' + str(i)}, sem comentário.")
            h += [{"role": "user", "content": pedido}]
            texto, t2 = limpar(M.chamar(h, f"trecho {i} ajuste {passes}"))
            trocas += t2
            h += [{"role": "assistant", "content": texto}]
            pr = problemas(texto)
        saidas.append(texto)
        relatorio.append((i, faixa(trechos[i - 1]), palavras(doador), al, palavras(texto), passes, pr, trocas))
        print(f"trecho {i}/{T}: {palavras(texto)} palavras (doadora {palavras(doador)}), {passes} ajuste(s), pendências {len(pr)}", flush=True)

    # conferência (lista, sem reescrever)
    h += [{"role": "user", "content": prompt_vsl("12-vsl-conferir.md")}]
    lista_conf = M.chamar(h, "conferência")
    marcados, nao_achados = 0, []
    for l in lista_conf.splitlines():
        partes_l = [x.strip() for x in l.strip(" -*").split("|")]
        if len(partes_l) < 3 or not re.match(r"(trecho )?\d+", partes_l[0], re.I):
            continue
        n = int(re.search(r"\d+", partes_l[0]).group())
        frase, motivo = partes_l[1].strip('"“” '), partes_l[2]
        if 1 <= n <= len(saidas) and frase and frase in saidas[n - 1]:
            saidas[n - 1] = saidas[n - 1].replace(frase, f"{frase} [CONFIRMAR: {motivo}]", 1)
            marcados += 1
        else:
            nao_achados.append(l.strip())

    # montagem
    corpo = "\n\n".join(saidas)
    roteiro_final = [f"<!-- modo verbatim · doadora {a.doadora} · {nome_modelo} · {time.strftime('%d/%m/%Y %H:%M')} -->", ""]
    for (i, fx, *_), t in zip(relatorio, saidas):
        roteiro_final += [f"<!-- trecho {i} · doadora {fx} -->", "", t, ""]
    M.salvar(pasta, f"vsl-{a.doadora}.md", "\n".join(roteiro_final))
    M.salvar(pasta, "CONFERENCIA.md", lista_conf)

    total_d, total_t = palavras(limpo), palavras(corpo)
    nums, nomes = numeros_e_nomes_fora(corpo, ficha)
    pal = corpo.split()
    corrido = sem_acento(" ".join(pal))
    achou = [corrido.find(sem_acento(s)) for s in so_depois if s and corrido.find(sem_acento(s)) >= 0]
    prim = len(corrido[:min(achou)].split()) if achou else None
    linhas_r = [f"# Modelagem de VSL ({nome_modelo}, {time.strftime('%d/%m/%Y %H:%M')})", "",
                f"Doadora {a.doadora}: {total_d} palavras sem marcação de tempo. Texto: {total_t} palavras "
                f"({(total_t - total_d) * 100 // max(total_d, 1):+d}%). {T} trecho(s). Tempo total: {time.time() - t_ini:.0f}s.", "",
                "| Trecho | Tempo na doadora | Doadora | Alvo | Texto | Desvio | Proporção doadora | Proporção texto | Ajustes | Pendências | Travessões |",
                "|---|---|---|---|---|---|---|---|---|---|---|"]
    for (i, fx, d, al, n, ps, pr, tr) in relatorio:
        linhas_r.append(f"| {i} | {fx} | {d} | {al} | {n} | {(n - al) * 100 // max(al, 1):+d}% | {d * 100 // total_d}% | "
                        f"{n * 100 // max(total_t, 1)}% | {ps} | {' / '.join(p[:90] for p in pr) or 'nenhuma'} | {tr} |")
    n_marc = len(re.findall(r"\[(NOME|IDADE|CIDADE|NÚMERO[^\]]*)\]", corpo))
    tmp = pasta / ".corpo-vsl.md"
    tmp.write_text(corpo, encoding="utf-8")
    slop = M.slop_do_corpo(corpo, pasta, "vsl")
    tmp.unlink(missing_ok=True)
    linhas_r += ["", "## Medidas", f"- Slop do corpo: {slop}",
                 f"- Scan de forma no corpo inteiro (oferta liberada): {'; '.join(achados_forma(corpo, LIBERADOS_OFERTA)) or 'limpo'}",
                 f"- Valores em dinheiro fora da lista: {', '.join(valores_fora(corpo, permitidos)) or 'nenhum'}",
                 f"- Primeira menção do produto: {'palavra ' + str(prim) + ' de ' + str(len(pal)) + f' ({prim * 100 // len(pal)}%)' if prim is not None else 'não aparece'}",
                 f"- Marcadores [NOME]/[IDADE]/[CIDADE]/[NÚMERO...]: {n_marc}",
                 f"- [CONFIRMAR] inseridos pela conferência: {marcados}" + (f" (não localizados: {len(nao_achados)})" if nao_achados else ""),
                 f"- Números com unidade fora da ficha: {', '.join(nums) or 'nenhum'}",
                 f"- Nomes próprios fora da ficha: {', '.join(nomes) or 'nenhum'}",
                 f"- Vocabulário da doadora que ficou: {', '.join(presentes(corpo, nao_usar)) or 'nenhum'}"]
    if nao_achados:
        linhas_r += ["", "## Itens da conferência que o código não localizou no texto", *[f"- {x}" for x in nao_achados]]
    linhas_r += ["", "## Chamadas", *[f"- {l}" for l in M.LOG]]
    M.salvar(pasta, "MODELAGEM-VSL.md", "\n".join(linhas_r))
    print("\n".join(linhas_r[:6 + T + 11]))


if __name__ == "__main__":
    main()
