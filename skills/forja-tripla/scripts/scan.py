# -*- coding: utf-8 -*-
"""scan.py <pasta-do-lote>: regras proibidas, dinheiro, vaga inventada, tamanho fora do brief e 4-gramas repetidos entre peças.
Ajuste o padrão de "dinheiro fora do sorteio" ao lote."""
import json, re, pathlib, collections, sys

AQUI = pathlib.Path(sys.argv[1]).resolve()
SPECS = json.load(open(AQUI / "specs.json"))

REGRAS = {
    "travessão": lambda t: "—" in t or " – " in t,
    "não é X, é Y": lambda t: re.search(r"\b[Nn]ão (é|era|foi|está|se trata)\b[^.!?\n]{2,50}[,.;] ?(é|É|e sim|mas sim|foi|era)\b", t),
    "negação em série": lambda t: re.search(r"\bNão [^.\n]{2,40}\.\s*Não [^.\n]{2,40}\.", t),
    "expressão banida": lambda t: re.search(r"clique aqui|descubra agora|não perca|imperdível|jornada|gravei um vídeo|outro lado|é só clicar|garanta já|transforme sua vida|aproveite essa oportunidade|mergulh", t, re.I),
    "dinheiro fora do sorteio": lambda t: re.search(r"R\$ ?(?!1\.000)\d|reais(?! em vale)", t),
    "vaga com número": lambda t: re.search(r"\b\d+ vagas?\b|últimas? \d+", t, re.I),
    "emoji/negrito/hashtag": lambda t: re.search(r"\*\*|#\w|[\U0001F300-\U0001FAFF]", t),
    "rótulo vazado": lambda t: re.search(r"^(CTA|Mecânica|Brief|Voz)\s*[:\-]", t, re.M),
}

def carregar():
    out = []
    for s in SPECS:
        f = AQUI / s["escritor"] / f"cta-{s['n']:03d}.md"
        out.append((s, f.read_text(encoding="utf-8").strip() if f.exists() else None))
    return out

def main():
    pecas = carregar()
    falta = [s["n"] for s, t in pecas if not t]
    print("faltando:", falta or "nenhuma")
    hits = collections.defaultdict(list)
    for s, t in pecas:
        if not t: continue
        for nome, fn in REGRAS.items():
            m = fn(t)
            if m: hits[s["n"]].append(f"{nome}: {m.group(0) if hasattr(m, 'group') else ''}".strip())
        w = len(t.split()); a, b = map(int, re.findall(r"\d+", s["tamanho"])[:2])
        if w < a * 0.8 or w > b * 1.25: hits[s["n"]].append(f"tamanho {w} (pedido {a}-{b})")
    for n in sorted(hits): print(f"CTA-{n:03d} [{SPECS[n-1]['escritor']}]: " + " | ".join(hits[n]))
    # fórmulas repetidas: trigramas de comando que aparecem em muitas peças
    tri = collections.Counter()
    for s, t in pecas:
        if not t: continue
        toks = re.findall(r"\w+", t.lower())
        tri.update(set(" ".join(toks[i:i+4]) for i in range(len(toks) - 3)))
    print("\n4-gramas mais repetidos entre peças:")
    for g, c in tri.most_common(25):
        if c >= 5: print(f"  {c:3d}  {g}")

if __name__ == "__main__":
    main()
