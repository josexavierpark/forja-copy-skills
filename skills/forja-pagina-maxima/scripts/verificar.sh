#!/usr/bin/env bash
# Verifica uma página de vendas publicada.
# Uso:  ./verificar.sh https://lp.exemplo.com.br/slug/
set -uo pipefail
U="${1:?uso: ./verificar.sh <url-da-pagina-com-barra-final>}"
U="${U%/}/"
RAIZ="$(echo "$U" | sed -E 's|(https://[^/]+/).*|\1|')"
SEM_HTTPS="${U/https:/http:}"
IMG="${2:-}"

r(){ curl -s -o /dev/null -w "$2" --max-time 25 "$1"; }

echo "=========== RESPOSTAS ==========="
printf "%-40s %s\n" "página"                  "$(r "$U" '%{http_code} %{content_type}')"
printf "%-40s %s\n" "raiz do subdomínio"      "$(r "$RAIZ" '%{http_code}')"
printf "%-40s %s\n" "robots.txt"              "$(r "${RAIZ}robots.txt" '%{http_code}')"
printf "%-40s %s\n" "http (deve ser 301)"     "$(r "$SEM_HTTPS" '%{http_code} -> %{redirect_url}')"
printf "%-40s %s\n" "sem barra (deve ser 301)" "$(r "${U%/}" '%{http_code}')"
printf "%-40s %s\n" ".htaccess (deve ser 403)" "$(r "${RAIZ}.htaccess" '%{http_code}')"
printf "%-40s %s\n" "listagem img/ (403 ou 404)" "$(r "${U}img/" '%{http_code}')"

echo; echo "=========== CABEÇALHOS ==========="
curl -sI --max-time 25 "$U" | grep -iE "^HTTP|content-type|cache-control|robots|strict-transport|x-content-type|referrer|permissions"

echo; echo "=========== COMPRESSÃO ==========="
B=$(curl -s --max-time 25 "$U" | wc -c | tr -d ' ')
G=$(curl -s --max-time 25 -H "Accept-Encoding: gzip" "$U" --output - | wc -c | tr -d ' ')
echo "sem gzip: $B bytes   com gzip: $G bytes"

echo; echo "=========== IMAGEM (tipo tem que ser image/webp) ==========="
PRIMEIRA=$(curl -s --max-time 25 "$U" | grep -oE 'img/[A-Za-z0-9._-]+\.webp' | head -1)
if [ -n "$PRIMEIRA" ]; then
  printf "%-40s %s\n" "$PRIMEIRA" "$(r "${U}${PRIMEIRA}" '%{http_code} %{content_type}')"
else
  echo "nenhuma imagem .webp citada no HTML"
fi

echo; echo "=========== CONTEÚDO ==========="
H=$(curl -s --max-time 25 "$U")
echo "imagens citadas : $(echo "$H" | grep -oE 'img/[A-Za-z0-9._-]+\.webp' | sort -u | wc -l | tr -d ' ')"
echo "links de checkout: $(echo "$H" | grep -ciE 'pay\.hotmart|checkout|kiwify|monetizze')  (esperado: 2)"
echo "marcadores soltos: $(echo "$H" | grep -ciE '#CHECKOUT|\[MOCKUP|\[PRINT|\[FOTO|\[LOGO|lorem ipsum')  (esperado: 0)"
echo "em-dash          : $(echo "$H" | grep -c '—')  (esperado: 0)"
