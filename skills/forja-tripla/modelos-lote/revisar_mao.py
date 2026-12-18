# -*- coding: utf-8 -*-
"""Revisão à mão: tira a cauda repetida (campos, 'menos de um minuto', 'botão aqui embaixo') e corrige fatos."""
import json, pathlib, sys
A = pathlib.Path(__file__).parent
W = {s["n"]: s["escritor"] for s in json.load(open(A / "specs.json"))}
E = json.load(open(A / sys.argv[1]))
erros = 0
for n, pares in E.items():
    f = A / W[int(n)] / f"cta-{int(n):03d}.md"
    t = f.read_text(encoding="utf-8")
    for old, new in pares:
        if t.count(old) != 1:
            print(f"ERRO {n}: não achei uma vez: {old[:60]!r}"); erros += 1; continue
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")
print("feito", len(E), "peças,", erros, "erros")
