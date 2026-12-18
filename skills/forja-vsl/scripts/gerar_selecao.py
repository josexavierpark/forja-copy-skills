# -*- coding: utf-8 -*-
"""gerar_selecao.py: monta swipe/_selecao.md, a tabela de seleção do swipe de VSLs.

Uma linha por ficha, com os campos que servem para ESCOLHER VSLs (forja-oferta, forja-vsl):
código, subnicho, formato, duração, pós-quiz, preço, sinal de performance, sexy cause nomeada ou não,
One Belief resumida e arquivo. Lê só as fichas; não mexe no _index.md.
Rode depois de catalogar uma VSL nova:
  python3 ~/.claude/skills/swipe-vsl/scripts/gerar_selecao.py"""
import re, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent / "swipe"


def campo(texto, nome):
    """Aceita '- Nome: valor' e o formato compacto '- A: x | Nome: valor | C: y'."""
    m = re.search(rf"(?:^|\|)[-*\s]*\**{nome}\**\s*:\**\s*([^|\n]+)", texto, re.M | re.I)
    return m.group(1).strip() if m else ""


TITULOS = {0: r"0\b", 1: r"(?:1\b|Resumo estrat)", 4: r"(?:4\b|.*7 perguntas)"}


def secao(texto, numero):
    """Acha a seção pelo número ou pelo título (as fichas compactas não numeram)."""
    m = re.search(rf"^## {TITULOS.get(numero, str(numero))}.*?$(.*?)(?=^## |\Z)", texto, re.M | re.S)
    if m:
        return m.group(1)
    if numero == 0:  # ficha compacta: os metadados ficam antes da primeira seção
        m = re.search(r"\A(.*?)(?=^## )", texto, re.M | re.S)
        return m.group(1) if m else ""
    return ""


def curto(s, n):
    s = re.sub(r"\s+", " ", s.replace("|", "/")).strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def preco(texto):
    """Condição de compra (pergunta 6 das 7 da oferta); sem ela, vazio."""
    alvo = secao(texto, 4)
    m = re.search(r"^\s*6\.\s*\**[^:*]*\**:?\**\s*(.+)$", alvo, re.M)
    if not m:
        return ""
    cond = m.group(1)
    v = re.findall(r"\d+x (?:de )?(?:R\$|US?\$|\$) ?[\d.,]+|(?:R\$|US?\$|\$|€) ?[\d.,]+", cond)
    return curto(" ou ".join(dict.fromkeys(v)), 30) if v else curto(cond, 30)


def main():
    linhas = []
    for f in sorted(RAIZ.glob("*/VSL-*.md")):
        t = f.read_text(encoding="utf-8")
        cod = re.match(r"(VSL-[A-Z]+-\d+)", f.name).group(1)
        meta = secao(t, 0)
        formato = campo(meta, "Formato")
        dur = campo(meta, r"Duração(?: estimada| aproximada)?")
        origem = campo(meta, r"Origem\s*/\s*performance")
        dias = re.search(r"(\d+)\s*dias", origem)
        anuncios = re.search(r"(\d+)\s*an[úu]ncios", origem)
        perf = " · ".join(x for x in [f"{dias.group(1)} dias" if dias else "", f"{anuncios.group(1)} anúncios" if anuncios else ""] if x)
        quiz = "sim" if re.search(r"quiz", formato + " " + origem, re.I) else ""
        sexy = "não nomeada" if re.search(r"sexy cause[^\n]{0,60}não nomead", t, re.I) else ""
        ob = campo(secao(t, 1), "One Belief")
        linhas.append(f"| {cod} | {curto(campo(meta, 'Subnicho'), 40)} | {curto(formato, 45)} | {curto(dur, 14)} | {quiz} | "
                      f"{preco(t)} | {perf} | {sexy} | {curto(ob, 110)} | {f.parent.name}/{f.name} |")
    cab = ["# Swipe VSL: tabela de seleção", "",
           "Gerada por `scripts/gerar_selecao.py` a partir das fichas (não editar à mão). Serve para escolher VSLs por subnicho, "
           "formato, duração, pós-quiz, preço e sinal de performance. Campo vazio = a ficha não traz o dado.", "",
           f"{len(linhas)} VSLs.", "",
           "| Código | Subnicho | Formato | Duração | Pós-quiz | Preço | Performance | Sexy cause | One Belief | Arquivo |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    (RAIZ / "_selecao.md").write_text("\n".join(cab + linhas) + "\n", encoding="utf-8")
    print(f"_selecao.md: {len(linhas)} VSLs")


if __name__ == "__main__":
    main()
