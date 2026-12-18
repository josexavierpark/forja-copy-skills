#!/usr/bin/env python3
"""Modo verbatim da forja-mini-vsl: reescreve uma mini-VSL do banco com a sequência de prompts do autor do método.

Uma conversa por modelo, nesta ordem:
  1. papel (01) e exemplo (02) do usuário, intactos, com a resposta em cache (a mesma da forja-ads)
  2. a doadora inteira e limpa -> estrutura invisível (03, intacto)
  3. modelagem (04, intacto) com {DADOS} = ficha mini + parágrafo de entrega (20-mini-entrega.md), que pede só o trecho 1
  4. o trecho seguinte (21-mini-proximo.md); na mini são 2 trechos, cortados no começo da oferta da doadora
  5. portões em código depois de cada trecho, num pedido só, no máximo 2 passadas, devolvendo só o trecho:
     tamanho (piso -15%, teto +20%), posição em palavras (produto, mecanismo, entregáveis), dinheiro, "Não usar",
     máximo de casos, eco do quiz (abertura e oferta), eco da doadora (7 palavras iguais), CTA no fim e o scan de forma
  6. conferência (22-mini-conferir.md): lista o que não está na ficha; o código insere [CONFIRMAR: ...]
Sem critique, sem polish, sem checagem de fato.

Usa as funções do forja-vsl/verbatim/bin/modelar_vsl.py e as chamadas do forja-ads/modelagem/bin/modelar.py,
os dois importados sem alteração.

Uso:
  modelar_mini.py --doadora MV-01 --ficha ficha.md --pasta saida/claude --motor claude|deepseek|codex
                  [--plano] [--uma-vez] [--trechos N] [--cortes 11] [--alvo-total 1100]
                  [--copy roteiro-editado.md --marcos "mecanismo=6,produto=9,oferta=11"] [--refazer]
"""
import argparse, json, pathlib, re, sys, time

AQUI = pathlib.Path(__file__).resolve().parent.parent            # forja-mini-vsl/verbatim
PROMPTS = AQUI / "prompts"
SWIPE = next((p for p in (AQUI.parent / "swipe",)
              if (p / "marcos.json").exists()), None)
FV_BIN = next((p for p in (pathlib.Path.home() / ".claude/skills/forja-vsl/verbatim/bin",
                           AQUI.parents[1] / "forja-vsl/verbatim/bin",)
               if (p / "modelar_vsl.py").exists()), None)
if SWIPE is None or FV_BIN is None:
    sys.exit("erro: forja-mini-vsl/swipe ou forja-vsl/verbatim/bin não encontrados")
sys.path.insert(0, str(FV_BIN))
import modelar_vsl as V  # noqa: E402  (ele importa o modelar.py da forja-ads)
M = V.M

PISO, TETO = V.PISO, V.TETO
LIBERADOS_OFERTA = V.LIBERADOS_OFERTA
ABERTURA = 120          # palavras em que o eco do quiz precisa aparecer
FIM_CTA = 60            # últimas palavras que precisam ter o comando
NGRAMA = 7              # sequência igual à doadora que o portão acusa
COMANDO = re.compile(r"\b(clica|clique|toca|toque|aperta|aperte|garanta|garante|entra|entre|acessa|acesse|pega|pegue|vem|venha|baixa|baixe|comeca|comece)\b")
palavras = V.palavras


# ---------- doadora ----------

def linhas_do_roteiro(txt):
    """A mesma unidade do marcos.json: linha sem tempo; linha acima de 120 palavras vira frases."""
    if "## Roteiro" in txt:
        txt = txt.split("## Roteiro", 1)[1]
    out = []
    for l in txt.splitlines():
        l = re.sub(r"^\[\d+:\d+\]\s*", "", l).strip()
        if not l:
            continue
        out += [x.strip() for x in re.split(r"(?<=[.!?])\s+", l) if x.strip()] if len(l.split()) > 120 else [l]
    return out


def pct_ate(L, n):
    tot = sum(palavras(l) for l in L)
    return round(100 * sum(palavras(l) for l in L[:n - 1]) / max(tot, 1))


