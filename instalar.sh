#!/usr/bin/env bash
# Instala as skills deste pacote no Claude Code (~/.claude/skills).
# Se uma skill com o mesmo nome já existir, a versão antiga vai para ~/.claude/skills-backup/<data>/ antes da cópia.
# Uso: bash instalar.sh
set -euo pipefail

PACOTE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="$HOME/.claude/skills"
BACKUP="$HOME/.claude/skills-backup/$(date +%Y-%m-%d-%H%M%S)"

mkdir -p "$DEST"
n=0
for d in "$PACOTE"/skills/*/; do
  s="$(basename "$d")"
  if [ -e "$DEST/$s" ] || [ -L "$DEST/$s" ]; then
    mkdir -p "$BACKUP"
    mv "$DEST/$s" "$BACKUP/$s"
    echo "  versão antiga de $s guardada em $BACKUP/$s"
  fi
  cp -R "${d%/}" "$DEST/$s"
  echo "  ok: $s"
  n=$((n+1))
done

for d in "$PACOTE"/skills/*/; do
  find "$DEST/$(basename "$d")" \( -name "*.sh" -o -name "*.py" \) -exec chmod +x {} + 2>/dev/null || true
done

echo
echo "$n skill(s) instalada(s) em $DEST"
echo "Agora rode:  bash \"$PACOTE/verificar.sh\""
echo "Depois feche e abra o Claude Code para ele carregar as skills."
