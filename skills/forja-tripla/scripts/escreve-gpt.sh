#!/bin/bash
# escreve-gpt.sh: um modelo GPT pelo Codex CLI (login da assinatura ChatGPT) escreve a peça.
# Padrão da forja tripla desde 11/11/2026: GPT-5.6 Sol no esforço low ("leve").
# Mesma interface do escreve.sh da forja-dupla. O Luna só lê arquivos; quem grava é este script.
set -uo pipefail
# Ordem: $CODEX_BIN, codex no PATH, extensão do ChatGPT no Antigravity (Mac).
CODEX="${CODEX_BIN:-$(command -v codex 2>/dev/null || ls -d ~/.antigravity-ide/extensions/openai.chatgpt-*/bin/macos-aarch64/codex 2>/dev/null | sort -V | tail -1)}"
MODELO="gpt-5.6-sol"; ESFORCO="low"; SKILL=""; DOSSIE=""; SAIDA=""; PALAVRAS="180 a 220"; FORMATO=""; EXTRA=""; ANEXOS=()
while [[ $# -gt 0 ]]; do case "$1" in
  --skill) SKILL="$2"; shift 2;; --dossie) DOSSIE="$2"; shift 2;; --saida) SAIDA="$2"; shift 2;;
  --palavras) PALAVRAS="$2"; shift 2;; --formato) FORMATO="$2"; shift 2;; --modelo) MODELO="$2"; shift 2;; --esforco) ESFORCO="$2"; shift 2;;
  --extra) EXTRA="$2"; shift 2;; --anexo) ANEXOS+=("$2"); shift 2;; *) echo "opção desconhecida: $1" >&2; exit 1;; esac; done
[[ -x "$CODEX" ]] || { echo "erro: codex não encontrado" >&2; exit 2; }
FONTE="SKILL.md"; [[ -f "$HOME/.claude/skills/$SKILL/ESCRITOR.md" ]] && FONTE="ESCRITOR.md"  # cartão do escritor, quando existe
# Modo colado: dentro de container o sandbox do Codex (bubblewrap, desde o 0.163) não cria namespace e
# o GPT não consegue ler arquivo nenhum ("bwrap: No permissions to create a new namespace", second
# servidor, 20/11/2026). Aí este script lê tudo e cola no pedido; o GPT não roda comando. No Mac nada muda.
# FORJA_GPT_COLADO=1 força, =0 desliga; o padrão detecta.
COLADO="${FORJA_GPT_COLADO:-auto}"
if [[ "$COLADO" == "auto" ]]; then
  COLADO=0; [[ "$(uname)" == "Linux" ]] && ! unshare -Urm --propagation slave true 2>/dev/null && COLADO=1
fi
if [[ "$COLADO" == "1" ]]; then
  LER="Tudo de que você precisa está colado neste pedido. Não rode nenhum comando e não tente abrir arquivo: os caminhos citados abaixo já estão colados aqui.

===== CARTÃO DA SKILL $SKILL ($FONTE): siga todas as regras =====
$(cat "$HOME/.claude/skills/$SKILL/$FONTE")

===== DOSSIÊ ($DOSSIE) =====
$(cat "$DOSSIE")"
  for a in ${ANEXOS[@]+"${ANEXOS[@]}"}; do LER="$LER

===== ANEXO ($a) =====
$(cat "$a")"; done
else
  LER="Use a skill $SKILL: leia o arquivo $HOME/.claude/skills/$SKILL/$FONTE por completo e siga todas as regras dele.

Leia o dossiê em $DOSSIE.${ANEXOS[*]:+

Leia também: ${ANEXOS[*]}.}"
fi
PROMPT="$LER

Escreva a peça em português do Brasil${FORMATO:+, no formato: $FORMATO}.

REGRAS DE SAÍDA, siga à risca:
- Sua resposta final é APENAS o texto da peça, pronto para uso.
- Sem metadata, sem título, sem cabeçalho, sem rótulo de bloco, sem numeração, sem comentário seu, sem explicação, sem markdown.
- Entre $PALAVRAS palavras.
- Proibido citar preço, valor, desconto ou qualquer quantia em dinheiro, salvo exceção dita abaixo.
- Não crie, edite nem apague arquivo.$([[ "$COLADO" == "1" ]] || echo " Só leia os arquivos indicados.")${EXTRA:+
- $EXTRA}"
[[ "$COLADO" == "1" ]] && PROMPT="$PROMPT
- Se alguma instrução acima mandar ler arquivo, ignore: todos já estão colados neste pedido. Não rode comando."
CFG=(); [[ -n "$ESFORCO" ]] && CFG=(-c "model_reasoning_effort=\"$ESFORCO\"")
TMP="$(mktemp "${TMPDIR:-/tmp}/forjagpt.XXXXXX")"; trap 'rm -f "$TMP" "$TMP.log"' EXIT
for t in 1 2; do
  "$CODEX" exec -m "$MODELO" ${CFG[@]+"${CFG[@]}"} --skip-git-repo-check --ephemeral -s read-only -C "$(dirname "$DOSSIE")" -o "$TMP" "$PROMPT" < /dev/null > "$TMP.log" 2>&1
  [[ -s "$TMP" ]] && break; echo "[forja-gpt] tentativa $t falhou: $(tail -3 "$TMP.log")" >&2
done
[[ -s "$TMP" ]] || exit 3
echo "[forja-gpt] $MODELO${ESFORCO:+ ($ESFORCO)}$([[ "$COLADO" == "1" ]] && echo " · colado") · $(wc -w < "$TMP" | tr -d ' ') palavras" >&2
if [[ -n "$SAIDA" ]]; then mkdir -p "$(dirname "$SAIDA")"; cp "$TMP" "$SAIDA"; fi
cat "$TMP"
