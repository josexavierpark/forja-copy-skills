# -*- coding: utf-8 -*-
"""Monta o .md final com as 100 CTAs, agrupadas por mecânica."""
import json, pathlib, collections, sys

AQUI = pathlib.Path(__file__).parent
SPECS = json.load(open(AQUI / "specs.json"))
NOME = {"sonnet": "Sonnet 5.5", "sol": "GPT-5.6 Sol", "luna": "GPT-5.6 Luna", "deepseek": "DeepSeek V4.1 Flash", "gemini": "Gemini 4 Argon"}
saida = pathlib.Path(sys.argv[1])
intro = (AQUI / "intro.md").read_text(encoding="utf-8")

por_mec = collections.OrderedDict()
for s in SPECS:
    por_mec.setdefault(s["mecanica"], []).append(s)

L = [intro.rstrip(), ""]
for i, (mec, itens) in enumerate(por_mec.items(), 1):
    s0 = itens[0]
    L += [f"## {i}. {mec}", "", f"{s0['movimento']}", "", f"*Origem: {s0['fonte']}*", ""]
    for s in itens:
        t = (AQUI / s["escritor"] / f"cta-{s['n']:03d}.md").read_text(encoding="utf-8").strip()
        voz = s["voz"].split(",")[0].split(":")[0].split(" (")[0]
        fase = s["fase"].split(":")[0]
        L += [f"### CTA-{s['n']:03d}", "",
              f"`{NOME[s['escritor']]}` · {voz} · {fase} · âncora: {s['ancora']}", ""]
        for linha in t.splitlines():
            L.append(f"> {linha}" if linha.strip() else ">")
        L.append("")
saida.write_text("\n".join(L) + "\n", encoding="utf-8")
print(saida, sum(1 for _ in SPECS))
