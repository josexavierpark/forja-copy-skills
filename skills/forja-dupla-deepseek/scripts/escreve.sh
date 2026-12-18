#!/bin/bash
# forja-dupla-deepseek: mesma interface do escreve.sh da forja-dupla, com o DeepSeek no lugar do Gemini.
exec python3 "$(dirname "$0")/escreve.py" "$@"
