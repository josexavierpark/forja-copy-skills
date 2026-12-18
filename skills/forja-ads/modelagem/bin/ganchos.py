#!/usr/bin/env python3
"""Ganchos modelados de doadores (Modelo Amanda) para os corpos de um pacote, numa chamada só.

Para cada anúncio, o mapa diz os doadores: um orgânico (ORG), um do nicho, um de outro nicho; o script
acrescenta um "do zero" pela hooks-nativos e mantém a abertura atual do corpo (gancho do doador do corpo).
Regra do 1: cada anúncio tem a ficha de ideia única; o que ela manda não citar é cortado também no gancho.

Uso: ganchos.py --pasta <pacote com ad-*.md> --mapa mapa.json [--modelo-claude opus]
mapa.json: {"ad-<CÓDIGO>-original": {"ficha": "<caminho absoluto da ficha de ideia única>",
            "doadores": [["orgânico","ORG-<n>"],["nicho","<código>"],["outro nicho","<código>"]]}}
Doador nunca é anúncio próprio da empresa (o script recusa quem tem roas= no índice).
"""
import argparse, json, pathlib, re, sys, time

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import modelar  # noqa: E402

INDICES = [p for p in (pathlib.Path(__file__).resolve().parents[2] / "swipe/_index.md",
                       pathlib.Path(__file__).resolve().parents[2] / "swipe-org/_index.md",
                       pathlib.Path.home() / ".claude/skills/forja-ads/swipe/_index.md") if p.exists()]


def gancho_do_swipe(cod):
    for idx in INDICES:
        m = re.search(rf"^## {re.escape(cod)}\n(.*?)(?=^## |\Z)", idx.read_text(encoding="utf-8"), re.M | re.S)
        if m:
            f = dict(re.findall(r"^- ([^:]+): (.*)$", m.group(1), re.M))
            if "roas=" in f.get("Import", ""):
                raise RuntimeError(f"{cod} é anúncio próprio da empresa: nunca é doador")
            orig = f.get("Hook exato", "").strip('"')
            trad = f.get("Hook traduzido", "").strip('"')
            return orig + (f' (tradução: "{trad}")' if trad and trad != orig else "")
    raise RuntimeError(f"{cod} não está nos índices")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pasta", required=True)
    ap.add_argument("--mapa", required=True)
    ap.add_argument("--modelo-claude", default="opus")
    a = ap.parse_args()
    modelar.MOTOR, modelar.MODELO_CLAUDE = "claude", a.modelo_claude
    pasta = pathlib.Path(a.pasta)
    mapa = json.loads(pathlib.Path(a.mapa).read_text(encoding="utf-8"))
    blocos, proib, aberturas = [], {}, {}
    for stem, cfg in mapa.items():
        f = pasta / f"{stem}.md"
        corpo = modelar.scan_forma.corpo(f.read_text(encoding="utf-8"))
        ficha = pathlib.Path(cfg["ficha"]).read_text(encoding="utf-8")
        ideia = re.search(r"Ideia única do anúncio:\s*(.+)", ficha).group(1).strip()
        proib[stem] = modelar.proibidos(ficha)
        aberturas[stem] = re.split(r"(?<=[.!?])\s+", corpo.strip(), 1)[0]
        doad = "\n".join(f'- origem {o} | {c}: "{gancho_do_swipe(c)}"' for o, c in cfg["doadores"])
        blocos.append(f"=== {stem}\nIdeia única: {ideia}\nNão citar: {', '.join(proib[stem])}\n"
                      f"Doadores:\n{doad}\n- origem do zero | hooks-nativos\nCorpo:\n{corpo}")
    t0 = time.time()
    h = [{"role": "user", "content": modelar.prompt("09-ganchos-doadores.md", ANUNCIOS="\n\n".join(blocos),
                                                    SKILL=modelar.skill_hooks())}]
    txt, _ = modelar.limpar(modelar.chamar(h, "ganchos do pacote"))
    # regra do 1 e forma nos ganchos: corta na mesma conversa o que escapar
    problemas = []
    for bloco in re.split(r"^===\s*", txt, flags=re.M):
        cab, _, resto = bloco.partition("\n")
        st = cab.strip()
        if st in proib:
            fora = [t for t in proib[st] if t.lower() in resto.lower()]
            if fora:
                problemas.append(f"{st}: cita {', '.join(fora)}")
            achou = modelar.achados("Corpo:\n" + resto)
            if achou:
                problemas.append(f"{st}: {'; '.join(achou)}")
    if problemas:
        h += [{"role": "assistant", "content": txt},
              {"role": "user", "content": "Corrija só os ganchos com estes problemas (regra do 1 ou forma), mantendo o doador "
                                          "de cada um. Devolva tudo no mesmo formato, sem comentário.\n\n" + "\n".join(problemas)}]
        txt, _ = modelar.limpar(modelar.chamar(h, "ganchos correção"))
    partes = {}
    for bloco in re.split(r"^===\s*", txt, flags=re.M):
        if bloco.strip():
            cab, _, resto = bloco.partition("\n")
            partes[cab.strip()] = resto.strip()
    resumo = [f"# Ganchos modelados de doadores ({time.strftime('%d/%m/%Y %H:%M')}), {time.time() - t0:.0f}s, modelo {a.modelo_claude}", ""]
    for stem in mapa:
        g = partes.get(stem, "(faltou)")
        bloco = f"G0 [abertura atual do corpo | doador do corpo]: {aberturas[stem]}\n\n{g}"
        f = pasta / f"{stem}.md"
        t = re.split(r"\n## Ganchos", f.read_text(encoding="utf-8"))[0].rstrip()
        f.write_text(t + f"\n\n## Ganchos (modelados de doadores)\n\n{bloco}\n", encoding="utf-8")
        resumo += [f"## {stem}", "", bloco, ""]
    if problemas:
        resumo += ["## Corrigido na segunda passada", *[f"- {p}" for p in problemas]]
    (pasta / "GANCHOS.md").write_text("\n".join(resumo) + "\n", encoding="utf-8")
    print("\n".join(resumo))


if __name__ == "__main__":
    main()
