#!/usr/bin/env python3
"""Escritor DeepSeek da forja-tripla: manda o DeepSeek escrever a peça e devolve o texto limpo pelo stdout.

O Claude monta o prompt (skill de copy + dossiê + anexos) e grava o arquivo final.
O DeepSeek recebe uma chamada só, não lê disco e não roda comando: ele só escreve.
"""
import argparse, json, os, pathlib, re, sys, time, urllib.error, urllib.request

API = "https://api.deepseek.com/chat/completions"
MODELO_PADRAO = "deepseek-v4-pro"  # V4-Pro-0813 (GA de 13/08/2026); padrão da forja tripla desde 22/10/2026
SKILLS = pathlib.Path.home() / ".claude" / "skills"


def chave():
    """Ordem: variável de ambiente, ~/.config/deepseek/.env, credencial do dsh."""
    k = os.environ.get("DEEPSEEK_API_KEY")
    if k:
        return k.strip()
    env = pathlib.Path.home() / ".config" / "deepseek" / ".env"
    if env.exists():
        m = re.search(r"DEEPSEEK_API_KEY\s*=\s*['\"]?(sk-[A-Za-z0-9]+)", env.read_text())
        if m:
            return m.group(1)
    cred = pathlib.Path.home() / ".dsh" / ".credentials.yaml"
    if cred.exists():
        m = re.search(r"(sk-[A-Za-z0-9]{20,})", cred.read_text())
        if m:
            return m.group(1)
    sys.exit("erro: chave não encontrada. Defina DEEPSEEK_API_KEY ou crie ~/.config/deepseek/.env")


def ler(p, rotulo):
    p = pathlib.Path(p)
    if not p.exists():
        sys.exit(f"erro: {rotulo} não encontrado: {p}")
    return p.read_text(encoding="utf-8")


def limpar(texto):
    t = texto.strip()
    t = re.sub(r"^```[a-zA-Z]*\n", "", t)
    t = re.sub(r"\n```$", "", t)
    return t.strip()


