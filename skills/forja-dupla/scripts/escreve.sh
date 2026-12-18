#!/bin/bash
# forja-dupla: manda o Gemini escrever a peça e devolve o texto limpo pelo stdout.
# O Claude é quem grava o arquivo final. O Gemini não escreve em disco e não roda comando.
set -euo pipefail

MODELO="gemini-3.1-pro-high"
SKILL=""; DOSSIE=""; SAIDA=""; PALAVRAS="180 a 220"; FORMATO=""; EXTRA=""; PRECO="nao"

uso() {
  cat <<'USO'
uso: escreve.sh --skill <nome> --dossie <arquivo.md> [opções]

  --skill     skill de copy que o Gemini deve seguir (forja-ads, forja-mini-vsl, ...)
  --dossie    caminho do dossiê, relativo à raiz do projeto
  --saida     onde gravar (opcional; sem isso, sai só no stdout)
  --palavras  faixa de tamanho, ex: "950 a 1050"    (padrão: 180 a 220)
  --formato   descrição do formato pedido, ex: "anúncio de feed, confissão de mãe"
  --modelo    padrão: gemini-3.1-pro-high
  --preco     a peça vende e precisa citar valor: usa [PREÇO] como marcador
              (sem esta flag, a peça é proibida de citar dinheiro, como em anúncio cold)
  --extra     instrução adicional colada no fim do prompt
USO
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --skill) SKILL="$2"; shift 2;;
    --dossie) DOSSIE="$2"; shift 2;;
    --saida) SAIDA="$2"; shift 2;;
    --palavras) PALAVRAS="$2"; shift 2;;
    --formato) FORMATO="$2"; shift 2;;
    --modelo) MODELO="$2"; shift 2;;
    --extra) EXTRA="$2"; shift 2;;
    --preco) PRECO="sim"; shift;;
    -h|--help) uso;;
    *) echo "opção desconhecida: $1" >&2; uso;;
  esac
done

[[ -z "$SKILL" || -z "$DOSSIE" ]] && uso
command -v agy >/dev/null || { echo "erro: agy não está no PATH" >&2; exit 2; }
[[ -f "$DOSSIE" ]] || { echo "erro: dossiê não encontrado: $DOSSIE" >&2; exit 2; }

if [[ "$PRECO" == "sim" ]]; then
  REGRA_PRECO="- Não invente preço: escreva [PREÇO] onde o valor entraria."
else
  REGRA_PRECO="- Proibido citar preço, valor, desconto ou qualquer quantia em dinheiro, em qualquer contexto."
fi

PROMPT="Use a skill $SKILL. Leia o SKILL.md dela por completo e siga todas as restrições absolutas.

Leia o dossiê em $DOSSIE.

Escreva a peça em português do Brasil${FORMATO:+, no formato: $FORMATO}.

REGRAS DE SAÍDA, siga à risca:
- Devolva APENAS o texto da peça, pronto para uso.
- Sem metadata, sem título, sem cabeçalho, sem rótulo de bloco, sem numeração, sem comentário seu, sem explicação.
- Entre $PALAVRAS palavras.
${REGRA_PRECO}
- NÃO rode nenhum script, comando de terminal ou validador. Apenas leia arquivos e escreva o texto. A auditoria acontece depois, fora daqui.${EXTRA:+
- $EXTRA}"

TMP="$(mktemp -t forjadupla)"
trap 'rm -f "$TMP" "$TMP.err"' EXIT

for tentativa in 1 2; do
  agy -p "$PROMPT" --model "$MODELO" --output-format json < /dev/null > "$TMP" 2> "$TMP.err" || true
  if python3 -c "
import json,sys
try: d=json.load(open('$TMP'))
except Exception: sys.exit(1)
sys.exit(0 if (d.get('response') or '').strip() else 1)" 2>/dev/null; then break; fi
  [[ $tentativa -eq 1 ]] && echo "[forja-dupla] chamada falhou, tentando de novo..." >&2
done

python3 - "$TMP" "$TMP.err" "${SAIDA:-}" <<'PY'
import json, sys, pathlib
bruto, erro, saida = sys.argv[1], sys.argv[2], sys.argv[3]
try:
    d = json.load(open(bruto, encoding="utf-8"))
except Exception:
    sys.stderr.write("falhou: o agy não devolveu JSON.\n" + open(erro, encoding="utf-8").read()[:600] + "\n")
    sys.exit(3)
texto = (d.get("response") or "").strip()
if not texto:
    sys.stderr.write("falhou: resposta vazia.\n" + open(erro, encoding="utf-8").read()[:600] + "\n")
    sys.exit(3)
u = d.get("usage", {})
sys.stderr.write(
    f"[forja-dupla] {d.get('status')} · {round(d.get('duration_seconds',0),1)}s · "
    f"{len(texto.split())} palavras · entrada {u.get('input_tokens')} · saída {u.get('output_tokens')}\n")
if saida:
    p = pathlib.Path(saida); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texto + "\n", encoding="utf-8")
    sys.stderr.write(f"[forja-dupla] gravado em {saida}\n")
print(texto)
PY
