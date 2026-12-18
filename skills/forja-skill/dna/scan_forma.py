# -*- coding: utf-8 -*-
"""scan_forma.py: verificação mecânica de forma, central para todas as skills de copy.

Uso:
  python3 ~/.claude/skills/forja-skill/dna/scan_forma.py <arquivo.md|pasta> [...]
      [--local <skill>/forma.local.json] [--local <outro>.json ...] [--ativar negrito,emoji,...] [--lote] [--nomes "Nome 1,Nome 2"]

- bloqueia (forma.json): falha sempre.
- conta: falha por densidade (padrão: 3 ou mais por 400 palavras).
- opcionais: só valem quando a skill liga, pelo forma.local.json ("ativar": [...]) ou por --ativar.
- forma.local.json pode trazer também "bloqueia" extra só da skill.
- --lote: repetição entre peças (abertura, verbo do fecho, sequências de 4 palavras), com teto de 1 em cada 4 peças.
- --nomes: nomes próprios do dossiê que não contam como repetição.
Sai com código 1 se houver qualquer falha."""
import json, re, sys, pathlib, collections

AQUI = pathlib.Path(__file__).resolve().parent
COMANDO = re.compile(r"\b(toca|toque|aperta|aperte|clica|clique|faz|faça|responde|responda|entra|entre|assiste|assista|começa|comece|vai|vá|lê|leia|abre|abra|escreve|escreva)\b", re.I)


def compila(p):
    return (p["nome"], re.compile(p["regex"], re.M if p.get("caixa") else re.I | re.M))


def carregar(local, ativar):
    base = json.load(open(AQUI / "forma.json", encoding="utf-8"))
    pads = [compila(p) for p in base["bloqueia"]]
    lig = set(ativar)
    for caminho in local:
        loc = json.load(open(caminho, encoding="utf-8"))
        lig |= set(loc.get("ativar", []))
        pads += [compila(p) for p in loc.get("bloqueia", [])]
    for chave in sorted(lig):
        if chave not in base["opcionais"]:
            sys.exit(f"opcional desconhecido: {chave} (existem: {', '.join(base['opcionais'])})")
        pads.append(compila(base["opcionais"][chave]))
    conta = base["conta"]
    return pads, re.compile(conta["regex"], re.I), conta["limite_por_400"]


def arquivos(args):
    for a in args:
        p = pathlib.Path(a)
        yield from (sorted(p.rglob("*.md")) if p.is_dir() else [p])


def main():
    args, local, ativar, nomes, lote = [], [], [], [], False
    it = iter(sys.argv[1:])
    for a in it:
        if a == "--lote":
            lote = True
        elif a == "--local":
            local.append(next(it, None))
        elif a == "--ativar":
            ativar = [x.strip() for x in next(it, "").split(",") if x.strip()]
        elif a == "--nomes":
            nomes = [n.strip().lower() for n in next(it, "").split(",") if n.strip()]
        else:
            args.append(a)
    if not args:
        sys.exit(__doc__)
    pads, conta, limite = carregar(local, ativar)
    total, textos = 0, {}
    for f in arquivos(args):
        t = f.read_text(encoding="utf-8").strip()
        textos[f] = t
        hits = [f"{n}: \"{m.group(0).strip()[:40]}\"" for n, rx in pads for m in [rx.search(t)] if m]
        w = max(1, len(t.split()))
        achados = [m.group(0).lower() for m in conta.finditer(t)]
        if len(achados) * 400 / w >= limite and len(achados) >= 2:
            hits.append(f"densidade de conector/adjetivo comum: {len(achados)} em {w} palavras ({', '.join(sorted(set(achados)))})")
        total += len(hits)
        print(f"{'OK ' if not hits else 'FALHA'} {f.name}" + (": " + " | ".join(hits) if hits else ""))
    if lote and len(textos) > 1:
        frases = {f: [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", t) if s.strip()] for f, t in textos.items()}
        ab = collections.Counter(" ".join(fr[0].lower().split()[:3]) for fr in frases.values() if fr)
        cmd = collections.Counter(m.group(1).lower() for fr in frases.values() if fr for m in [COMANDO.search(fr[-1])] if m)
        q = collections.Counter()
        for t in textos.values():
            toks = re.findall(r"\w+", t.lower())
            q.update(set(" ".join(toks[i:i + 4]) for i in range(len(toks) - 3)))
        lim = max(2, len(textos) // 4)
        dentro = lambda g: any(g in n or n in g for n in nomes)
        print(f"\nRepetição no lote ({len(textos)} peças, teto {lim}):")
        falhas_lote = 0
        for nome, c in [("abertura (3 primeiras palavras)", ab), ("verbo de comando na última frase", cmd)]:
            rep = [(k, v) for k, v in c.most_common() if v > lim]
            falhas_lote += len(rep)
            print(f"- {nome}: " + (", ".join(f'"{k}" {v}x' for k, v in rep) if rep else "ok"))
        rep = [(k, v) for k, v in q.most_common(60) if v > lim and not dentro(k)][:30]
        falhas_lote += len(rep)
        print("- sequências de 4 palavras: " + (", ".join(f'"{k}" {v}x' for k, v in rep) if rep else "ok"))
        total += falhas_lote
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