def chamar(body, key, timeout, tentativas=3):
    ultimo = None
    for i in range(1, tentativas + 1):
        req = urllib.request.Request(
            API, data=json.dumps(body).encode(),
            headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
        t0 = time.time()
        try:
            d = json.load(urllib.request.urlopen(req, timeout=timeout))
            if "choices" not in d:
                ultimo = "JSON sem choices: " + json.dumps(d, ensure_ascii=False)[:200]
            else:
                msg = d["choices"][0]["message"]
                if (msg.get("content") or "").strip():
                    return d, time.time() - t0
                ultimo = "resposta vazia (raciocínio comeu o max_tokens? aumente --max-tokens)"
        except urllib.error.HTTPError as e:
            ultimo = f"HTTP {e.code}: {e.read().decode()[:200]}"
            if 400 <= e.code < 500 and e.code != 429:
                break
        except Exception as e:  # timeout, rede
            ultimo = f"{type(e).__name__}: {e}"
        if i < tentativas:
            sys.stderr.write(f"[forja-tripla deepseek] tentativa {i} falhou ({ultimo}), repetindo...\n")
            time.sleep(5 * i)
    sys.exit(f"falhou: {ultimo}")


def main():
    ap = argparse.ArgumentParser(description="DeepSeek escreve, Claude dirige.")
    ap.add_argument("--skill", required=True, help="skill de copy que o DeepSeek deve seguir (forja-ads, forja-mini-vsl, ...). Se a skill tiver ESCRITOR.md, ele vai no lugar do SKILL.md")
    ap.add_argument("--dossie", required=True, help="caminho do dossiê")
    ap.add_argument("--saida", help="onde gravar (sem isso, sai só no stdout)")
    ap.add_argument("--palavras", default="180 a 220", help='faixa de tamanho, ex: "950 a 1050"')
    ap.add_argument("--formato", default="", help='ex: "anúncio de feed, confissão de mãe"')
    ap.add_argument("--modelo", default=MODELO_PADRAO, help=f"padrão: {MODELO_PADRAO}")
    ap.add_argument("--preco", action="store_true", help="a peça vende e cita valor: usa [PREÇO] como marcador")
    ap.add_argument("--extra", default="", help="instrução adicional no fim do prompt")
    ap.add_argument("--anexo", action="append", default=[], help="arquivo extra colado no contexto (doador do swipe, clichês...). Repetível")
    ap.add_argument("--esforco", choices=["low", "medium", "high"], help="reasoning_effort (padrão: o da API)")
    ap.add_argument("--pensar", choices=["on", "off"], help="força o modo de raciocínio ligado ou desligado")
    ap.add_argument("--max-tokens", type=int, default=32000, help="inclui o raciocínio; padrão 32000 (peça longa pensa 10k+)")
    ap.add_argument("--timeout", type=int, default=600, help="segundos por chamada; padrão 600")
    ap.add_argument("--temperatura", type=float)
    a = ap.parse_args()

    # Cartão do escritor (ESCRITOR.md) quando a skill tem um; senão, o SKILL.md inteiro.
    cartao = SKILLS / a.skill / "ESCRITOR.md"
    fonte = "ESCRITOR.md" if cartao.exists() else "SKILL.md"
    skill_md = ler(SKILLS / a.skill / fonte, f"{fonte} da skill {a.skill}")
    dossie = ler(a.dossie, "dossiê")
    anexos = "".join(f"\n\n===== ANEXO: {pathlib.Path(p).name} =====\n{ler(p, 'anexo')}" for p in a.anexo)

    regra_preco = ("- Não invente preço: escreva [PREÇO] onde o valor entraria." if a.preco else
                   "- Proibido citar preço, valor, desconto ou qualquer quantia em dinheiro, em qualquer contexto.")

    system = (
        "Você é o redator. Escreve em português do Brasil, norma culta, sempre acentuado. "
        "A skill abaixo é a fonte da verdade sobre como escrever: siga todas as restrições absolutas dela. "
        "Você não tem acesso a arquivos nem a ferramentas: tudo que precisa está neste prompt.\n\n"
        f"===== SKILL {a.skill} ({fonte}) =====\n{skill_md}"
    )
    user = (
        f"===== DOSSIÊ =====\n{dossie}{anexos}\n\n"
        f"Escreva a peça{', no formato: ' + a.formato if a.formato else ''}.\n\n"
        "REGRAS DE SAÍDA, siga à risca:\n"
        "- Devolva APENAS o texto da peça, pronto para uso.\n"
        "- Sem metadata, sem título, sem cabeçalho, sem rótulo de bloco, sem numeração, sem comentário seu, sem explicação.\n"
        f"- Entre {a.palavras} palavras.\n"
        f"{regra_preco}\n"
        "- Nunca use travessão (—). Nunca use a oposição \"não é X, é Y\".\n"
        + (f"- {a.extra}\n" if a.extra else "")
    )

    body = {"model": a.modelo, "max_tokens": a.max_tokens,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    if a.esforco:
        body["reasoning_effort"] = a.esforco
    if a.pensar:
        body["thinking"] = {"type": "enabled" if a.pensar == "on" else "disabled"}
    if a.temperatura is not None:
        body["temperature"] = a.temperatura

    d, seg = chamar(body, chave(), a.timeout)
    texto = limpar(d["choices"][0]["message"]["content"])
    u = d.get("usage", {})
    det = u.get("completion_tokens_details", {}) or {}
    sys.stderr.write(
        f"[forja-tripla deepseek] {a.modelo} · {seg:.1f}s · {len(texto.split())} palavras · "
        f"entrada {u.get('prompt_tokens')} (cache {u.get('prompt_cache_hit_tokens', 0)}) · "
        f"saída {u.get('completion_tokens')} (raciocínio {det.get('reasoning_tokens', 0)})\n")
    if a.saida:
        p = pathlib.Path(a.saida)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texto + "\n", encoding="utf-8")
        sys.stderr.write(f"[forja-tripla deepseek] gravado em {a.saida}\n")
    print(texto)


if __name__ == "__main__":
    main()
