#!/usr/bin/env python3
"""Busca no swipe de anúncios sem carregar os arquivos inteiros (o swipe passa de 10 MB).

Uso:
  buscar_swipe.py buscar <palavras...> [--nicho saude|diversos] [--formato UGC] [--nivel 2]
                  [--estrutura "História Pessoal"] [--min-dias 10] [--limite 12] [--sem-proprios]
  buscar_swipe.py abrir <CÓDIGO> [<CÓDIGO> ...] [--max 12000]
  buscar_swipe.py status

Fluxo: `buscar` devolve uma linha por candidato (código, subnicho, formato, estrutura, dias/ROAS, gancho);
escolha 2 a 3 e rode `abrir` com os códigos para ler roteiro + blueprint só desses.

Pasta do swipe: --dir, ou $SWIPE_DIR, ou a pasta swipe/ desta skill.
"""
import argparse
import os
import re
import sys
import time
import unicodedata
from pathlib import Path

CANDIDATAS = [Path(__file__).resolve().parents[1] / "swipe", Path.home() / ".claude/skills/forja-ads/swipe"]
FOTO = True  # swipe exportado: retrato fixo, sem aviso de idade
DIAS_ALERTA = 2


def pasta(arg):
    if arg:
        return Path(arg)
    if os.environ.get("SWIPE_DIR"):
        return Path(os.environ["SWIPE_DIR"])
    for c in CANDIDATAS:
        if (c / "_index.md").exists():
            return c
    sys.exit("Swipe não encontrado. Passe --dir.")


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def entradas(d):
    idx = (d / "_index.md").read_text()
    for m in re.finditer(r"^## ([A-Z]+-\d+)\n(.*?)(?=^## |\Z)", idx, re.M | re.S):
        cod, corpo = m.group(1), m.group(2)
        campos = dict(re.findall(r"^- ([^:]+): (.*)$", corpo, re.M))
        cam = dict(x.split("=", 1) for x in campos.get("7Camadas", "").split(" | ") if "=" in x)
        imp = dict(x.split("=", 1) for x in campos.get("Import", "").split(" | ") if "=" in x)
        yield cod, campos, cam, imp


def aviso_idade(d):
    if FOTO:
        return ""
    dias = (time.time() - (d / "_index.md").stat().st_mtime) / 86400
    if dias > DIAS_ALERTA:
        return f"ATENÇÃO: o swipe em {d} não muda há {dias:.0f} dias. Avise o usuário antes de escrever."
    return ""


def buscar(a):
    d = pasta(a.dir)
    termos = [norm(t) for frase in a.palavras for t in frase.split() if len(t) > 2]
    usados = set()
    if a.usados and Path(a.usados).exists():
        usados = set(re.findall(r"\b[A-Z]{3}-\d+\b", Path(a.usados).read_text(encoding="utf-8")))
    res, vistos = [], set()
    for cod, f, cam, imp in entradas(d):
        # o índice dos orgânicos traz formato e tipo de hook em campos diretos
        cam.setdefault("formato", f.get("Formato", ""))
        cam.setdefault("estrutura", f.get("Tipo de hook", ""))
        if cod in usados:
            continue
        if a.nicho and not norm(f.get("Nicho", "")).startswith(norm(a.nicho)[:5]):
            continue
        if a.formato and norm(a.formato) not in norm(cam.get("formato", "")):
            continue
        if a.nivel and not cam.get("nivel", "").startswith(str(a.nivel)):
            continue
        if a.estrutura and norm(a.estrutura) not in norm(cam.get("estrutura", "")):
            continue
        if a.sem_proprios and imp.get("roas"):
            continue
        bruto = imp.get("dias") or imp.get("diasativo") or ""
        dias = int(bruto) if bruto.isdigit() else None
        if a.min_dias and (dias or 0) < a.min_dias:
            continue
        pesos = [(f.get("Subnicho", ""), 3), (f.get("Hook exato", ""), 2), (cam.get("fatia", ""), 2),
                 (cam.get("tipotema", ""), 2), (cam.get("angulo", ""), 1), (cam.get("estrutura", ""), 1),
                 (cam.get("avatar", ""), 1), (f.get("CTA", ""), 1)]
        pontos = sum(p for t in termos for txt, p in pesos if t in norm(txt))
        if termos and not pontos:
            continue
        gancho_norm = " ".join(norm(f.get("Hook exato", "")).split())[:80]
        if gancho_norm and gancho_norm in vistos:
            continue  # mesmo gancho em outro código (duplicação na biblioteca): mostra só o primeiro
        vistos.add(gancho_norm)
        data = imp.get("inicio") or imp.get("publicado") or ""
        res.append((pontos, data, dias or 0, cod, f, cam, imp))
    # desempate: mais recente primeiro, depois mais dias no ar
    res.sort(key=lambda r: (-r[0], [-ord(c) for c in r[1]], -r[2]))
    print(f"Swipe: {d} | {len(res)} candidatos | mostrando {min(a.limite, len(res))}")
    al = aviso_idade(d)
    if al:
        print(al)
    for pontos, data, dias, cod, f, cam, imp in res[: a.limite]:
        perf = f"{dias}d" if dias else ""
        if imp.get("roas"):
            perf += f" ROAS {imp['roas']}"
        if imp.get("views", "").isdigit():
            perf += f" {int(imp['views']) // 1000}k views"
        if data:
            perf += f" {data}"
        gancho = f.get("Hook exato", "").strip('"')[:120]
        print(f"{cod} | {f.get('Subnicho', '')[:40]} | {cam.get('formato', '?')} | {cam.get('estrutura', '?')[:30]} | {perf.strip() or '-'} | {gancho}")


