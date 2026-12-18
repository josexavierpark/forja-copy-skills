#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Busca doadores de gancho no swipe de orgânicos (códigos ORG, espelho do Notion).

Uso:
  doador_org.py [--nicho Psicologia] [--hook "pergunta"] [--formato "fala"] [-n 8] [--excluir ORG-54,ORG-97]
  doador_org.py ORG-97            mostra a ficha de um doador

Saída por candidato: código, nicho, formato, tipo de hook, hook exato, tradução e por que funciona.
O índice tem fichas de vídeos com fala (o espelho já tira os mudos). Doador de apresentação
pessoal ("Oi, eu sou...") sai marcado como fraco: o usuário aprovou cena, diálogo e pergunta concreta.
Índice: $SWIPE_ORG, depois o swipe-org da forja-ads instalada.
"""
import argparse
import os
import re
import sys
from pathlib import Path

CAND = [os.environ.get("SWIPE_ORG", ""),
        os.path.expanduser("~/.claude/skills/forja-ads/swipe-org/_index.md")]


def indice():
    for c in CAND:
        if c and Path(c).is_file():
            return Path(c).read_text(encoding="utf-8")
    sys.exit("índice do swipe de orgânicos não encontrado (defina SWIPE_ORG)")


def fichas(texto):
    for m in re.finditer(r"^## (ORG-\d+)\n(.*?)(?=^## |\Z)", texto, re.M | re.S):
        f = dict(re.findall(r"^- ([^:]+): (.*)$", m.group(2), re.M))
        f["cod"] = m.group(1)
        yield f


def fraco(f):
    h = (f.get("Hook exato", "") + " " + f.get("Tipo de hook", "")).lower()
    return bool(re.search(r"apresenta[çc][ãa]o|\b(hi|hey),? i'?m\b|\bmy name is\b|\boi, eu sou\b", h))


def mostrar(f):
    marca = "  [fraco: apresentação pessoal]" if fraco(f) else ""
    print(f"{f['cod']} | {f.get('Nicho', '')} / {f.get('Subnicho', '')} | {f.get('Formato', '')} | {f.get('Tipo de hook', '')}{marca}")
    print(f"  Hook: {f.get('Hook exato', '')}")
    if f.get("Hook traduzido") and f.get("Hook traduzido") != f.get("Hook exato"):
        print(f"  Tradução: {f.get('Hook traduzido')}")
    if f.get("Por que funciona"):
        print(f"  Por que funciona: {f['Por que funciona'][:220]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cod", nargs="?")
    ap.add_argument("--nicho", default="")
    ap.add_argument("--hook", default="")
    ap.add_argument("--formato", default="")
    ap.add_argument("-n", type=int, default=8)
    ap.add_argument("--excluir", default="")
    a = ap.parse_args()
    todas = list(fichas(indice()))
    if a.cod:
        for f in todas:
            if f["cod"].upper() == a.cod.upper():
                return mostrar(f)
        sys.exit(f"{a.cod} não está no índice")
    fora = {x.strip().upper() for x in a.excluir.split(",") if x.strip()}
    achados = [f for f in todas if f["cod"] not in fora
               and a.nicho.lower() in f.get("Nicho", "").lower()
               and a.hook.lower() in f.get("Tipo de hook", "").lower()
               and a.formato.lower() in f.get("Formato", "").lower()]
    achados.sort(key=fraco)
    for f in achados[: a.n]:
        mostrar(f)
    print(f"\n{len(achados)} candidatos ({len(todas)} no índice)")


if __name__ == "__main__":
    main()
