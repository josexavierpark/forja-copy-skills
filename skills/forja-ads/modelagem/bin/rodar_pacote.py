#!/usr/bin/env python3
"""Escritor da remessa: pega o selecao.json aprovado e roda a modelagem do autor do método nos 3 modelos da
forja tripla, em paralelo, um processo e uma subpasta por modelo; depois, os ganchos de cada subpasta
pelos doadores da seleção (Opus).

  sonnet/  claude -p, Sonnet 5.5
  flash/   API DeepSeek, V4.1 Flash
  sol/     Codex, GPT 5.6 Sol (esforço low)

Uso: rodar_pacote.py <pasta da remessa com selecao.json> [--ficha-oferta fichas/<oferta>.md] [--sem-ganchos]

selecao.json: {"oferta": "<nome>", "anuncios": [{"codigo": "<CÓDIGO>", "ficha": "<ficha de ideia única>",
               "formato": "<opcional>", "ganchos": [["orgânico","ORG-<n>"],["nicho","<código>"],["outro nicho","<código>"]]}]}
A --ficha-oferta só serve de reserva: cada anúncio usa a própria ficha de ideia única (regra do 1).
"""
import argparse, concurrent.futures as cf, json, pathlib, subprocess, sys, time

AQUI = pathlib.Path(__file__).resolve().parent
MOTORES = {"sonnet": ["--motor", "claude", "--modelo-claude", "sonnet"],
           "flash": ["--motor", "deepseek", "--modelo-deepseek", "deepseek-flash"],
           "sol": ["--motor", "codex", "--modelo-gpt", "gpt-5.6-sol", "--esforco-gpt", "low"]}


def rodar(cmd, log):
    with open(log, "w") as f:
        return subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, timeout=3600).returncode


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pasta")
    ap.add_argument("--ficha-oferta", help="ficha geral da oferta (padrão: fichas/<oferta>.md)")
    ap.add_argument("--sem-ganchos", action="store_true")
    a = ap.parse_args()
    pasta = pathlib.Path(a.pasta)
    sel = json.loads((pasta / "selecao.json").read_text(encoding="utf-8"))
    ficha = a.ficha_oferta or str(AQUI.parent / "fichas" / f"{sel['oferta']}.md")
    base = [sys.executable, str(AQUI / "modelar.py"), "--ficha", ficha, "--hooks", "0"]
    for ad in sel["anuncios"]:
        base += ["--anuncio", ad["codigo"], "--ficha-anuncio", f"{ad['codigo']}={ad['ficha']}"]
        if ad.get("formato"):
            base += ["--formato", f"{ad['codigo']}={ad['formato']}"]
    t0 = time.time()
    with cf.ThreadPoolExecutor(max_workers=3) as ex:
        futuros = {m: ex.submit(rodar, base + ["--pasta", str(pasta / m)] + extra, pasta / f"escritor-{m}.log")
                   for m, extra in MOTORES.items()}
        codigos = {m: f.result() for m, f in futuros.items()}
    resumo = [f"# Remessa {pasta.name}", "", f"Escritor nos 3 modelos em {time.time() - t0:.0f}s: "
              + ", ".join(f"{m} {'ok' if c == 0 else 'FALHOU (ver escritor-' + m + '.log)'}" for m, c in codigos.items())]
    if not a.sem_ganchos:
        mapa = {f"ad-{ad['codigo']}-original": {"ficha": ad["ficha"], "doadores": ad["ganchos"]} for ad in sel["anuncios"]}
        (pasta / "mapa-ganchos.json").write_text(json.dumps(mapa, ensure_ascii=False, indent=1), encoding="utf-8")
        t1 = time.time()
        with cf.ThreadPoolExecutor(max_workers=3) as ex:
            gs = {m: ex.submit(rodar, [sys.executable, str(AQUI / "ganchos.py"), "--pasta", str(pasta / m),
                                       "--mapa", str(pasta / "mapa-ganchos.json")], pasta / f"ganchos-{m}.log")
                  for m in MOTORES if codigos[m] == 0}
            resumo.append(f"Ganchos (Opus) em {time.time() - t1:.0f}s: "
                          + ", ".join(f"{m} {'ok' if f.result() == 0 else 'FALHOU'}" for m, f in gs.items()))
    resumo += ["", "Cada anúncio está em sonnet/, flash/ e sol/ (ad-CÓDIGO-original.md), com o relatório MODELAGEM.md "
                   "e os ganchos em GANCHOS.md de cada subpasta."]
    (pasta / "REMESSA.md").write_text("\n".join(resumo) + "\n", encoding="utf-8")
    print("\n".join(resumo))


if __name__ == "__main__":
    main()
