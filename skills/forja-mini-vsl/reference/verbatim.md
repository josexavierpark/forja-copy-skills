# Modo verbatim (em teste desde 12/11/2026)

A mini-VSL da doadora é reescrita pelos três escritores da forja tripla (Sonnet 5.5, DeepSeek V4.1 Flash, GPT-5.6 Sol low), com a sequência de prompts do autor do método que venceu nos anúncios (5 x 0) e na VSL longa (6 x 0). A substância vem de uma ficha mini em tópicos secos, que traz também o que o quiz já disse. O Claude dirige: monta a ficha, escolhe a doadora, confere os marcos, roda o script, lê o relatório e conserta só a frase acusada.

## Quando usar

- Padrão para **mini** (3 a 8 min) e **curta** (8 a 12 min), quando há doadora no banco do mesmo tipo e da mesma posição no funil (pós-quiz, VSL direta) e com tamanho de -25% a +20% do pedido.
- **Experimento** para micro, upsell, vídeo dentro do quiz e mini-dupla: o banco tem 1 ou 2 doadoras de cada.
- Sem doadora compatível, ou em parciais ("só a Lead", "só a oferta"), use o modo clássico (as 8 fases do SKILL.md).

## O banco

`swipe/` dentro da skill: 24 roteiros completos (`roteiros/MV-*.md`), `INDEX.md` e `marcos.json`. O `marcos.json` traz, por roteiro, a linha e a posição em que a doadora nomeia o mecanismo, nomeia o produto e começa a oferta, mais destino, pós-quiz e arquitetura de oferta. Os marcos com `conferido: false` foram propostos pelo DeepSeek: confira no `--plano` antes de usar.

## Passo a passo

1. **Intake.** Como no modo clássico; a saída é a ficha mini ([../verbatim/fichas/MODELO-ficha-mini.md](../verbatim/fichas/MODELO-ficha-mini.md)). O bloco "Vindo do quiz" sai do `HANDOFF_PARA_MINI_VSL`. A Única Crença fica com o diretor, decomposta em mecanismo e promessa: frase pronta na ficha vira frase copiada.
2. **Retrieval.** No `swipe/INDEX.md`: mesmo tipo, mesma posição no funil, mesmo destino, tamanho de -25% a +20%. O nicho pesa menos. O usuário confirma. MV-01, 02 e 03 são o mesmo molde: não use o mesmo molde para várias ofertas do mesmo cliente.
3. **Mapa de equivalências.** Cada movimento da doadora com o equivalente da oferta, ou "sem equivalente: cortar", inclusive os movimentos de quiz ("parabéns pelo teste", "pelo resultado do seu teste"). Liste em "Não usar" o vocabulário e as imagens do nicho da doadora e o vilão de marca dela.
4. **Doadora de outro tamanho.** Nunca peça ao modelo "reescreva e corte". Fora da faixa, o diretor tira movimentos inteiros da doadora, sem reescrever palavra, o usuário aprova, e o script roda com `--copy` e `--marcos`.
5. **Plano.** `modelar_mini.py --plano` mostra os trechos e os marcos.
6. **Rodar** os três modelos em paralelo (um processo por `--motor`).
7. **Relatório** `MODELAGEM-MINI.md`: desvio por trecho, peso da oferta contra a doadora, primeira menção do produto, ecos do quiz, pedaços iguais à doadora, perfil de frase, Slop, valores fora, conferência.
8. **Diretor.** Conserta à mão só o que o relatório acusou. Prova real como leitura, com a doadora inteira ao lado. Confere a congruência contra o quiz publicado, não só contra o handoff. Pendências em lista para o usuário.

## O script

`~/.claude/skills/forja-mini-vsl/verbatim/bin/modelar_mini.py`. Importa as funções do `forja-vsl/verbatim/bin/modelar_vsl.py` e as chamadas do `forja-ads/modelagem/bin/modelar.py`, sem alterar nenhum dos dois; os prompts 01 a 04 do autor do método são lidos da forja-ads e nunca mudam uma palavra.

