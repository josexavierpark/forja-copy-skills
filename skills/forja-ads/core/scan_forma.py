# -*- coding: utf-8 -*-
"""scan_forma.py <arquivo.md|pasta> [...]  [--lote] [--nomes "Nome 1,Nome 2"]
Verifica as regras mecânicas de forma (padrões em forma.json, regras em regras.md).
Sem --lote: lista as violações de cada peça. Com --lote: também mostra repetição entre peças
(abertura, verbo de comando no fim, sequências de 4 palavras). Sai com código 1 se houver violação."""
import json, re, sys, pathlib, collections

AQUI = pathlib.Path(__file__).resolve().parent
PAD = [(p["nome"], re.compile(p["regex"], re.I | re.M)) for p in json.load(open(AQUI / "forma.json"))["padroes"]]
COMANDO = re.compile(r"\b(toca|toque|aperta|aperte|clica|clique|faz|faça|responde|responda|entra|entre|assiste|assista|começa|comece|vai|vá)\b", re.I)


def arquivos(args):
    for a in args:
        p = pathlib.Path(a)
        if p.is_dir():
            # numa pasta de pacote, só as peças (ad-*.md); PACOTE, estruturas e relatórios ficam fora
            ads = sorted(p.rglob("ad-*.md"))
            yield from (ads or sorted(p.rglob("*.md")))
        else:
            yield p


def corpo(t):
    """Mede só o texto que vai ao ar. Anúncio com cabeçalho (Formato:/Avatar:/... e Corpo:) ou no formato
    METADATA/SCRIPT/HOOKS/NOTAS da forja-ads: pega o corpo ou o SCRIPT. Peça sem marcação: o texto todo."""
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    m = re.search(r"^Corpo:[ \t]*\n?(.*?)(?=^## |\Z)", t, re.M | re.S)
    if m:
        return m.group(1).strip()
    m = re.search(r"^#*\s*SCRIPT\b[^\n]*\n(.*?)(?=^#*\s*(HOOKS?\b|\d+ HOOKS|NOTAS)|\Z)", t, re.M | re.S)
    return (m.group(1) if m else t).strip()


def main():
    lote = "--lote" in sys.argv
    # --nomes "Berço de Espinhos,Técnica da Lanterninha": nomes próprios do dossiê não contam como repetição
    nomes, args = [], []
    it = iter(sys.argv[1:])
    for a in it:
        if a == "--nomes":
            nomes = [n.strip().lower() for n in next(it, "").split(",") if n.strip()]
        elif a != "--lote":
            args.append(a)
    fs = list(arquivos(args))
    total, textos = 0, {}
    for f in fs:
        t = corpo(f.read_text(encoding="utf-8"))
        textos[f] = t
        hits = [f"{n}: \"{m.group(0).strip()[:40]}\"" for n, rx in PAD for m in [rx.search(t)] if m]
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
        print(f"\nRepetição no lote ({len(textos)} peças, teto {lim}):")
        for nome, c in [("abertura (3 primeiras palavras)", ab), ("verbo de comando na última frase", cmd)]:
            rep = [(k, v) for k, v in c.most_common() if v > lim]
            print(f"- {nome}: " + (", ".join(f'"{k}" {v}x' for k, v in rep) if rep else "ok"))
        dentro = lambda g: any(g in n or n in g for n in nomes)
        rep = [(k, v) for k, v in q.most_common(60) if v > lim and not dentro(k)][:30]
        print("- sequências de 4 palavras: " + (", ".join(f'"{k}" {v}x' for k, v in rep) if rep else "ok"))
        total += len(rep)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
