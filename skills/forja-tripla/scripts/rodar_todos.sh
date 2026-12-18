#!/bin/bash
# rodar_todos.sh <pasta-do-lote> <deepseek|sol|luna> [parte] [total]
# Roda em série os briefs daquele escritor (specs.json: campo "escritor"). Para paralelizar, abra várias partes: 0 3, 1 3, 2 3.
P="$(cd "$1" && pwd)"; W=$2; PT=${3:-0}; T=${4:-1}; AQUI="$(cd "$(dirname "$0")" && pwd)"
PFX=$(bash -c "source '$P/config.sh' >/dev/null 2>&1; echo \${PREFIXO:-cta}")
for i in $(python3 -c "import json;print(' '.join(str(s['n']) for s in [s for s in json.load(open('$P/specs.json')) if s['escritor']=='$W'][$PT::$T]))"); do
  N=$(printf "%03d" $i)
  [[ -s "$P/$W/$PFX-$N.md" ]] && { echo "[$W] $N já existe"; continue; }
  bash "$AQUI/rodar.sh" "$P" $W $i 2>&1 | grep -v "^$" | tail -2
  [[ -s "$P/$W/$PFX-$N.md" ]] && echo "[$W] $N ok $(wc -w < "$P/$W/$PFX-$N.md")p $(date +%H:%M:%S)" || echo "[$W] $N FALHOU"
done
echo "[$W] FIM $(date +%H:%M:%S)"
