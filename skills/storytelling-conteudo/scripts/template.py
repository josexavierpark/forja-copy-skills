#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lê um template do curso (T001 a T101) direto dos arquivos de referência.

Uso:
  template.py T029                 só a estrutura (título + lacunas), sem o exemplo do curso
  template.py T029 --com-exemplo   estrutura e exemplo resolvido (só para o Claude conversando)
  template.py --lista [educativo|inspiracional|entretenimento] [--estrutura "passo a passo"]

Por que separar: exemplo resolvido que chega ao escritor do lote vira clone (frases do
fotógrafo de casamento aparecem trocadas de nicho em várias peças). O brief do lote leva
só a estrutura; o exemplo fica para consulta do diretor.
"""
import argparse
import re
import sys
from pathlib import Path

REF = Path(__file__).resolve().parents[1] / "reference"
ARQS = {"educativo": "templates-educativo.md", "inspiracional": "templates-inspiracional.md",
        "entretenimento": "templates-entretenimento.md"}


def achar(cod):
    for arq in ARQS.values():
        t = (REF / arq).read_text(encoding="utf-8")
        m = re.search(rf"^## {cod}\b.*?(?=^## T\d{{3}}\b|\Z)", t, re.M | re.S)
        if m:
            return m.group(0).rstrip()
    sys.exit(f"{cod} não encontrado")


def so_estrutura(bloco):
    """Estrutura para o escritor: lacunas viram instrução; frase fixa do curso vira função.

    O teste de 20/11/2026 mostrou o escritor copiando as frases do curso que ficam fora dos
    colchetes ("uma vozinha dentro de mim", "essa jornada me ensinou"). Linha sem lacuna vira
    [transição sua]; linha com lacuna perde as palavras fixas e fica só com a instrução.
    """
    corpo = re.split(r"^#### Exemplo", bloco, maxsplit=1, flags=re.M)[0]
    corpo = re.sub(r"^\*Original:.*$\n?", "", corpo, flags=re.M)
    corpo = re.sub(r"\n-{3,}\s*$", "", corpo.rstrip())
    saida = []
    for linha in corpo.splitlines():
        s = linha.strip()
        if not s or s.startswith(("#", "- **")):
            saida.append(linha)
            continue
        lacunas = re.findall(r"\[([^\]]+)\]", s)
        if not lacunas:
            saida.append("[transição sua: uma frase que leve ao passo seguinte]")
        else:
            saida.append("[" + "; ".join(lacunas) + "]")
    return re.sub(r"\n{3,}", "\n\n", "\n".join(saida)).strip()


def lista(tipo, estrutura):
    for linha in (REF / "templates.md").read_text(encoding="utf-8").splitlines():
        if not linha.startswith("| T"):
            continue
        cols = [c.strip() for c in linha.strip("|").split("|")]
        if tipo and cols[2] != tipo:
            continue
        if estrutura and estrutura not in cols[3]:
            continue
        print(" | ".join(cols))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cod", nargs="?")
    ap.add_argument("--com-exemplo", action="store_true")
    ap.add_argument("--lista", nargs="?", const="", default=None)
    ap.add_argument("--estrutura", default="")
    a = ap.parse_args()
    if a.lista is not None:
        return lista(a.lista, a.estrutura)
    if not a.cod or not re.fullmatch(r"T\d{3}", a.cod.upper()):
        sys.exit(__doc__)
    bloco = achar(a.cod.upper())
    print(bloco if a.com_exemplo else so_estrutura(bloco))


if __name__ == "__main__":
    main()
