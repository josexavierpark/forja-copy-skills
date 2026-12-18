#!/bin/bash
# Escritor DeepSeek da forja tripla (pela API). Mesma interface do escreve-gpt.sh.
exec python3 "$(dirname "$0")/escreve-deepseek.py" "$@"
