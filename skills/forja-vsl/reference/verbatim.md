# Modo verbatim (padrão desde 11/11/2026)

A VSL da doadora é reescrita trecho a trecho pelos três escritores da forja tripla (Sonnet 5.5, DeepSeek V4.1 Flash, GPT-5.6 Sol low), com a sequência de prompts do autor do método que venceu nos anúncios. A substância vem de uma ficha de VSL em tópicos secos. O Claude dirige: monta a ficha, escolhe a doadora, roda o script, lê o relatório e conserta só a frase acusada.

## Quando usar

- Há uma doadora no swipe-vsl com roteiro completo (seção "Script completo" ou "Tradução PT-BR") que casa com a oferta em tipo de porta-voz, tipo de mecanismo, arquitetura de oferta e duração.
- Sem doadora compatível, use o modo clássico (as 9 fases do SKILL.md).

## Passo a passo

1. **Intake.** Como no modo clássico; a saída é a ficha de VSL (modelo em [../verbatim/fichas/MODELO-ficha-vsl.md](../verbatim/fichas/MODELO-ficha-vsl.md)). Se a forja-oferta já gerou o DOSSIE-seco, a ficha sai dele.
2. **Retrieval.** Pela `_selecao.md` do swipe-vsl, com quatro critérios a mais: roteiro completo, tipo de porta-voz (o expert viveu o problema ou fala de clientes?), tipo de mecanismo (comercial, comportamental, biológico) e arquitetura de oferta (quantos preços, bônus, garantias). O usuário confirma.
3. **Mapa de equivalências.** O trabalho novo do diretor: cada elemento da doadora com o equivalente da oferta, ou "sem equivalente: cortar". Vai dentro da ficha. Ao montar, liste em "Não usar" também as imagens e cenas típicas do nicho da doadora, além das palavras: no teste de 11/11 os portões barraram "dieta" e "quilo", mas deixaram passar "se olhar no espelho e gostar do que vê" e "na volta das férias, as suas colegas" de uma doadora de emagrecimento. Defina "Máximo de casos" (casos de cliente com [NOME]): sem limite, o Sol pôs 46 marcadores.
4. **Plano de trechos.** `modelar_vsl.py --plano` mostra os cortes (nas posições dos blocos da tabela do diagnóstico), o trecho da revelação e o da oferta. Dê folga de teto nos trechos de mecanismo quando a tese da oferta for mais longa que a da doadora (`--folga 2=0.6`).
5. **Rodar** os três modelos em paralelo (um processo por `--motor`).
6. **Relatório** `MODELAGEM-VSL.md`: desvio por trecho, proporção contra a doadora, pendências dos portões, Slop do corpo, valores fora da lista, primeira menção do produto, números e nomes fora da ficha, itens da conferência.
7. **Diretor.** Conserta à mão só o que o relatório acusou, frase a frase. Prova dos 9 como leitura, sem reescrever. Pendências em lista para o usuário.

## O script

`~/.claude/skills/forja-vsl/verbatim/bin/modelar_vsl.py`. Importa as chamadas aos modelos do `forja-ads/modelagem/bin/modelar.py` sem alterá-lo; os prompts 01 a 04 do autor do método são lidos de `forja-ads/modelagem/prompts/` e nunca mudam uma palavra.

```
python3 ~/.claude/skills/forja-vsl/verbatim/bin/modelar_vsl.py --doadora VSL-SAU-017 \
  --ficha ficha.md --pasta saida/claude --motor claude|deepseek|codex [--folga 2=0.6] [--plano]
```

Opções: `--copy arquivo` (doadora fora do swipe), `--cortes 02:36,05:03`, `--revelacao mm:ss`, `--oferta mm:ss` (padrão: início do bloco 8), `--revelacao-trecho N` e `--oferta-trecho N` (doadora sem marcação de tempo), `--alvo N=palavras`, `--uma-vez` (controle: a VSL inteira numa mensagem), `--so-estrutura`, `--refazer`.

## A cadeia (uma conversa por modelo)

| Passo | Mensagem | Origem |
|---|---|---|
| 1 | 01-papel, 02-exemplo | do usuário, intactos; resposta em cache, a mesma da forja-ads |
| 2 | 03-extrair + doadora limpa (sem `[mm:ss]`, em PT) | do usuário, intacto; acima de 4.500 palavras, o 03 vai por parte |
| 3 | 04-modelar com `{DADOS}` = ficha + [10-vsl-entrega](../verbatim/prompts/10-vsl-entrega.md) | texto do autor do método intacto; o parágrafo de entrega (aprovado em 11/11) pede só o trecho 1 |
| 4 | [11-vsl-proximo](../verbatim/prompts/11-vsl-proximo.md), um por trecho | novo, duas linhas mais o trecho da doadora |
| 5 | portões, num pedido só por trecho, até 2 passadas | código |
| 6 | [12-vsl-conferir](../verbatim/prompts/12-vsl-conferir.md) | lista o que não está na ficha; o código insere `[CONFIRMAR: ...]` |

## Os portões (por trecho, devolvendo só o trecho)

1. **Tamanho:** piso de -15% e teto de +20% sobre o trecho da doadora, contados sem marcação de tempo. Abaixo do piso, o pedido é seguir movimento por movimento.
2. **Posição:** o que a ficha lista em "Só a partir da revelação" não aparece antes do trecho em que a doadora nomeia o produto; o que está em "Fora do trecho 1" não aparece na abertura.
3. **Dinheiro:** nenhum valor antes da oferta; na oferta, só o que está em "Valores permitidos".
4. **Vocabulário e imagens da doadora:** a lista "Não usar".
4b. **Casos de cliente:** acima de "Máximo de casos" na VSL inteira, o trecho junta ou corta casos.
5. **Forma:** o scan da forja-ads; nos trechos de oferta e fechamento, dinheiro, CTA, escassez e "o programa" ficam liberados.
6. **Limpeza em código:** travessão, negrito, marcador, rótulo de bloco, marcação de tempo.

Não há critique, fluidez nem polish: a revisão por reescrita foi onde as VSLs de setembro ganharam números inventados.

## Resultado do teste (11/11/2026)

Doadora VSL-SAU-017 contra três VSLs da mesma oferta escritas no modo clássico. Leitura cega do usuário: verbatim 6 x 0 (4 pares do Sonnet, 2 do Flash, incluindo as duas ofertas). Oferta e fechamento voltaram a 35 a 40% do texto (doadora 41%, clássico 24%); nenhum trecho encolheu abaixo do piso; a VSL inteira de uma vez encolheu 6%.

## Decisões do usuário (11/11/2026)

- O parágrafo de entrega entra no espaço de dados do prompt 04.
- A ordem da oferta segue a doadora, mesmo quando contraria a referência do bloco 8 (ex.: preço antes dos bônus).
- Escrita por trechos; a conferência final só lista, sem reescrever.
- Depois da leitura cega: o verbatim vira o modo padrão quando há doadora compatível.
