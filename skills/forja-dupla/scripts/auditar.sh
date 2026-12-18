#!/bin/bash
# forja-dupla: auditoria de FORMA. Slop Score + scan de regras + sinais de ritmo.
# Não audita veracidade: prova, número e escassez são conferidos à mão pelo autor do método.
set -uo pipefail

ANTISLOP="${ANTISLOP_DIR:-$HOME/.claude/skills/forja-ads/scripts}"

[[ $# -eq 0 ]] && { echo "uso: auditar.sh <arquivo.md> [outro.md ...]"; echo "     passe juntas as N peças do MESMO autor, senão o templating não é medido"; exit 1; }

# caminhos absolutos: o validador roda a partir da pasta dele
ABS=()
for f in "$@"; do
  [[ -f "$f" ]] || { echo "erro: arquivo não encontrado: $f" >&2; exit 2; }
  ABS+=("$(cd "$(dirname "$f")" && pwd)/$(basename "$f")")
done

echo "═══ SLOP SCORE ═══"
if [[ -f "$ANTISLOP/slop_copy.py" ]]; then
  ( cd "$ANTISLOP" && python3 slop_copy.py score "${ABS[@]}" 2>&1 ) \
    | grep -E "SLOP SCORE|concisao|templating|ritmo|tells|perde principalmente|frase media|par mais parecido|esqueletos|nenhum eixo|^[a-zA-Z0-9_./-]+\.md$"
else
  echo "(validador não encontrado em $ANTISLOP; defina ANTISLOP_DIR)"
fi

[[ $# -eq 1 ]] && echo "
aviso: uma peça só. O eixo templating não é medido assim. Rode o conjunto do mesmo autor junto."

echo
echo "═══ SCAN DE REGRAS ═══"
python3 - "${ABS[@]}" <<'PY'
import re, sys

regras = {
 "em-dash":            lambda t: "—" in t or "--" in t,
 "'não é X, é Y'":     lambda t: bool(re.search(r'\b[Nn]ão (é|era|foi|está|estava|tem|tenho) [^.]{2,45}[,.] ?(é|É|e sim|Ele é|Ela é|Você tem)\b', t)),
 "'Não X. Não Y.'":    lambda t: bool(re.search(r'\bNão [^.\n]{2,40}\.\s*Não [^.\n]{2,40}\.', t)),
 "palavra-vício":      lambda t: bool(re.search(r'\b(outrossim|vale ressaltar|é importante destacar|em suma|dessa forma|consequentemente|ademais|jornada|mergulh\w+|alavanc\w+|empoder\w+|transformador\w*|holístic\w+|ecossistema|paradigma|sinergia|potencializar|catalisador)\b', t, re.I)),
 "CTA fraca":          lambda t: bool(re.search(r'clique aqui|saiba mais|garanta seu|adquira agora|descubra agora|transforme sua vida|aproveite essa oportunidade', t, re.I)),
 "abertura-cacoete":   lambda t: bool(re.search(r'você sabia que|e se eu te dissesse|imagine só|nos dias de hoje|você já se perguntou|olá, tudo bem', t, re.I)),
 "voz de especialista":lambda t: bool(re.search(r'\b(meu nome é|eu sou o|eu sou a|gravei uma aula|preparei uma aula|eu montei o meu método)\b', t, re.I)),
}

def ritmo(t):
    fr = [f.strip() for f in re.split(r'[.!?]+', t) if f.strip()]
    if not fr: return None
    comp = [len(f.split()) for f in fr]
    media = sum(comp)/len(comp)
    curtas = sum(1 for c in comp if c <= 6)/len(comp)*100
    metro, maior = 1, 1
    for a, b in zip(comp, comp[1:]):
        metro = metro+1 if abs(a-b) <= 3 else 1
        maior = max(maior, metro)
    return media, curtas, maior

for f in sys.argv[1:]:
    t = open(f, encoding="utf-8").read()
    v = [n for n, fn in regras.items() if fn(t)]
    r = ritmo(t)
    print(f"\n{f}")
    print(f"  regras   : {', '.join(v) if v else 'nenhuma violação'}")
    if r:
        media, curtas, metro = r
        alerta = []
        if metro >= 6: alerta.append(f"metrônomo de {metro} frases seguidas")
        if curtas < 15: alerta.append(f"só {curtas:.0f}% de frases curtas")
        if media > 18: alerta.append(f"frase média longa ({media:.1f})")
        if media < 10: alerta.append(f"frase média curta demais ({media:.1f}), monotonia picada")
        print(f"  ritmo    : média {media:.1f} palavras · curtas {curtas:.0f}% · maior sequência no mesmo compasso: {metro}")
        print(f"  atenção  : {'; '.join(alerta) if alerta else 'nenhum sinal'}")
PY

echo
echo "═══ FICA PARA A CONFERÊNCIA MANUAL ═══"
echo "prova inventada, número, nome de depoimento, escassez e afirmação de fato."
echo "aponte em nota separada, sem alterar o texto."