# ---------- posição ----------

def ocorrencias(texto, termo):
    """Índice (em palavras) de cada ocorrência do termo; nome próprio só casa com maiúscula."""
    if termo[:1].isupper():
        base, alvo = V.sem_acento_caixa(texto), V.sem_acento_caixa(termo)
    else:
        base, alvo = V.sem_acento(texto), V.sem_acento(termo)
    return [len(base[:m.start()].split()) for m in re.finditer(r"(?<!\w)" + re.escape(alvo) + r"(?!\w)", base)]


def antes_de(texto, termos, deslocamento, limite):
    """Termos que aparecem antes da palavra `limite` (contando o texto anterior, `deslocamento`)."""
    return [t for t in termos if any(deslocamento + i < limite for i in ocorrencias(texto, t))]


def norm_palavras(t):
    return re.findall(r"\w+", V.sem_acento(t))


def ecos_da_doadora(texto, doadora, n=NGRAMA):
    """Sequências de n palavras iguais à doadora (juntas, as que se encostam)."""
    d = norm_palavras(doadora)
    grams = {tuple(d[i:i + n]) for i in range(len(d) - n + 1)}
    w = re.findall(r"\w+", texto)
    wn = [V.sem_acento(x) for x in w]
    marcados = [False] * len(w)
    for i in range(len(w) - n + 1):
        if tuple(wn[i:i + n]) in grams:
            for j in range(i, i + n):
                marcados[j] = True
    seqs, atual = [], []
    for wd, mk in zip(w, marcados):
        if mk:
            atual.append(wd)
        elif atual:
            seqs.append(" ".join(atual)); atual = []
    if atual:
        seqs.append(" ".join(atual))
    return seqs


def frases(t):
    return [f for f in re.split(r"(?<=[.!?])\s+|\n+", t) if palavras(f)]


def perfil(t):
    fs = frases(t)
    if not fs:
        return 0, 0
    return round(sum(palavras(f) for f in fs) / len(fs), 1), round(100 * sum(1 for f in fs if palavras(f) <= 6) / len(fs))


def prompt_mini(nome, **campos):
    t = (PROMPTS / nome).read_text(encoding="utf-8").strip()
    for k, v in campos.items():
        t = t.replace("{" + k + "}", str(v))
    return t


def linha_ficha(ficha, rotulo, padrao=""):
    m = re.search(rf"^\W*{rotulo}\s*:\s*(.+)$", ficha, re.I | re.M)
    return m.group(1).strip() if m else padrao


