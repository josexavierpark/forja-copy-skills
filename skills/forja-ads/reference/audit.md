# Audit

## 1. Scan por script

```
python3 ~/.claude/skills/forja-ads/core/scan_forma.py <arquivo.md> [mais arquivos] [--lote] [--nomes "nomes próprios do dossiê, separados por vírgula"]
```

O script verifica os padrões de [../core/forma.json](../core/forma.json): travessão, oposição binária, negação em série, palavras-vício, conectores acadêmicos, CTA nua, aberturas-cacoete, fórmulas, dinheiro, escassez, emoji e negrito, rótulo vazado, destino chamado de produto. Com `--lote`, aponta também abertura, comando de CTA e sequências de 4 palavras repetidas acima do teto.

Conserte cada linha marcada e rode de novo até sair OK. Não declare PASSA sem rodar.

Exceções legítimas (anote na pendência): "saiba mais" dentro de "toca no botão de saiba mais"; quantia em dinheiro com `Dinheiro: âncora autorizada` no brief.

## 2. Três juízos que o script não faz

1. **Fatos:** todo número, nome, prazo e urgência saiu do dossiê ou é marcador? O nome do mecanismo é o do dossiê, igual em todas as peças?
2. **Destino e dinheiro:** o destino é chamado como o dossiê chama? Nenhum preço do que se vende?
3. **Sagrados** (modos de reescrita): mecanismo, números de prova, nomes e destino do original intactos?

Veredito numa linha: `Scan: OK · Fatos: OK · Destino: OK`. Falhou, reescreva a seção e rode o scan de novo.
