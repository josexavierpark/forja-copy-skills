#!/bin/bash
# empacotar_dna.sh <pasta-da-skill-copiada> [caminho-da-dna-no-destino]
# Para exportar uma skill (repositório, servidor de automação) sem depender da forja-skill instalada:
# copia a DNA central para <skill>/dna-central/ com um carimbo de versão e troca, nos .md e no
# ESCRITOR.md da CÓPIA, o caminho ~/.claude/skills/forja-skill/dna pelo caminho dado (padrão: o
# relativo dna-central). Nunca rode na skill instalada: só na cópia que vai sair.
set -euo pipefail
DEST="${1:?uso: empacotar_dna.sh <pasta-da-skill-copiada> [caminho-da-dna-no-destino]}"
[[ "$(cd "$DEST" && pwd)" == "$HOME/.claude/skills/"* ]] && { echo "recusado: isso é a skill instalada; rode na cópia" >&2; exit 2; }
NOVO="${2:-dna-central}"
SRC="$(cd "$(dirname "$0")/../dna" && pwd)"
mkdir -p "$DEST/dna-central"
cp "$SRC"/regras.md "$SRC"/forma.json "$SRC"/scan_forma.py "$SRC"/juizo.md "$DEST/dna-central/"
VERSAO=$(python3 -c "import json;print(json.load(open('$SRC/forma.json'))['versao'])")
echo "DNA central da forja-skill, versão $VERSAO, empacotada em $(date +%F)." > "$DEST/dna-central/VERSAO"
grep -rl "forja-skill/dna" "$DEST" --include="*.md" --include="*.json" 2>/dev/null | while read -r f; do
  sed -i '' "s#~/.claude/skills/forja-skill/dna#$NOVO#g; s#\$HOME/.claude/skills/forja-skill/dna#$NOVO#g" "$f"
done
echo "DNA $VERSAO empacotada em $DEST/dna-central"
