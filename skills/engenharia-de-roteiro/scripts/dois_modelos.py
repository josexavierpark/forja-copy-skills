"""Manda o pedido ao DeepSeek Flash (API). Opcional, so a pedido: Claude Sonnet 5.5 (Claude Code headless).
A versao do Opus 5.5 e do proprio agente, gravada antes em SAIDA/opus.md.
Uso: python3 -I dois_modelos.py pedido.md PASTA_SAIDA [deepseek | sonnet | sonnet,deepseek] (padrao: deepseek)
Chave do DeepSeek: DEEPSEEK_API_KEY no ambiente, depois ~/.config/deepseek/.env, depois ~/.dsh/.credentials.yaml.
pedido.md traz a tarefa e o material entre <MATERIAL> e </MATERIAL>."""
import concurrent.futures as cf, glob, json, os, pathlib, re, shutil, subprocess, sys, tempfile, time, urllib.request, urllib.error
R = pathlib.Path(__file__).resolve().parents[1] / "references"
if len(sys.argv) < 3: sys.exit(__doc__)
pedido, saida = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
quais = (sys.argv[3] if len(sys.argv) > 3 else "deepseek").split(",")

def chave_deepseek():
    k = os.environ.get("DEEPSEEK_API_KEY")
    if k: return k.strip()
    for arq, padrao in ((pathlib.Path.home() / ".config/deepseek/.env", r"DEEPSEEK_API_KEY\s*=\s*['\"]?(sk-[A-Za-z0-9]+)"),
                        (pathlib.Path.home() / ".dsh/.credentials.yaml", r"(sk-[A-Za-z0-9]{20,})")):
        if arq.exists():
            m = re.search(padrao, arq.read_text())
            if m: return m.group(1)
    raise RuntimeError("chave do DeepSeek nao encontrada (DEEPSEEK_API_KEY, ~/.config/deepseek/.env ou ~/.dsh)")
SISTEMA = (R / "cartao.md").read_text(encoding="utf-8") + "\n\n" + (R / "metodo.md").read_text(encoding="utf-8")
USUARIO = pedido.read_text(encoding="utf-8")
saida.mkdir(parents=True, exist_ok=True)

def sonnet():
    achados = sorted(glob.glob(os.path.expanduser("~/.local/bin/claude")) + glob.glob("/opt/homebrew/bin/claude"))
    bin_ = os.environ.get("CLAUDE_BIN") or shutil.which("claude") or (achados[-1] if achados else None)
    if not bin_: raise RuntimeError("claude nao encontrado")
    with tempfile.TemporaryDirectory() as d:  # pasta vazia: sem instrucoes de projeto
        p = subprocess.run([bin_, "-p", "--model", "claude-sonnet-5-5", "--output-format", "json", "--tools", "",
            "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence", "--system-prompt", SISTEMA],
            input=USUARIO, capture_output=True, text=True, cwd=d, timeout=900)
    try: j = json.loads(p.stdout)
    except ValueError: raise RuntimeError("saida %s: %s" % (p.returncode, (p.stderr or p.stdout)[-300:]))
    if j.get("is_error"): raise RuntimeError(str(j.get("result"))[:300])
    uso = j.get("modelUsage") or {}  # o CLI usa um modelo auxiliar pequeno; quem escreveu tem mais tokens de saida
    quem = max(uso, key=lambda m: uso[m].get("outputTokens", 0)) if uso else "modelo nao informado"
    return j["result"], quem, j.get("stop_reason")

def deepseek():
    k = chave_deepseek()
    h = {"Authorization": " ".join(("Bearer", k)), "Content-Type": "application/json"}
    lista = json.load(urllib.request.urlopen(urllib.request.Request("https://api.deepseek.com/models", headers=h), timeout=60))["data"]
    nome = next((m.get("name") for m in lista if m["id"] == "deepseek-flash"), "versao nao informada")
    body = json.dumps({"model": "deepseek-flash", "max_tokens": 32000,
        "messages": [{"role": "system", "content": SISTEMA}, {"role": "user", "content": USUARIO}]}).encode()
    for t in range(3):
        try:
            c = json.load(urllib.request.urlopen(urllib.request.Request("https://api.deepseek.com/chat/completions", body, h), timeout=600))["choices"][0]
            return c["message"]["content"], nome, c["finish_reason"]
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500 or t == 2: raise RuntimeError("HTTP %s" % e.code)
            time.sleep(10 * (t + 1))

def um(q):
    t0 = time.time()
    try:
        texto, modelo, fim = {"sonnet": sonnet, "deepseek": deepseek}[q]()
        if not (texto or "").strip(): raise RuntimeError("resposta vazia")
        (saida / (q + ".md")).write_text(texto.strip() + "\n", encoding="utf-8")
        cortada = fim in ("length", "max_tokens")
        return not cortada, "%s: %s | %d palavras | %.0fs%s" % (q, modelo, len(texto.split()), time.time() - t0, " | CORTADA" if cortada else "")
    except Exception as e:
        return False, "%s: FALHOU: %s" % (q, e)

with cf.ThreadPoolExecutor() as ex: res = list(ex.map(um, quais))
print("\n".join(r[1] for r in res))
sys.exit(0 if all(r[0] for r in res) else 1)
