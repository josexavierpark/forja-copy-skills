#!/bin/bash
# rodar.sh <pasta-do-lote> <deepseek|sol|luna> <n>
# Padrão desde 11/11/2026: deepseek = deepseek-flash (V4.1-Flash); sol = gpt-5.6-sol no esforço low.
# luna (gpt-5.6-luna) e MODELO_DEEPSEEK=deepseek-v4-pro no config.sh continuam aceitos para lotes antigos.
# A pasta tem: config.sh (SKILL, DOSSIE, FORMATO_BASE, EXTRA, ANEXOS), briefs/brief-NNN.md e specs.json.
# O brief precisa das linhas "- Tamanho: X a Y palavras" e "- Voz e formato: ...".
set -uo pipefail
P="$(cd "$1" && pwd)"; W=$2; N=$(printf "%03d" $3)
source "$P/config.sh"
PFX="${PREFIXO:-cta}"   # nome do arquivo de saída: cta-NNN.md por padrão; a forja-oferta usa PREFIXO=cand
BRIEF="$P/briefs/brief-$N.md"
PAL=$(grep -m1 "^- Tamanho:" "$BRIEF" | sed 's/.*: //; s/ palavras//')
VOZ=$(grep -m1 "^- Voz e formato:" "$BRIEF" | sed 's/.*formato: //')
FORMATO="$FORMATO_BASE${VOZ:+, na voz e formato: $VOZ}"
AQUI="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$P/$W"
if [[ "$W" == "sol" || "$W" == "luna" ]]; then
  if [[ "$W" == "sol" ]]; then MOD="${MODELO_GPT:-gpt-5.6-sol}"; ESF="${ESFORCO_GPT:-low}"; else MOD="gpt-5.6-luna"; ESF=""; fi
  GA=(--anexo "$BRIEF"); for a in ${ANEXOS[@]+"${ANEXOS[@]}"}; do GA+=(--anexo "$a"); done
  bash "$AQUI/escreve-gpt.sh" --modelo "$MOD" --esforco "$ESF" --skill "$SKILL" --dossie "$DOSSIE" "${GA[@]}" --saida "$P/$W/$PFX-$N.md" --palavras "$PAL" --formato "$FORMATO" \
    --extra "Leia também, obrigatoriamente: o brief desta peça em $BRIEF e estes arquivos: ${ANEXOS[*]:-}. Para ler use só comandos de leitura (cat, sed, head); não rode mais nada. $EXTRA" > /dev/null
elif [[ "$W" == "deepseek" ]]; then
  ARGS=(); for a in ${ANEXOS[@]+"${ANEXOS[@]}"}; do ARGS+=(--anexo "$a"); done
  bash ~/.claude/skills/forja-dupla-deepseek/scripts/escreve.sh --skill "$SKILL" --modelo "${MODELO_DEEPSEEK:-deepseek-flash}" \
    --dossie "$DOSSIE" --anexo "$BRIEF" ${ARGS[@]+"${ARGS[@]}"} --saida "$P/$W/$PFX-$N.md" --palavras "$PAL" --formato "$FORMATO" \
    --extra "$EXTRA Não rode comando de terminal." --timeout 600 > /dev/null
else
  echo "escritor desconhecido: $W (Sonnet roda por subagente, não por aqui)" >&2; exit 1
fi
