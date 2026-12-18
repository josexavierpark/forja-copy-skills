# Modelos para a pasta do lote

Copie estes dois scripts para a pasta do lote (eles leem o `specs.json` e as pastas `sonnet/`, `deepseek/` e `sol/` que ficam ao lado deles).

- `revisar_mao.py correcoes.json`: aplica pares exatos `[antigo, novo]` por peça, no formato `{"7": [["frase velha", "frase nova"]]}`.
- `montar.py saida.md`: monta o entregável agrupado por mecânica; precisa de um `intro.md` na pasta.

O `gerar_briefs.py` muda a cada lote (os eixos são da oferta): peça ao Claude para escrever um a partir do dossiê.
