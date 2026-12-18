#!/usr/bin/env bash
# Empacota UMA página de vendas para subir em <subdominio>/<slug>/
#
# Uso:  ./empacotar-pagina.sh <arquivo.html> <pasta-de-imagens> <slug>
# Ex.:  ./empacotar-pagina.sh index-v2.html img desafio-berco
#
# A trava existe porque a pasta de trabalho e o site são coisas diferentes: o
# README, a versão antiga e o material do cliente NÃO podem ir para uma URL
# pública. Este script é a única definição do que é "o site", e ele aborta em
# vez de empacotar na dúvida.
set -euo pipefail

HTML="${1:?informe o arquivo html}"
IMGDIR="${2:?informe a pasta de imagens}"
SLUG="${3:?informe o slug da pagina}"
SAIDA="$SLUG.zip"
TMP="$(mktemp -d)"

mkdir -p "$TMP/$SLUG/img"
cp "$HTML" "$TMP/$SLUG/index.html"
cp "$IMGDIR"/*.webp "$TMP/$SLUG/img/" 2>/dev/null || true

# 1. nada além de html e webp entra
SUJO=$(find "$TMP/$SLUG" -type f ! -name "index.html" ! -name "*.webp" || true)
[ -n "$SUJO" ] && { echo "ABORTADO. Arquivo indevido no pacote:"; echo "$SUJO"; exit 1; }

# 2. nenhum marcador de pendência sobrevive
for MARCA in "#CHECKOUT" "[MOCKUP" "[PRINT" "[FOTO" "[LOGO" "lorem ipsum"; do
  if grep -qiF -- "$MARCA" "$TMP/$SLUG/index.html"; then
    echo "ABORTADO. Ainda há marcador de pendência no HTML: $MARCA"; exit 1
  fi
done

# 3. toda imagem citada no HTML precisa existir no pacote
python3 - "$TMP/$SLUG" <<'PY'
import re, os, sys
d = sys.argv[1]
html = open(os.path.join(d, "index.html"), encoding="utf-8").read()
refs = set(re.findall(r'src="(img/[^"]+)"', html))
faltando = [r for r in refs if not os.path.exists(os.path.join(d, r))]
if faltando:
    print("ABORTADO. Imagem citada no HTML e ausente no pacote:", faltando); sys.exit(1)
sobrando = [f for f in os.listdir(os.path.join(d, "img")) if "img/" + f not in refs]
if sobrando:
    print("Aviso: imagem no pacote que o HTML não usa:", sobrando)
print(f"ok: {len(refs)} imagens conferidas")
PY

# 4. os links de checkout batem com um dos dois modelos de preco
python3 - "$TMP/$SLUG" <<'PYCHK'
import re, os, sys
from collections import Counter
d = sys.argv[1]
html = open(os.path.join(d, "index.html"), encoding="utf-8").read()
links = re.findall(r'href="(https?://[^"]*(?:pay\.hotmart|checkout|pay\.kiwify)[^"]*)"', html, re.I)
if not links:
    print("ABORTADO. Nenhum link de checkout no HTML."); sys.exit(1)
c = Counter(links)
total, distintos = len(links), len(c)
if total not in (2, 4):
    print("ABORTADO. %d links de checkout. Esperado 2 (plano unico) ou 4 (escada)." % total)
    for u, n in c.items(): print("  %dx %s" % (n, u))
    sys.exit(1)
if total == 4 and distintos == 1:
    print("ABORTADO. Escada de dois planos com o MESMO checkout nos dois cards.")
    print("  4x %s" % links[0])
    print("  O essencial e o premium precisam de links diferentes.")
    sys.exit(1)
impares = [u for u, n in c.items() if n % 2]
if impares:
    print("ABORTADO. Checkout que nao aparece em par nos blocos 9 e 12:")
    for u in impares: print("  %dx %s" % (c[u], u))
    sys.exit(1)
modelo = "plano unico" if total == 2 else "escada de dois planos"
print("ok: %s, %d checkout(s), cada um 2x" % (modelo, distintos))
PYCHK

rm -f "$SAIDA"
( cd "$TMP" && zip -r -q -X "$OLDPWD/$SAIDA" "$SLUG" -x "*.DS_Store" )
rm -rf "$TMP"
echo "pacote pronto: $SAIDA  ($(du -h "$SAIDA" | cut -f1))"
echo "suba na raiz do subdomínio e extraia: cria a pasta $SLUG/ sozinho"
