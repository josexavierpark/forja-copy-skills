# Base do subdomínio

Estes três arquivos formam a raiz do subdomínio de páginas de vendas. Sobem **uma vez só**, e valem para todas as páginas que entrarem depois.

| Arquivo | No servidor vira | Papel |
|---|---|---|
| `htaccess-raiz` | `.htaccess` | HTTPS, cabeçalhos, cache, compressão, noindex |
| `robots.txt` | `robots.txt` | bloqueia a busca |
| `index-neutro.html` | `index.html` | evita 403 e evita listagem na raiz |

## Antes de empacotar, troque

| Marcador | Vira |
|---|---|
| `{{SUBDOMINIO}}` | `lp.exemplo.com.br` |
| `{{DOMINIO}}` | `exemplo.com.br` |
| `{{DOMINIO_RASTREIO}}` | domínio próprio do rastreamento server-side, se houver |
| `{{MARCA}}` | nome da marca na aba do navegador |

```bash
cd <pasta-de-trabalho> && mkdir -p raiz
sed -e 's/{{SUBDOMINIO}}/lp.exemplo.com.br/g' \
    -e 's/{{DOMINIO}}/exemplo.com.br/g' \
    -e 's/{{DOMINIO_RASTREIO}}/gtm.exemplo.com.br/g' \
    ~/.claude/skills/forja-pagina-maxima/templates/htaccess-raiz > raiz/.htaccess
sed 's/{{DOMINIO}}/exemplo.com.br/g' ~/.claude/skills/forja-pagina-maxima/templates/robots.txt > raiz/robots.txt
sed 's/{{MARCA}}/Exemplo/g' ~/.claude/skills/forja-pagina-maxima/templates/index-neutro.html > raiz/index.html
( cd raiz && zip -r -q -X ../base-subdominio.zip . -x ".DS_Store" )
```

Sem `{{DOMINIO_RASTREIO}}`, apague a linha da CSP comentada em vez de deixar o marcador. Marcador esquecido em arquivo de configuração é bomba-relógio silenciosa.
