#!/usr/bin/env python3
"""Modelagem de anúncios do swipe pela sequência de prompts do autor do método (motor padrão: Sonnet pelo Claude Code; --motor deepseek pela API).

Para cada anúncio do swipe, repete a conversa que funciona no Gemini, uma mensagem por vez:
  1. papel de extrator (prompt 1)  2. exemplo de extração (prompt 2)  (respostas guardadas em cache/)
  3. o anúncio do swipe -> estrutura invisível (prompt 3)  (guardada em estruturas/CÓDIGO.md)
  4. modelagem com os dados curtos da oferta (prompt 4)
Depois, em paralelo: uma versão por ângulo pedido (prompts de mudar ângulo, em chat novo)
e o acabamento de cada versão (formato, avatar equivalente; o corpo fica intacto).
Portões em código: teto de +20% sobre o tamanho do original, sem piso (corte automático na mesma conversa)
e o scan de forma da forja-ads só no corpo. No fim, os ganchos do pacote inteiro numa chamada.

Menos é mais: o modelo só vê os prompts, o anúncio e a ficha de 6 linhas da oferta.

Acha primeiro o que
é da própria skill (core/scan_forma.py, scripts/slop_copy.py, modelagem/prompts).

Uso (uma ideia por anúncio; a ficha é a de ideia única, nunca a ficha completa da oferta):
  modelar.py --ficha <ficha-ideia.md> --pasta <pasta de saída> --anuncio <CÓDIGO> [--anuncio ...]
             [--ficha-anuncio "CÓDIGO=<ficha-ideia.md>"] [--angulos "Erro Comum,História Pessoal"]
             [--formato "CÓDIGO=UGC na cozinha"] [--sem-acabamento] [--motor claude|deepseek|codex]
Ganchos: pelo ganchos.py (doadores). O --hooks antigo depende do 08-hooks.md, que não vem na skill.
"""
import argparse, concurrent.futures as cf, hashlib, json, os, pathlib, re, shutil, subprocess, sys, threading, time, unicodedata, urllib.error, urllib.request

API = "https://api.deepseek.com/chat/completions"
MODELO = "deepseek-v4-pro"
MOTOR = "deepseek"            # "deepseek" (API) ou "claude" (Claude Code do servidor, login de assinatura)
MODELO_CLAUDE = "sonnet"
AQUI = pathlib.Path(__file__).resolve().parent.parent
PROMPTS = AQUI / "prompts"
SKILL = AQUI.parent  # ~/.claude/skills/forja-ads (esta cópia mora em forja-ads/modelagem/bin)
BUSCA = [pathlib.Path(__file__).resolve().parents[2] / "scripts/buscar_swipe.py",  # a cópia que vem com a skill
         pathlib.Path.home() / ".claude/skills/swipe-builder/scripts/buscar_swipe.py",]
CHAVES = [pathlib.Path.home() / ".config/deepseek/.env",]
DSH = pathlib.Path.home() / ".dsh" / ".credentials.yaml"  # credencial opcional do DeepSeek Harness
LOG = []
# Régua única: os padrões de forma da forja-ads (core/forma.json) e o recorte do corpo do scan_forma.py
CORE = next((p for p in (SKILL / "core", pathlib.Path.home() / ".claude/skills/forja-ads/core",) if (p / "forma.json").exists()), None)
if CORE is None:
    sys.exit("erro: core/scan_forma.py da forja-ads não encontrado")
sys.path.insert(0, str(CORE))
import scan_forma  # noqa: E402  (PAD, corpo)
OPOSICOES = {"não é X, é Y", "X não é o culpado", "não era falta de X nem Y", "negação em série"}
TETO = 0.20  # o corpo pode ter até 20% a mais que o original; mais curto é livre (sem piso)


def achados(texto, so=None):
    c = scan_forma.corpo(texto)
    return [f'{n}: "{m.group(0).strip()[:40]}"' for n, rx in scan_forma.PAD
            if (so is None or n in so) for m in [rx.search(c)] if m]