# ---------- principal ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doadora", required=True, help="código do banco (MV-01) ou nome, com --copy")
    ap.add_argument("--copy", default="", help="roteiro da doadora editado pelo diretor (movimentos inteiros cortados)")
    ap.add_argument("--marcos", default="", help='com --copy: "mecanismo=L,produto=L,oferta=L" (linhas do arquivo)')
    ap.add_argument("--ficha", default="")
    ap.add_argument("--pasta", required=True)
    ap.add_argument("--motor", choices=["claude", "deepseek", "codex"], default="claude")
    ap.add_argument("--modelo-claude", default="sonnet")
    ap.add_argument("--modelo-deepseek", default="deepseek-flash")
    ap.add_argument("--modelo-gpt", default="gpt-5.6-sol")
    ap.add_argument("--esforco-gpt", default="low")
    ap.add_argument("--trechos", type=int, default=0, help="padrão: até 500 palavras 1, até 1.500 2, acima 3")
    ap.add_argument("--cortes", default="", help="linhas da doadora em que começa cada trecho depois do 1 (ex.: 6,11)")
    ap.add_argument("--alvo-total", type=int, default=0, help="palavras do vídeo pedido; padrão: as da doadora")
    ap.add_argument("--uma-vez", action="store_true", help="braço de controle: o vídeo inteiro numa mensagem")
    ap.add_argument("--refazer", action="store_true")
    ap.add_argument("--plano", action="store_true", help="só mostra trechos e marcos, sem chamar modelo")
    a = ap.parse_args()

    M.MOTOR, M.MODELO_CLAUDE, M.MODELO = a.motor, a.modelo_claude, a.modelo_deepseek
    M.MODELO_GPT, M.ESFORCO_GPT = a.modelo_gpt, a.esforco_gpt
    nome_modelo = {"deepseek": M.MODELO, "claude": M.MODELO_CLAUDE, "codex": M.MODELO_GPT}[a.motor]
    pasta = pathlib.Path(a.pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    t_ini = time.time()

    # doadora e marcos
    marcos_banco = json.loads((SWIPE / "marcos.json").read_text(encoding="utf-8"))
    if a.copy:
        L = linhas_do_roteiro(pathlib.Path(a.copy).read_text(encoding="utf-8"))
        mk = {k: int(v) for k, v in (x.split("=") for x in a.marcos.split(",") if x.strip())}
        if "oferta" not in mk:
            sys.exit("erro: com --copy, informe --marcos com pelo menos oferta=L")
        conferido = True
    else:
        f = next(iter(sorted((SWIPE / "roteiros").glob(f"{a.doadora}-*.md"))), None)
        if f is None:
            sys.exit(f"erro: {a.doadora} não está em {SWIPE / 'roteiros'}")
        L = linhas_do_roteiro(f.read_text(encoding="utf-8"))
        mb = marcos_banco.get(a.doadora, {})
        mk = {k: (mb.get(k) or {}).get("linha", 0) for k in ("mecanismo", "produto", "oferta")}
        conferido = mb.get("conferido", False)
    limpo = "\n".join(L)
    total_d = palavras(limpo)
    pct = {k: (pct_ate(L, v) if v else None) for k, v in mk.items()}

    # trechos
    T = 1 if a.uma_vez else (a.trechos or (1 if total_d <= 500 else 2 if total_d <= 1500 else 3))
    if a.cortes:
        cortes = sorted(int(x) for x in a.cortes.split(",") if x.strip())
    elif T == 1:
        cortes = []
    elif T == 2:
        cortes = [mk["oferta"]] if mk.get("oferta", 0) > 1 else []
    else:
        meio = mk.get("mecanismo", 0)
        if not meio or pct_ate(L, meio) < 15 or meio >= mk.get("oferta", 0):
            pre = sum(palavras(l) for l in L[:mk["oferta"] - 1])
            acc, meio = 0, 2
            for i, l in enumerate(L, 1):
                if acc >= pre / 2:
                    meio = i
                    break
                acc += palavras(l)
        cortes = sorted({meio, mk["oferta"]})
    cortes = [c for c in cortes if 1 < c <= len(L)]
    bordas = [1] + cortes + [len(L) + 1]
    trechos = ["\n".join(L[bordas[k] - 1:bordas[k + 1] - 1]) for k in range(len(bordas) - 1)]
    T = len(trechos)
    i_ofe = next((k + 1 for k in range(T) if mk.get("oferta") and bordas[k] <= mk["oferta"] < bordas[k + 1]), T)
    if T > 1 and mk.get("oferta") in cortes:
        i_ofe = cortes.index(mk["oferta"]) + 2
    escala = (a.alvo_total / total_d) if a.alvo_total else 1.0
    alvos = {i: round(palavras(t) * escala) for i, t in enumerate(trechos, 1)}
    total_alvo = sum(alvos.values())

    plano = [f"# Plano de trechos de {a.doadora} ({nome_modelo})", "",
             f"Doadora: {total_d} palavras em {len(L)} linhas. Marcos {'conferidos' if conferido else 'NÃO CONFERIDOS (confira antes de rodar)'}: "
             f"mecanismo na linha {mk.get('mecanismo') or '?'} ({pct['mecanismo']}%), produto na linha {mk.get('produto') or '?'} ({pct['produto']}%), "
             f"oferta na linha {mk.get('oferta') or '?'} ({pct['oferta']}%).", "",
             f"{T} trecho(s); oferta a partir do trecho {i_ofe}. Alvo total: {total_alvo} palavras.", ""]
    if a.alvo_total and not (0.75 * total_d <= a.alvo_total <= 1.2 * total_d):
        plano += [f"ATENÇÃO: alvo de {a.alvo_total} fora da faixa da doadora ({int(0.75 * total_d)} a {int(1.2 * total_d)}). "
                  "Não peça ao modelo para cortar: monte uma doadora reduzida (movimentos inteiros) com o usuário e use --copy.", ""]
    plano += ["| Trecho | Linhas da doadora | Palavras | Alvo | Faixa aceita | Começa com |", "|---|---|---|---|---|---|"]
    for i, t in enumerate(trechos, 1):
        plano.append(f"| {i} | {bordas[i - 1]} a {bordas[i] - 1} | {palavras(t)} | {alvos[i]} | {int(alvos[i] * (1 - PISO))} a "
                     f"{int(alvos[i] * (1 + TETO))} | {' '.join(L[bordas[i - 1] - 1].split()[:8])} |")
    M.salvar(pasta, "PLANO-TRECHOS.md", "\n".join(plano))
    print("\n".join(plano))
    if a.plano:
        return

    # ficha
    ficha = pathlib.Path(a.ficha).read_text(encoding="utf-8").strip() if a.ficha else ""
    if not ficha:
        sys.exit("erro: falta --ficha")
    ja = {V.sem_acento(x) for x in V.lista(ficha, "Já revelado no quiz")}
    tira = lambda xs: [x for x in xs if V.sem_acento(x) not in ja]
    so_depois = tira(V.lista(ficha, "Só a partir da revelação"))
    so_oferta = tira(V.lista(ficha, "Só na oferta"))
    fora_abertura = tira(V.lista(ficha, "Fora da abertura"))
    eco_abertura = V.lista(ficha, "Reaparece na abertura")
    eco_oferta = V.lista(ficha, "Reaparece na oferta")
    nao_usar = V.lista(ficha, "Não usar")
    destino = V.sem_acento(linha_ficha(ficha, "Destino", "checkout"))
    permitidos = [] if destino.startswith("pagina") else V.lista(ficha, "Valores permitidos")
    contexto = V.lista(ficha, "Valores de contexto antes da oferta")
    momento = linha_ficha(ficha, "Momento", "logo depois de responder o quiz")
    mc = re.search(r"^\W*Máximo de casos\s*:\s*(\d+)", ficha, re.I | re.M)
    max_casos = int(mc.group(1)) if mc else 0
    lim_prod = max(0, (pct["produto"] or 0) - 10) * total_alvo // 100
    lim_mec = (pct["mecanismo"] or 0) * total_alvo // 100
    lim_ofe = max(0, (pct["oferta"] or 0) - 10) * total_alvo // 100   # só para uma mensagem

    M.KEY = M.chave() if a.motor == "deepseek" else None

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

    # extração (03), a doadora inteira
    guardada = AQUI / f"estruturas{sufixo}" / f"{a.doadora}.md"
    if guardada.exists() and not a.refazer and a.motor == "deepseek" and not a.copy:
        estrutura = guardada.read_text(encoding="utf-8")
        h += [{"role": "user", "content": M.prompt("03-extrair.md", ANUNCIO=limpo)}, {"role": "assistant", "content": estrutura}]
        M.LOG.append(f"estrutura: reaproveitada de {guardada.name}")
    else:
        h += [{"role": "user", "content": M.prompt("03-extrair.md", ANUNCIO=limpo)}]
        estrutura = M.chamar(h, "estrutura")
        h += [{"role": "assistant", "content": estrutura}]
        if not a.copy:
            guardada.parent.mkdir(exist_ok=True)
            guardada.write_text(estrutura, encoding="utf-8")
    M.salvar(pasta, f"{a.doadora}-estrutura.md", f"# Estrutura invisível de {a.doadora} ({nome_modelo})\n\n{estrutura}")

    # trechos
    saidas, relatorio = [], []
    for i, doador in enumerate(trechos, 1):
        if i == 1:
            entrega = prompt_mini("20-mini-entrega.md", MOMENTO=momento, TOTAL=T, TRECHO=doador) if T > 1 else \
                prompt_mini("20-mini-entrega-inteira.md", MOMENTO=momento)
            h += [{"role": "user", "content": M.prompt("04-modelar.md", DADOS=ficha + "\n\n" + entrega)}]
        else:
            h += [{"role": "user", "content": prompt_mini("21-mini-proximo.md", N=i, TOTAL=T, TRECHO=doador)}]
        texto, trocas = V.limpar(M.chamar(h, f"trecho {i}/{T}"))
        h += [{"role": "assistant", "content": texto}]
        al = alvos[i]
        lo, hi = int(al * (1 - PISO)), int(al * (1 + TETO))
        desloc = sum(palavras(s) for s in saidas)
        na_oferta = T == 1 or i >= i_ofe
        ultimo = i == T
        passes = 0

        def problemas(t):
            pr = []
            n = palavras(t)
            if n < lo:
                pr.append(f"O trecho ficou com {n} palavras e o trecho do exemplo tem {al}. Escreva com pelo menos {lo} "
                          "palavras, seguindo movimento por movimento o trecho do exemplo, sem pular nenhum.")
            elif n > hi:
                pr.append(f"O trecho ficou com {n} palavras, acima do limite de {hi}. Corte o que só enche: repetição, "
                          "explicação a mais, frase que repete a anterior.")
            cedo = antes_de(t, so_depois, desloc, lim_prod) + antes_de(t, fora_abertura, desloc, lim_mec)
            if T > 1 and i < i_ofe:
                cedo += [x for x in so_oferta if ocorrencias(t, x)]
            elif T == 1:
                cedo += antes_de(t, so_oferta, 0, lim_ofe)
            if cedo:
                pr.append("Ainda não é hora de citar: " + ", ".join(dict.fromkeys(cedo)) +
                          ". Tire desse ponto sem trocar por outro nome; deixe para quando o exemplo nomeia o dele.")
            if T > 1 and i < i_ofe:
                fora_ctx = V.valores_fora(t, contexto) if contexto else [v.strip() for v in V.DINHEIRO.findall(t)]
                if fora_ctx:
                    pr.append("Nenhum valor em dinheiro antes da oferta: tire " + ", ".join(fora_ctx) + ".")
            if na_oferta:
                vf = V.valores_fora(t, permitidos + contexto)
                if vf:
                    pr.append(("Este vídeo não diz preço: tire " if not permitidos else
                               "Só estes valores podem aparecer: " + "; ".join(permitidos + contexto) + ". Tire ou troque: ") + ", ".join(vf) + ".")
            if i == 1 and eco_abertura:
                falta = [x for x in eco_abertura if not V.presentes(" ".join(t.split()[:ABERTURA]), [x])]
                if falta:
                    pr.append("A abertura precisa retomar o que a pessoa acabou de ver: traga " + ", ".join(falta) +
                              f" para as primeiras {ABERTURA} palavras, sem mexer no resto.")
            if ultimo and eco_oferta:
                bloco = "\n".join(saidas[i_ofe - 1:] if T > 1 else []) + "\n" + t
                falta = [x for x in eco_oferta if not V.presentes(bloco, [x])]
                if falta:
                    pr.append("A oferta precisa voltar ao que o quiz prometeu: traga " + ", ".join(falta) + " de volta, sem mexer no resto.")
            if ultimo and not COMANDO.search(V.sem_acento(" ".join(t.split()[-FIM_CTA:]))):
                pr.append(f"Feche com o comando de clique nas últimas {FIM_CTA} palavras: " +
                          (linha_ficha(ficha, "CTA específica") or "onde clicar e o que abre") + ".")
            casos = sum(s.count("[NOME]") for s in saidas) + t.count("[NOME]")
            if max_casos and casos > max_casos and t.count("[NOME]"):
                pr.append(f"O vídeo inteiro pode ter no máximo {max_casos} caso(s) de cliente com [NOME]; com este trecho são {casos}. "
                          "Junte ou corte casos neste trecho, sem trocar por outro tipo de prova.")
            voc = V.presentes(t, nao_usar)
            if voc:
                pr.append("Estas palavras são do exemplo e não da minha oferta: " + ", ".join(voc) + ". Troque pelo equivalente da oferta ou corte.")
            eco = ecos_da_doadora(t, limpo)
            if eco:
                pr.append("Estes pedaços estão iguais ao exemplo, palavra por palavra: " + "; ".join(f'"{e}"' for e in eco[:5]) +
                          ". Diga o mesmo movimento com as suas palavras.")
            ruins = V.achados_forma(t, LIBERADOS_OFERTA if na_oferta else set())
            if ruins:
                pr.append("Regras de forma quebradas nestes pontos: " + "; ".join(ruins) +
                          ". Oposição \"não é X, é Y\" e variantes viram afirmação direta do que a coisa é; fórmula batida, "
                          "palavra-vício, CTA nua ou dinheiro saem ou viram frase concreta.")
            return pr

        pr = problemas(texto)
        while pr and passes < 2:
            passes += 1
            alvo_txt = "o vídeo inteiro" if T == 1 else f"o trecho {i}"
            pedido = (f"Ajuste {alvo_txt} que você acabou de escrever:\n- " + "\n- ".join(pr) +
                      f"\nNão mexa no resto. Devolva só o texto falado d{'o vídeo inteiro' if T == 1 else 'o trecho ' + str(i)}, sem comentário.")
            h += [{"role": "user", "content": pedido}]
            texto, t2 = V.limpar(M.chamar(h, f"trecho {i} ajuste {passes}"))
            trocas += t2
            h += [{"role": "assistant", "content": texto}]
            pr = problemas(texto)
        saidas.append(texto)
        relatorio.append((i, f"{bordas[i - 1]} a {bordas[i] - 1}", palavras(doador), al, palavras(texto), passes, pr, trocas))
        print(f"trecho {i}/{T}: {palavras(texto)} palavras (doadora {palavras(doador)}, alvo {al}), {passes} ajuste(s), pendências {len(pr)}", flush=True)

    # conferência (lista, sem reescrever), localizada no vídeo inteiro
    h += [{"role": "user", "content": prompt_mini("22-mini-conferir.md")}]
    lista_conf = M.chamar(h, "conferência")
    marcados, nao_achados = 0, []
    for l in lista_conf.splitlines():
        partes = [x.strip() for x in l.strip(" -*").split("|")]
        if len(partes) < 2 or not partes[0] or V.sem_acento(partes[0]) == "nada":
            continue
        frase, motivo = re.sub(r"^trecho \d+\s*", "", partes[-2], flags=re.I).strip('"“” '), partes[-1]
        k = next((j for j, s in enumerate(saidas) if frase and frase in s), None)
        if k is None:
            nao_achados.append(l.strip())
            continue
        saidas[k] = saidas[k].replace(frase, f"{frase} [CONFIRMAR: {motivo}]", 1)
        marcados += 1

    # montagem
    corpo = "\n\n".join(saidas)
    final = [f"<!-- modo verbatim · doadora {a.doadora} · {nome_modelo} · {time.strftime('%d/%m/%Y %H:%M')} -->", ""]
    for (i, fx, *_), t in zip(relatorio, saidas):
        final += [f"<!-- trecho {i} · linhas {fx} da doadora -->", "", t, ""]
    M.salvar(pasta, f"mini-{a.doadora}.md", "\n".join(final))
    M.salvar(pasta, "CONFERENCIA.md", lista_conf)

    sem_conf = re.sub(r"\s*\[CONFIRMAR:[^\]]*\]", "", corpo)
    total_t = palavras(sem_conf)
    oferta_t = sum(palavras(s) for s in saidas[i_ofe - 1:]) if T > 1 else None
    prim = min((x for s in so_depois for x in ocorrencias(sem_conf, s)), default=None)
    ecos = ecos_da_doadora(sem_conf, limpo)
    pd, pt = perfil(limpo), perfil(sem_conf)
    nums, nomes = V.numeros_e_nomes_fora(sem_conf, ficha)
    linhas_r = [f"# Modelagem de mini-VSL ({nome_modelo}, {time.strftime('%d/%m/%Y %H:%M')})", "",
                f"Doadora {a.doadora}: {total_d} palavras. Texto: {total_t} palavras ({(total_t - total_d) * 100 // max(total_d, 1):+d}% "
                f"sobre a doadora; alvo {total_alvo}). {T} trecho(s). Tempo total: {time.time() - t_ini:.0f}s.", "",
                "| Trecho | Linhas da doadora | Doadora | Alvo | Texto | Desvio | Ajustes | Pendências | Travessões |",
                "|---|---|---|---|---|---|---|---|---|"]
    for (i, fx, d, al, n, ps, pr, tr) in relatorio:
        linhas_r.append(f"| {i} | {fx} | {d} | {al} | {n} | {(n - al) * 100 // max(al, 1):+d}% | {ps} | "
                        f"{' / '.join(p[:90] for p in pr) or 'nenhuma'} | {tr} |")
    n_marc = len(re.findall(r"\[(NOME|IDADE|CIDADE|NÚMERO[^\]]*)\]", sem_conf))
    tmp = pasta / ".corpo-mini.md"
    tmp.write_text(sem_conf, encoding="utf-8")
    slop = M.slop_do_corpo(sem_conf, pasta, "mini")
    tmp.unlink(missing_ok=True)
    linhas_r += ["", "## Medidas",
                 f"- Oferta e fechamento: doadora {100 - (pct['oferta'] or 0)}%; texto "
                 + (f"{oferta_t * 100 // max(total_t, 1)}%" if oferta_t is not None else "n/a (uma mensagem)"),
                 f"- Primeira menção do produto: doadora {pct['produto']}%; texto "
                 + (f"palavra {prim} de {total_t} ({prim * 100 // max(total_t, 1)}%)" if prim is not None else "não aparece"),
                 f"- Eco do quiz na abertura: {', '.join(V.presentes(' '.join(sem_conf.split()[:ABERTURA]), eco_abertura)) or 'nenhum'} (pedidos: {', '.join(eco_abertura) or '-'})",
                 f"- Eco do quiz no vídeo: {', '.join(V.presentes(sem_conf, eco_oferta)) or 'nenhum'} (pedidos: {', '.join(eco_oferta) or '-'})",
                 f"- Pedaços iguais à doadora ({NGRAMA}+ palavras): {len(ecos)}" + (f": {'; '.join(ecos[:5])}" if ecos else ""),
                 f"- Palavras por frase: doadora {pd[0]}, texto {pt[0]}; frases de até 6 palavras: doadora {pd[1]}%, texto {pt[1]}%",
                 f"- Slop do corpo: {slop}",
                 f"- Scan de forma (oferta liberada): {'; '.join(V.achados_forma(sem_conf, LIBERADOS_OFERTA)) or 'limpo'}",
                 f"- Valores em dinheiro fora da lista: {', '.join(V.valores_fora(sem_conf, permitidos + contexto)) or 'nenhum'}",
                 f"- Marcadores [NOME]/[IDADE]/[CIDADE]/[NÚMERO...]: {n_marc}",
                 f"- [CONFIRMAR] inseridos pela conferência: {marcados}" + (f" (não localizados: {len(nao_achados)})" if nao_achados else ""),
                 f"- Números com unidade fora da ficha: {', '.join(nums) or 'nenhum'}",
                 f"- Nomes próprios fora da ficha: {', '.join(nomes) or 'nenhum'}",
                 f"- Vocabulário da doadora que ficou: {', '.join(V.presentes(sem_conf, nao_usar)) or 'nenhum'}"]
    if nao_achados:
        linhas_r += ["", "## Itens da conferência que o código não localizou no texto", *[f"- {x}" for x in nao_achados]]
    linhas_r += ["", "## Chamadas", *[f"- {l}" for l in M.LOG]]
    M.salvar(pasta, "MODELAGEM-MINI.md", "\n".join(linhas_r))
    print("\n".join(linhas_r[:6 + T + 14]))


if __name__ == "__main__":
    main()