```
python3 ~/.claude/skills/forja-mini-vsl/verbatim/bin/modelar_mini.py --doadora MV-01 \
  --ficha ficha.md --pasta saida/claude --motor claude|deepseek|codex [--alvo-total 1050] [--plano]
```

Opções: `--trechos N` (padrão: até 500 palavras 1, até 1.500 2, acima 3), `--cortes 6,11` (linhas da doadora), `--uma-vez` (controle: o vídeo inteiro numa mensagem), `--copy` + `--marcos "mecanismo=L,produto=L,oferta=L"` (doadora editada pelo diretor), `--refazer`.

## A cadeia (uma conversa por modelo)

| Passo | Mensagem | Origem |
|---|---|---|
| 1 | 01-papel, 02-exemplo | do usuário, intactos; resposta em cache, a mesma da forja-ads |
| 2 | 03-extrair + doadora inteira e limpa | do usuário, intacto |
| 3 | 04-modelar com `{DADOS}` = ficha + [20-mini-entrega](../verbatim/prompts/20-mini-entrega.md) | texto do autor do método intacto; o parágrafo de entrega (aprovado em 12/11) pede só o trecho 1 |
| 4 | [21-mini-proximo](../verbatim/prompts/21-mini-proximo.md) | o mesmo texto do 11 da forja-vsl |
| 5 | portões, num pedido só por trecho, até 2 passadas | código |
| 6 | [22-mini-conferir](../verbatim/prompts/22-mini-conferir.md) | lista o que não está na ficha, inclusive afirmação sobre o resultado do teste; o código insere `[CONFIRMAR: ...]` |

Na mini são 2 trechos, cortados no começo da oferta da doadora: o corte protege o peso da oferta (53% na MV-01; 29 a 30% nas mini-VSLs escritas pelo modo clássico) e dá a fronteira aos portões de posição e de dinheiro.

## Os portões (por trecho, devolvendo só o trecho)

1. **Tamanho:** piso de -15% e teto de +20% sobre o alvo do trecho.
2. **Posição, em palavras do texto:** "Só a partir da revelação" não antes da posição em que a doadora nomeia o produto menos 10 pontos; "Fora da abertura" não antes da posição em que ela nomeia o mecanismo; "Só na oferta" só no trecho da oferta. O que está em "Já revelado no quiz" fica livre desde a primeira frase. Nome próprio só casa com maiúscula.
3. **Dinheiro:** nenhum valor antes da oferta (salvo "Valores de contexto"); na oferta, só "Valores permitidos". Destino página de vendas: nenhum valor.
4. **Eco do quiz:** "Reaparece na abertura" nas primeiras 120 palavras; "Reaparece na oferta" no trecho da oferta.
5. **Eco da doadora:** nenhuma sequência de 7 palavras igual à doadora.
6. **CTA no fim:** comando de clique nas últimas 60 palavras.
7. **"Não usar"** e **máximo de casos** com [NOME].
8. **Forma:** o scan da forja-ads; no trecho da oferta, dinheiro, CTA, escassez e "o programa" ficam liberados.
9. **Limpeza em código:** travessão, negrito, marcador, rótulo, marcação de tempo.

Não há critique, polish nem reprovação pelo Slop (vira medida): a revisão por reescrita foi onde se perderam a proporção da doadora e a frase longa de fala.

## Decisões do usuário (12/11/2026)

- O parágrafo de entrega entra no espaço de dados do prompt 04. O momento ("logo depois de responder o quiz") é campo da ficha, para servir também ao tráfego frio.
- Padrão para mini e curta; micro, upsell, intra-quiz e mini-dupla só como experimento.
- Doadora de outro tamanho: nunca "reescreva e corte"; o diretor corta movimentos inteiros e o usuário aprova.
- Teste: duas ofertas reais (uma pós-quiz, uma de tráfego frio), as duas com a MV-01; MV-03 como braço extra, fora da leitura cega.