def proibidos(dados):
    """Regra do 1: a ficha do anúncio lista o que fica para o vídeo ("não citar: a, b, c")."""
    m = re.search(r"não citar:\s*(.+)", dados, re.I)
    return [t.strip().rstrip(".") for t in m.group(1).split(",") if t.strip()] if m else []


def citados(texto, termos):
    c = scan_forma.corpo(texto).lower()
    return [t for t in termos if t.lower() in c]


def palavras_corpo(texto):
    return len(scan_forma.corpo(texto).split())
SLOP = [SKILL / "scripts/slop_copy.py", pathlib.Path.home() / ".claude/skills/forja-ads/scripts/slop_copy.py",]


def slop_do_corpo(texto, pasta, nome):
    """Slop Score só do corpo: o cabeçalho de formato e ganchos se repete em todo arquivo e infla o templating."""
    script = next((p for p in SLOP if p.exists()), None)
    corpo = texto.split("Corpo:", 1)[-1].strip()
    if not script or len(corpo.split()) < 30:
        return "-"
    tmp = pasta / f".corpo-{nome}"
    tmp.write_text(corpo + "\n", encoding="utf-8")
    out = subprocess.run([sys.executable, str(script), "score", str(tmp), "--nao-salvar"],
                         capture_output=True, text=True).stdout
    tmp.unlink(missing_ok=True)
    m = re.search(r"SLOP SCORE\s+([\d.]+)", out)
    return m.group(1) if m else "-"


def chave():
    if os.environ.get("DEEPSEEK_API_KEY"):
        return os.environ["DEEPSEEK_API_KEY"].strip()
    for p in CHAVES:
        if p.exists():
            m = re.search(r"DEEPSEEK_API_KEY\s*=\s*['\"]?(sk-[A-Za-z0-9]+)", p.read_text())
            if m:
                return m.group(1)
    if DSH.exists():
        m = re.search(r"(sk-[A-Za-z0-9]{20,})", DSH.read_text())
        if m:
            return m.group(1)
    sys.exit("erro: DEEPSEEK_API_KEY não encontrada (variável, ~/.config/deepseek/.env ou ~/.dsh/.credentials.yaml)")


def prompt(nome, **campos):
    t = (PROMPTS / nome).read_text(encoding="utf-8").strip()
    for k, v in campos.items():
        t = t.replace("{" + k + "}", v)
    return t


# Sonnet pelo Claude Code do servidor (login de assinatura). Cada histórico vira uma sessão;
# um histórico novo que estende outro já conhecido continua aquela sessão com --fork-session,
# assim os ramos (ângulos, acabamentos) partem da mesma conversa sem se misturar.
SESSOES = {}
TRAVA = threading.Lock()
CLAUDE = next((p for p in (shutil.which("claude") or "claude", shutil.which("claude") or "",
                           str(pathlib.Path.home() / ".local/bin/claude")) if p and pathlib.Path(p).exists()), "claude")


def _chave(msgs):
    return hashlib.sha256(json.dumps(msgs, ensure_ascii=False).encode()).hexdigest()


