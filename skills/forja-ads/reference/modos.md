# Fase 1: Roteamento (os 16 modos)

Detecte o modo pelo pedido. Com os inputs na mensagem, produza direto. Faltando algo: UMA pergunta compacta (interativo) ou suposição declarada (lote). Sem brief nenhum e com o usuário presente: modo 0.

## Tabela de modos

| # | Modo | Inputs obrigatórios | Motor | Entregável |
|---|---|---|---|---|
| 0 | Entrevista guiada | nenhum (só interativo) | [entrevista.md](entrevista.md) | Brief confirmado, depois segue para o modo 2 |
| 1 | Bater o controle | anúncio original | [engine-modelagem-legado.md](engine-modelagem-legado.md) | Hook original intacto + 4 hooks novos + body batido |
| 2 | Anúncio do zero (7/8 dígitos) | MUS, MUP, público, nicho, destino, formato (expert opcional) | [engine-verbatim.md](engine-verbatim.md) (por estrutura: doador + cadeia verbatim); [engine-criacao.md](engine-criacao.md) só sem doador | Corpo modelado do doador + ganchos de doadores |
| 3 | Ganchos | MUS, MUP, nicho (ângulo opcional) | [hooks.md](hooks.md) (um doador real por gancho) | 10 hooks: 5 puxando MUP + 5 puxando MUS, cada um com o doador ao lado |
| 4 | Estrutura invisível | anúncio | [engine-verbatim.md](engine-verbatim.md) (prompts 1 a 3) | Esqueleto psicológico bloco a bloco (trecho + rótulo) |
| 5 | Reescrever com outro ângulo | anúncio + ângulo alvo | [engine-verbatim.md](engine-verbatim.md) (prompts 05 e 06 do autor do método) | Anúncio reescrito inteiro sob a nova lente |
| 6 | Bullets | anúncio (ou promessa + mecanismo) | [componentes.md](componentes.md) | CTA com valor + transição + 5-9 bullets |
| 7 | Melhorar CTA | anúncio ou CTA atual | [componentes.md](componentes.md) | CTA com valor completo |
| 8 | Adicionar depoimento | anúncio | [componentes.md](componentes.md) | Transição + depoimento + retorno à argumentação |
| 9 | Transformar em UGC | anúncio (persona UGC opcional) | [variantes.md](variantes.md) | Versão UGC falada |
| 10 | Variações para teste | anúncio ou brief (n e eixos opcionais) | por eixo: [variantes.md](variantes.md); por estrutura: [engine-verbatim.md](engine-verbatim.md) | por eixo (5 versões) ou por estrutura (3 versões de doadores diferentes) |
| 11 | Adaptar para outro nicho | anúncio + nicho destino (+ MUP/MUS novos se houver) | [engine-verbatim.md](engine-verbatim.md) (prompt 4 com a ficha do nicho destino) | Anúncio adaptado, estrutura preservada |
| 12 | Ajustar tom | anúncio + dial (agressivo/emocional/científico/conspiracional) | [engine-modelagem-legado.md](engine-modelagem-legado.md) | Anúncio no novo tom |
| 13 | Análise | anúncio | [analise.md](analise.md) | Diagnóstico: forte/fraco/onde perde/o que falta/como bater |
| 14 | Mais promessas e provas | anúncio | [componentes.md](componentes.md) | Versão expandida (promessas dimensionais + provas fortes) |
| 15 | Hooks visuais | anúncio ou hook textual + nicho | [hooks.md](hooks.md) (um doador real por conceito) | Hook textual + hook visual + cenas 1-4, com o doador |
| 16 | Hook → anúncio completo | hook pronto (+ nicho; MUP/MUS se houver) | [engine-verbatim.md](engine-verbatim.md) (doador da mesma abertura + cadeia verbatim); [engine-criacao.md](engine-criacao.md) só sem doador | Anúncio completo construído a partir do hook, com estrutura do swipe |

## Regras de roteamento

- Pedidos compostos ("bate o controle e me dá 5 variações") rodam os modos em sequência, um preflight só.
- Anúncio colado sem pedido explícito: pergunte qual modo em 1 linha, oferecendo os 3 mais prováveis pelo contexto.
- Modos 4 e 13 são diagnósticos: não passam por critique/audit de copy (não há peça nova), só pela DNA nas próprias mensagens.
- Modos verbatim (5, 11, e 2, 10 por estrutura e 16 quando rodam pela cadeia do autor do método): terminam nos portões do script e num scan final. Sem critique e sem polish, que reescreviam o texto vencedor; achado que sobrar se conserta só na frase acusada ([engine-verbatim.md](engine-verbatim.md)).
- Ganchos dos modos 3 e 15: scan e os 3 testes de [hooks.md](hooks.md); sem polish, para não apagar a forma do doador.
- Os demais modos (1, 6, 7, 8, 9, 10 por eixo, 12, 14, e 2 ou 16 sem doador) terminam em scan → critique → polish → scan antes da entrega.
- Inputs opcionais nunca viram pergunta. Assuma o default declarado na tabela e siga.

## Menu (invocação sem argumento)

```
forja-ads: o que você quer forjar?

Diagnóstico: 4. estrutura invisível | 13. análise
Cirurgia: 6. bullets | 7. CTA | 8. depoimento | 12. tom | 14. mais promessas/provas
Reescrita: 1. bater controle | 5. outro ângulo | 9. UGC | 10. variações | 11. outro nicho
Criação: 0. entrevista | 2. do zero | 3. ganchos | 15. hooks visuais | 16. do hook ao anúncio

Cola o anúncio (ou o hook) junto com o número e eu já produzo.
```
