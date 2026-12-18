# -*- coding: utf-8 -*-
"""verificar_skill.py <pasta-da-skill>: o que o publish da forja-skill confere antes de instalar.

Confere: tamanho do SKILL.md, ESCRITOR.md presente e curto, forma.local.json válido, links relativos
que resolvem, exemplos BOM que passam no scan central, caminhos pessoais, ênfase em caixa alta e
cópia antiga da DNA. Sai com código 1 se houver falha (aviso não reprova)."""
import json, re, sys, pathlib, subprocess

DNA = pathlib.Path(__file__).resolve().parent.parent / "dna"
ENFASE = re.compile(r"\b(NUNCA|SEMPRE|OBRIGATÓRI[OA]|INVIOLÁVE(L|IS)|REGRA SUPREMA|REGRA DE FERRO|CRÍTICO|PROIBIDO)\b")
MARCA_BOM = re.compile(r"^\s*(?:[-*>]\s*)?\**(?:BOM|GOOD|Bom|Certo|✓)\b[^:]*:\**\s*(.+)$")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    raiz = pathlib.Path(sys.argv[1]).expanduser().resolve()
    falhas, avisos = [], []
    skill = raiz / "SKILL.md"
    if not skill.exists():
        sys.exit(f"sem SKILL.md em {raiz}")
    n = len(skill.read_text(encoding="utf-8").split())
    if n > 650:
        falhas.append(f"SKILL.md com {n} palavras (alvo: até 500)")
    elif n > 500:
        avisos.append(f"SKILL.md com {n} palavras (alvo: até 500)")

    esc = raiz / "ESCRITOR.md"
    if not esc.exists():
        falhas.append("falta ESCRITOR.md (cartão do escritor externo)")
    else:
        linhas = len(esc.read_text(encoding="utf-8").splitlines())
        if linhas > 80:
            avisos.append(f"ESCRITOR.md com {linhas} linhas (alvo: até 70)")
        if re.search(r"\]\([^)]+\)", esc.read_text(encoding="utf-8")):
            falhas.append("ESCRITOR.md tem link: o escritor externo não abre arquivo")

    loc = raiz / "forma.local.json"
    if not loc.exists():
        falhas.append("falta forma.local.json")
    else:
        try:
            dados = json.loads(loc.read_text(encoding="utf-8"))
            opc = json.load(open(DNA / "forma.json", encoding="utf-8"))["opcionais"]
            for a in dados.get("ativar", []):
                if a not in opc:
                    falhas.append(f"forma.local.json liga opcional inexistente: {a}")
        except Exception as e:
            falhas.append(f"forma.local.json inválido: {e}")

    if (raiz / "dna" / "ai-tells.md").exists():
        avisos.append("skill ainda carrega cópia antiga da DNA (dna/ai-tells.md): aponte para a DNA central")

    exemplos = []
    for md in raiz.rglob("*.md"):
        texto = md.read_text(encoding="utf-8")
        rel = md.relative_to(raiz)
        for alvo in re.findall(r"\]\(([^)#]+?\.md)(?:#[^)]*)?\)", texto):
            if alvo.startswith("http"):
                continue
            if not (md.parent / alvo).resolve().exists():
                falhas.append(f"link quebrado em {rel}: {alvo}")
        for m in re.finditer(r"/Users/|/Volumes/", texto):
            falhas.append(f"caminho pessoal em {rel}")
            break
        enf = ENFASE.findall(texto)
        if len(enf) >= 3:
            avisos.append(f"{rel}: {len(enf)} palavras de ênfase em caixa alta (prefira frase declarativa com motivo)")
        for linha in texto.splitlines():
            m = MARCA_BOM.match(linha)
            if m:
                exemplos.append((rel, m.group(1).strip().strip('"“”')))

    if exemplos:
        tmp = raiz / ".verificar_exemplos"
        tmp.mkdir(exist_ok=True)
        for i, (rel, ex) in enumerate(exemplos):
            (tmp / f"ex{i:03d}.md").write_text(ex, encoding="utf-8")
        r = subprocess.run(["python3", str(DNA / "scan_forma.py"), str(tmp)], capture_output=True, text=True)
        for linha in r.stdout.splitlines():
            if linha.startswith("FALHA"):
                i = int(re.search(r"ex(\d+)", linha).group(1))
                falhas.append(f"exemplo BOM reprovado no scan ({exemplos[i][0]}): {linha.split(':', 1)[1].strip()}")
        for f in tmp.glob("*.md"):
            f.unlink()
        tmp.rmdir()

    for a in avisos:
        print("AVISO", a)
    for f in falhas:
        print("FALHA", f)
    print(f"\n{raiz.name}: {len(falhas)} falha(s), {len(avisos)} aviso(s), {len(exemplos)} exemplo(s) BOM conferido(s)")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