def chamar_claude(msgs, rotulo, tentativas=3):
    prefixo = msgs[:-1]
    sid = None
    if prefixo:
        with TRAVA:
            sid = SESSOES.get(_chave(prefixo))
        if sid is None:
            # prefixo nunca rodou aqui (resposta guardada de outro modelo ou mensagem fixa): roda de verdade
            chamar_claude(prefixo[:-1], rotulo + " (contexto)")
            with TRAVA:
                sid = SESSOES[_chave(prefixo[:-1]) + ":sid"]
            with TRAVA:
                SESSOES[_chave(prefixo)] = sid
    cmd = [CLAUDE, "-p", "--model", MODELO_CLAUDE, "--output-format", "json"]
    if sid:
        cmd += ["--resume", sid, "--fork-session"]
    env = dict(os.environ, HOME=os.environ.get("CLAUDE_HOME", os.environ.get("HOME", "")))
    ultimo = None
    for i in range(1, tentativas + 1):
        t0 = time.time()
        try:
            out = subprocess.run(cmd, input=msgs[-1]["content"], capture_output=True, text=True, env=env, cwd="/tmp",
                                 timeout=900).stdout
        except subprocess.TimeoutExpired:
            ultimo = "tempo esgotado (15 min)"
            continue
        try:
            d = json.loads(out)
            texto = (d.get("result") or "").strip()
            if texto and not d.get("is_error"):
                LOG.append(f"{rotulo}: {time.time() - t0:.0f}s ({MODELO_CLAUDE})")
                with TRAVA:
                    novo = msgs + [{"role": "assistant", "content": texto}]
                    SESSOES[_chave(novo)] = d["session_id"]
                    SESSOES[_chave(msgs) + ":sid"] = d["session_id"]
                return re.sub(r"^```[a-zA-Z]*\n|\n```$", "", texto).strip()
            ultimo = texto[:200] or "resposta vazia"
        except json.JSONDecodeError:
            ultimo = out[-200:]
        time.sleep(5 * i)
    raise RuntimeError(f"{rotulo}: {ultimo}")


# GPT pelo Codex (login de assinatura do ChatGPT). O Codex continua uma conversa, mas não ramifica:
# cada histórico conhecido só é retomado uma vez; um segundo ramo do mesmo ponto é refeito do zero.
CODEX = next((p for p in (shutil.which("codex") or "codex",
                          *sorted((str(x) for x in pathlib.Path.home().glob(".antigravity-ide/extensions/openai.chatgpt-*/bin/macos-aarch64/codex")),
                                 reverse=True))
              if pathlib.Path(p).exists()), "codex")
MODELO_GPT, ESFORCO_GPT = "gpt-5.6-sol", "low"
GASTOS = set()


def chamar_codex(msgs, rotulo, tentativas=3):
    prefixo = msgs[:-1]
    sid = None
    if prefixo:
        with TRAVA:
            k = _chave(prefixo)
            if k in SESSOES and k not in GASTOS:
                sid = SESSOES[k]
                GASTOS.add(k)
        if sid is None:
            chamar_codex(prefixo[:-1], rotulo + " (contexto)")
            with TRAVA:
                sid = SESSOES[_chave(prefixo[:-1]) + ":sid"]
                GASTOS.add(_chave(prefixo))
    cfg = ["-c", f'model_reasoning_effort="{ESFORCO_GPT}"']
    if sid:
        cmd = [CODEX, "exec", "resume", sid, *cfg, "--skip-git-repo-check", "--json", "-"]
    else:
        cmd = [CODEX, "exec", "-m", MODELO_GPT, *cfg, "--skip-git-repo-check", "-s", "read-only", "--json", "-"]
    env = dict(os.environ)
    ultimo = None
    for i in range(1, tentativas + 1):
        t0 = time.time()
        try:
            out = subprocess.run(cmd, input=msgs[-1]["content"], capture_output=True, text=True, env=env, cwd="/tmp",
                                 timeout=900).stdout
        except subprocess.TimeoutExpired:
            ultimo = "tempo esgotado (15 min)"
            continue
        tid, resposta = sid, None
        for linha in out.splitlines():
            try:
                ev = json.loads(linha)
            except json.JSONDecodeError:
                continue
            if ev.get("type") == "thread.started":
                tid = ev["thread_id"]
            it = ev.get("item", {})
            if ev.get("type") == "item.completed" and it.get("type") == "agent_message":
                resposta = it.get("text", "")
        if resposta and resposta.strip():
            LOG.append(f"{rotulo}: {time.time() - t0:.0f}s ({MODELO_GPT} {ESFORCO_GPT})")
            texto = resposta.strip()
            with TRAVA:
                SESSOES[_chave(msgs + [{"role": "assistant", "content": texto}])] = tid
                SESSOES[_chave(msgs) + ":sid"] = tid
            return re.sub(r"^```[a-zA-Z]*\n|\n```$", "", texto).strip()
        ultimo = out[-200:] or "resposta vazia"
        time.sleep(5 * i)
    raise RuntimeError(f"{rotulo}: {ultimo}")