def abrir(a):
    d = pasta(a.dir)
    arqs = {}
    idx = {c: f for c, f, _, _ in entradas(d)}
    for cod in a.codigos:
        cod = cod.upper()
        if cod not in idx:
            print(f"## {cod}: não está no índice\n")
            continue
        nome = idx[cod].get("Arquivo", "")
        # o índice antigo aponta para arquivos que já foram fundidos em saude.md/diversos.md
        ordem = [n for n in (nome, "saude.md", "diversos.md") if n and (d / n).exists()]
        m = None
        for n in ordem:
            if n not in arqs:
                arqs[n] = (d / n).read_text()
            m = re.search(rf"^# {re.escape(cod)}\s*[:\u2014-].*?(?=^---\s*$|^# [A-Z]+-\d+\s*[:\u2014-]|\Z)", arqs[n], re.M | re.S)
            if m:
                break
        txt = m.group(0).strip() if m else f"# {cod}: entrada não encontrada no swipe"
        if len(txt) > a.max:
            txt = txt[: a.max] + f"\n\n[cortado em {a.max} caracteres]"
        print(txt + "\n\n---\n")


def status(a):
    d = pasta(a.dir)
    n = sum(1 for _ in entradas(d))
    quando = time.strftime("%Y-%m-%d %H:%M", time.localtime((d / "_index.md").stat().st_mtime))
    print(f"Swipe: {d} | {n} anúncios | índice alterado em {quando}")
    al = aviso_idade(d)
    if al:
        print(al)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dir")
    s = p.add_subparsers(dest="cmd", required=True)
    b = s.add_parser("buscar")
    b.add_argument("palavras", nargs="*")
    b.add_argument("--nicho")
    b.add_argument("--formato")
    b.add_argument("--nivel")
    b.add_argument("--estrutura")
    b.add_argument("--min-dias", type=int, default=0)
    b.add_argument("--limite", type=int, default=12)
    b.add_argument("--usados", help="arquivo com códigos já usados (histórico do Selecionador); ficam fora")
    b.add_argument("--sem-proprios", action="store_true", help="tira os anúncios da própria empresa (os que têm ROAS no índice)")
    b.add_argument("--dir", default=argparse.SUPPRESS)
    o = s.add_parser("abrir")
    o.add_argument("codigos", nargs="+")
    o.add_argument("--max", type=int, default=12000)
    o.add_argument("--dir", default=argparse.SUPPRESS)
    st = s.add_parser("status")
    st.add_argument("--dir", default=argparse.SUPPRESS)
    a = p.parse_args()
    {"buscar": buscar, "abrir": abrir, "status": status}[a.cmd](a)


if __name__ == "__main__":
    main()