def chamar(msgs, rotulo, tentativas=3, pensar=True):
    if MOTOR == "claude":
        return chamar_claude(msgs, rotulo, tentativas)
    if MOTOR == "codex":
        return chamar_codex(msgs, rotulo, tentativas)
    body = {"model": MODELO, "max_tokens": 32000, "messages": msgs}
    if not pensar:
        body["thinking"] = {"type": "disabled"}
    ultimo = None
    for i in range(1, tentativas + 1):
        req = urllib.request.Request(API, data=json.dumps(body).encode(),
                                     headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
        t0 = time.time()
        try:
            d = json.load(urllib.request.urlopen(req, timeout=600))
            texto = (d["choices"][0]["message"].get("content") or "").strip()
            if texto:
                u = d.get("usage", {})
                LOG.append(f"{rotulo}: {time.time() - t0:.0f}s, entrada {u.get('prompt_tokens')} "
                           f"(cache {u.get('prompt_cache_hit_tokens', 0)}), saída {u.get('completion_tokens')}")
                return re.sub(r"^```[a-zA-Z]*\n|\n```$", "", texto).strip()
            ultimo = "resposta vazia"
        except urllib.error.HTTPError as e:
            ultimo = f"HTTP {e.code}: {e.read().decode()[:200]}"
            if 400 <= e.code < 500 and e.code != 429:
                break
        except Exception as e:
            ultimo = f"{type(e).__name__}: {e}"
        time.sleep(5 * i)
    raise RuntimeError(f"{rotulo}: {ultimo}")


def anuncio_do_swipe(cod):
    busca = next((p for p in BUSCA if p.exists()), None)
    if not busca:
        sys.exit("erro: buscar_swipe.py não encontrado")
    txt = subprocess.run([sys.executable, str(busca), "abrir", cod, "--max", "60000"],
                         capture_output=True, text=True).stdout
    if "não encontrada" in txt or "não está no índice" in txt:
        raise RuntimeError(f"{cod}: não está no swipe")
    # o texto que vai para o modelo é só a copy: tradução PT-BR > transcrição falada > script completo
    for titulo in ("Tradução PT-BR", "Transcrição do vídeo", "Transcrição", "Script completo"):
        m = re.search(rf"^##+ {titulo}[^\n]*\n(.*?)(?=^##+ |\Z)", txt, re.M | re.S)
        if m and len(m.group(1).strip()) > 80:
            return m.group(1).strip()
    raise RuntimeError(f"{cod}: entrada sem copy legível")


HOOKS_DIR = [pathlib.Path.home() / ".claude/skills/hooks-nativos"]
# sem exemplos-few-shot.md: exemplo pronto vira clone no lote
HOOKS_ARQS = ["SKILL.md", "reference/03-seletor-estrutura.md", "reference/04-escritor-falado.md",
              "reference/05-escritor-texto-tela.md", "reference/06-revisor-anti-slop.md",
              "references/metodo-7-estruturas.md", "references/metodo-psicologia.md", "references/disguise-alavancas.md",
              "references/antislop-5-construcoes.md", "references/antislop-blocklist.md"]


def skill_hooks():
    d = next((x for x in HOOKS_DIR if (x / "SKILL.md").exists()), None)
    if not d:
        raise RuntimeError("skill hooks-nativos não encontrada")
    return "\n\n".join(f"----- {a} -----\n{(d / a).read_text(encoding='utf-8')}" for a in HOOKS_ARQS if (d / a).exists())


def ganchos(arquivos, dados, n, rotulo):
    """Uma chamada para um lote de corpos: os ganchos de todos saem juntos, para nenhum repetir outro."""
    corpos = []
    for f in arquivos:
        corpo = f.read_text(encoding="utf-8").split("Corpo:", 1)[-1].strip()
        corpos.append(f"=== {f.stem}\n{corpo}")
    txt = chamar([{"role": "user", "content": prompt("08-hooks.md", DADOS=dados, QTD=str(len(arquivos)), N=str(n),
                                                     CORPOS="\n\n".join(corpos), SKILL=skill_hooks())}], rotulo)
    txt, _ = limpar(txt)
    partes = {}
    for bloco in re.split(r"^===\s*", txt, flags=re.M):
        if bloco.strip():
            cab, _, resto = bloco.partition("\n")
            partes[cab.strip()] = resto.strip()
    feitos = {}
    for f in arquivos:
        h = partes.get(f.stem, "")
        if h:
            f.write_text(f.read_text(encoding="utf-8").rstrip() + f"\n\n## Ganchos (hooks-nativos)\n\n{h}\n", encoding="utf-8")
        feitos[f.name] = len(re.findall(r"^H\d+", h, re.M))
    return feitos


def limpar(t):
    trocas = t.count("—")
    t = re.sub(r"\s*—\s*", ", ", t)
    t = t.replace("**", "")  # negrito não vai ao ar (regra de forma)
    t = re.sub(r"(?m)^\s*\[(GANCHO|HOOK|CTA|CORPO)\]\s*\n?", "", t)  # marcador de seção que o modelo esquece no texto
    return t, trocas


def salvar(pasta, nome, texto):
    p = pasta / nome
    p.write_text(texto.rstrip() + "\n", encoding="utf-8")
    return p


def main():
    global KEY, MOTOR, MODELO_CLAUDE, MODELO, MODELO_GPT, ESFORCO_GPT
    ap = argparse.ArgumentParser()
    ap.add_argument("--ficha", default="", help="ficha de ideia única (obrigatória, exceto com --so-estrutura)")
    ap.add_argument("--pasta", required=True)
    ap.add_argument("--anuncio", action="append", required=True, help="código do swipe (repetível)")
    ap.add_argument("--angulos", default="", help="ângulos extras por anúncio, separados por vírgula")
    ap.add_argument("--formato", action="append", default=[], help='"CÓDIGO=formato de gravação" (repetível)')
    ap.add_argument("--ficha-anuncio", action="append", default=[],
                    help='"CÓDIGO=arquivo": ficha de ideia única só para esse anúncio (regra do 1); sobrepõe --ficha')
    ap.add_argument("--sem-acabamento", action="store_true")
    ap.add_argument("--copy", action="append", default=[],
                    help='"NOME=arquivo": anúncio colado pelo usuário, lido do arquivo em vez do swipe (use NOME em --anuncio)')
    ap.add_argument("--so-estrutura", action="store_true", help="modo 4: para no prompt 3 (só a estrutura invisível)")
    ap.add_argument("--so-angulo", action="store_true",
                    help="modo 5: pula os prompts 1 a 4 e reescreve o anúncio pelos prompts 05 e 06 nos --angulos")
    ap.add_argument("--hooks", type=int, default=0,
                    help="legado: ganchos pela hooks-nativos (exige prompts/08-hooks.md, fora da skill); use o ganchos.py")
    ap.add_argument("--refazer", action="store_true", help="extrai de novo a estrutura mesmo se já estiver guardada")
    ap.add_argument("--motor", choices=["claude", "deepseek", "codex"], default="claude",
                    help="forja tripla: claude (Sonnet 5.5), deepseek (V4.1 Flash pela API), codex (GPT 5.6 Sol low)")
    ap.add_argument("--modelo-claude", default="sonnet")
    ap.add_argument("--modelo-deepseek", default="deepseek-flash")
    ap.add_argument("--modelo-gpt", default="gpt-5.6-sol")
    ap.add_argument("--esforco-gpt", default="low")
    a = ap.parse_args()
    MOTOR, MODELO_CLAUDE, MODELO = a.motor, a.modelo_claude, a.modelo_deepseek
    MODELO_GPT, ESFORCO_GPT = a.modelo_gpt, a.esforco_gpt
    KEY = chave() if MOTOR == "deepseek" else None
    # cache de abertura e estruturas é por modelo (cada modelo extrai a sua)
    sufixo = {"deepseek": f"-{MODELO}", "claude": f"-{MODELO_CLAUDE}", "codex": f"-{MODELO_GPT}"}[MOTOR]
    pasta = pathlib.Path(a.pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    dados = pathlib.Path(a.ficha).read_text(encoding="utf-8").strip() if a.ficha else ""
    angulos = [x.strip() for x in a.angulos.split(",") if x.strip()]
    copias = {c: pathlib.Path(arq).read_text(encoding="utf-8").strip()
              for c, arq in (x.split("=", 1) for x in a.copy if "=" in x)}
    if a.so_angulo and not angulos:
        sys.exit("erro: --so-angulo precisa de --angulos")
    formatos = dict(f.split("=", 1) for f in a.formato if "=" in f)
    fichas = {c: pathlib.Path(arq).read_text(encoding="utf-8").strip()
              for c, arq in (x.split("=", 1) for x in a.ficha_anuncio if "=" in x)}
    if not a.so_estrutura and not (a.so_angulo and a.sem_acabamento):
        sem = [c for c in a.anuncio if not fichas.get(c, dados)]
        if sem:
            sys.exit("erro: falta a ficha de ideia única de " + ", ".join(sem) + " (--ficha ou --ficha-anuncio)")
    t_ini = time.time()

    # mensagens 1 e 2 são sempre as mesmas: a resposta fica guardada e só é refeita se os prompts mudarem
    cache = AQUI / "cache" / f"abertura{sufixo}.json"
    p1, p2 = prompt("01-papel.md"), prompt("02-exemplo.md")
    salvo = json.loads(cache.read_text()) if cache.exists() else {}
    if a.so_angulo:  # o modo 5 não usa a conversa de extração
        salvo = {"p1": p1, "p2": p2, "r1": "", "r2": ""}
    if salvo.get("p1") != p1 or salvo.get("p2") != p2:
        m = [{"role": "user", "content": p1}]
        r1 = chamar(m, "papel")
        r2 = chamar(m + [{"role": "assistant", "content": r1}, {"role": "user", "content": p2}], "exemplo")
        salvo = {"p1": p1, "p2": p2, "r1": r1, "r2": r2}
        cache.parent.mkdir(exist_ok=True)
        cache.write_text(json.dumps(salvo, ensure_ascii=False))
    m1 = [{"role": "user", "content": p1}, {"role": "assistant", "content": salvo["r1"]},
          {"role": "user", "content": p2}, {"role": "assistant", "content": salvo["r2"]}]
    papel_angulo = prompt("05-angulo-papel.md", ANEXO=(PROMPTS / "anexo-7-camadas.md").read_text(encoding="utf-8"))
    if MOTOR == "claude" and not a.so_angulo:  # (o Codex não ramifica: cada anúncio abre a própria conversa)
        # abre a conversa das mensagens 1 e 2 uma vez só, antes das threads, para todas partirem dela
        chamar_claude(m1[:-1], "abertura")
        SESSOES[_chave(m1)] = SESSOES[_chave(m1[:-1]) + ":sid"]

    def acabar(hist, cod, rotulo, alvo, dados=dados):
        fmt = formatos.get(cod, "escolha um formato nativo de rede social que combine com essa estrutura e diga qual")
        h = hist + [{"role": "user", "content": prompt("07-acabamento.md", FORMATO=fmt, DADOS=dados)}]
        texto = chamar(h, f"{cod} acabamento {rotulo}")
        texto, _ = limpar(texto)
        ruins = achados(texto)
        if ruins:
            pedido = ("O corpo quebrou regras de forma do usuário nos trechos abaixo. Reescreva apenas as frases que contêm "
                      "esses trechos: oposição \"não é X, é Y\" e variantes viram afirmação direta do que a coisa é; "
                      "fórmula batida, palavra-vício, CTA nua ou dinheiro saem ou viram frase concreta. Não mexa em mais "
                      "nada. Devolva o anúncio inteiro, no mesmo formato, sem comentário.\n\nAchados: " + "; ".join(ruins))
            h = h + [{"role": "assistant", "content": texto}, {"role": "user", "content": pedido}]
            texto = chamar(h, f"{cod} correção não-é {rotulo}", pensar=False)
        # regra do 1: um conceito por anúncio; o que a ficha manda deixar para o vídeo não pode aparecer
        for tentativa in (1, 2):
            fora = citados(texto, proibidos(dados))
            if not fora:
                break
            pedido = ("Este anúncio só pode carregar uma ideia. Tire do corpo tudo o que fala de: " + ", ".join(fora) +
                      ". Isso fica para o vídeo. Não troque por outro conceito nem explique de outro jeito: corte e "
                      "deixe a curiosidade. Mantenha os mesmos blocos, na mesma ordem. Devolva o anúncio inteiro, no "
                      "mesmo formato, sem comentário.")
            h = h + [{"role": "assistant", "content": texto}, {"role": "user", "content": pedido}]
            texto, _ = limpar(chamar(h, f"{cod} regra do 1 {rotulo} ({tentativa})"))
        # portão de tamanho: só teto (até 20% acima do original); abaixo disso, qualquer tamanho serve
        hi = int(alvo * (1 + TETO))
        for tentativa in (1, 2):
            n = palavras_corpo(texto)
            if n <= hi:
                break
            pedido = (f"O corpo tem {n} palavras e passou do limite de {hi} (o anúncio original tem {alvo}). Corte o que "
                      "só enche: repetição, explicação a mais, frase que repete a anterior. Pode ficar mais curto que o "
                      "limite, se a força se mantiver. Mantenha os mesmos blocos, na mesma ordem, com o mesmo sentido, e não "
                      "troque frases por outras novas. Devolva o anúncio inteiro, no mesmo formato, sem comentário.")
            h = h + [{"role": "assistant", "content": texto}, {"role": "user", "content": pedido}]
            texto = chamar(h, f"{cod} tamanho {rotulo} ({tentativa})")
        return texto

    def um_anuncio(cod):
        copy = copias[cod] if cod in copias else anuncio_do_swipe(cod)
        alvo = len(copy.split())
        dados_ad = fichas.get(cod, dados)
        if a.so_angulo:
            return finalizar(cod, alvo, [], copy, dados_ad)
        h = m1 + [{"role": "user", "content": prompt("03-extrair.md", ANUNCIO=copy)}]
        guardada = AQUI / f"estruturas{sufixo}" / f"{cod}.md"
        sid = guardada.with_suffix(".sid")
        # o Codex não retoma uma extração antiga sem refazê-la, então para ele o cache não vale
        if guardada.exists() and not a.refazer and cod not in copias and (MOTOR == "deepseek" or (MOTOR == "claude" and sid.exists())):
            estrutura = guardada.read_text(encoding="utf-8")
            if MOTOR == "claude":
                # a conversa da extração continua existindo no Claude Code: retoma dela em vez de refazer
                with TRAVA:
                    SESSOES[_chave(h + [{"role": "assistant", "content": estrutura}])] = sid.read_text().strip()
            LOG.append(f"{cod} estrutura: reaproveitada de estruturas{sufixo}/{cod}.md")
        else:
            estrutura = chamar(h, f"{cod} estrutura")
            guardada.parent.mkdir(exist_ok=True)
            guardada.write_text(estrutura, encoding="utf-8")
            if MOTOR == "claude":
                sid.write_text(SESSOES[_chave(h) + ":sid"])
        salvar(pasta, f"{cod}-estrutura.md", f"# Estrutura invisível de {cod}\n\n{estrutura}\n\n## Copy original usada\n\n{copy}")
        if a.so_estrutura:
            return []
        h += [{"role": "assistant", "content": estrutura}, {"role": "user", "content": prompt("04-modelar.md", DADOS=dados_ad)}]
        base = chamar(h, f"{cod} modelagem")
        return finalizar(cod, alvo, [("original", h + [{"role": "assistant", "content": base}], base)], base, dados_ad)

    def finalizar(cod, alvo, versoes, base, dados_ad):

        def angulo(ang):
            ha = [{"role": "user", "content": papel_angulo}, {"role": "assistant", "content": "Entendido. Pode mandar o anúncio e o ângulo."},
                  {"role": "user", "content": prompt("06-angulo.md", ANGULO=ang, ANUNCIO=base)}]
            txt = chamar(ha, f"{cod} ângulo {ang}")
            return (ang, ha + [{"role": "assistant", "content": txt}], txt)

        with cf.ThreadPoolExecutor(max_workers=6) as ex:
            versoes += list(ex.map(angulo, angulos))
            if not a.sem_acabamento:
                finais = list(ex.map(lambda v: acabar(v[1], cod, v[0], alvo, dados_ad), versoes))
            else:
                finais = [v[2] for v in versoes]
        saidas = []
        for (ang, _, _), texto in zip(versoes, finais):
            texto, trocas = limpar(texto)
            sem_acento = unicodedata.normalize("NFD", ang.lower()).encode("ascii", "ignore").decode()
            slug = re.sub(r"[^a-z0-9]+", "-", sem_acento).strip("-")
            nome = f"ad-{cod}-{slug}.md"
            salvar(pasta, nome, f"<!-- modelado de {cod} | ângulo: {ang} | original: {alvo} palavras | estrutura: {cod}-estrutura.md -->\n\n{texto}")
            n = palavras_corpo(texto)
            saidas.append((cod, ang, nome, trocas, slop_do_corpo(texto, pasta, nome), achados(texto), alvo, n))
        return saidas

    resultados, erros = [], []
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        futuros = {ex.submit(um_anuncio, c): c for c in a.anuncio}
        for f in cf.as_completed(futuros):
            try:
                resultados += f.result()
            except Exception as e:
                erros.append(f"{futuros[f]}: {e}")

    contagem = {}
    if a.hooks and resultados:
        arqs = [pasta / n for _, _, n, *_ in sorted(resultados)]
        lotes = [arqs]  # o pacote inteiro numa chamada: ganchos de lotes separados não se veem e repetem
        with cf.ThreadPoolExecutor(max_workers=4) as ex:
            futuros = [ex.submit(ganchos, l, dados, a.hooks, f"ganchos lote {i + 1}") for i, l in enumerate(lotes)]
            for fu in futuros:
                try:
                    contagem.update(fu.result())
                except Exception as e:
                    erros.append(f"ganchos: {e}")
    linhas = [f"# Modelagem ({time.strftime('%d/%m/%Y %H:%M')})", "",
              f"{len(resultados)} anúncios de {len(a.anuncio)} estruturas do swipe em {time.time() - t_ini:.0f}s.", "",
              "| Arquivo | Modelado de | Ângulo | Palavras do original | Palavras do corpo | Desvio | Ganchos | Slop do corpo | Scan de forma | Travessões trocados |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    linhas += [f"| {n} | {c} | {g} | {al} | {np} | {(np - al) * 100 // max(al, 1):+d}% | {contagem.get(n, 0)} | {sl} | "
               f"{'; '.join(ac) or 'limpo'} | {t} |" for c, g, n, t, sl, ac, al, np in sorted(resultados)]
    if erros:
        linhas += ["", "## Falhas", *[f"- {e}" for e in erros]]
    linhas += ["", "## Chamadas", *[f"- {l}" for l in LOG]]
    salvar(pasta, "MODELAGEM.md", "\n".join(linhas))
    print("\n".join(linhas[:4 + len(resultados) + 2]))
    if erros:
        print("FALHAS:", *erros, sep="\n")


if __name__ == "__main__":
    main()
