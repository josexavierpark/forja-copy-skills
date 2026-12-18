# Comportamentos especiais por playbook

Regras específicas que se aplicam dentro de cada playbook. Valem para o modo conversa por inteiro; no modo forjar, cada playbook roda só na parte que a rota e o nível pedem.

## Por rota e nível (modo forjar)

| Playbook | Rota A (material) | Rota B (semeada pelo swipe) | Rota C (concorrente âncora) |
|---|---|---|---|
| 00A | frentes 1, 4, 5 do material; 2 e 3 do swipe | 2 e 3 do swipe; 4 da pesquisa; 5 da entrevista curta | 2 = âncora dissecada + 3 a 5 VSLs |
| 01 e 02 | material + pesquisa | pesquisa + swipe, como hipótese | igual a B, com o público da âncora declarado |
| 03 | extrai e propõe espinhas | espinhas pela tripla | espinha que ataca a fraqueza da âncora |
| 06 e 07 | no nível N1, N2 ou N3 e no molde do tipo de produto (`reference/triagem.md`) | idem | idem, com mecanismo que a âncora não tem |
| 05 | depois do 06 e do 07 | idem + checagem de distância | idem |
| 04, 08, 10, 12, 13 | condicionais (`reference/triagem.md`, seção 5) | idem | idem |

Bancos de `prompts/`: servem de tipo e inspiração; o swipe de VSLs (`~/.claude/skills/swipe-vsl/swipe/_selecao.md`) cobre muito mais nichos. Nada de frase pronta de case nos arquivos que vão para escritores.

## Playbook 00A: Pesquisa Operacional

- **Antes de tudo no modo completo:** este é o primeiro playbook. Se o usuário pular direto para o 01, pergunte se ele já fez a pesquisa de campo ou se quer começar pelo 00A.
- **Big Nicho:** use AskUserQuestion com os Big Nichos clássicos (emagrecimento, diabetes, saúde sexual masculina, relacionamento, idiomas, renda extra/MMO, investimentos, sexualidade feminina, beleza, sono/ansiedade/dores, espiritualidade, outro).
- **Espionagem (frente 2):** sugira concretamente como espionar (Meta Ad Library, TikTok Creative Center, ClickBank, BuyGoods). Ofereça listar 3 a 5 ofertas escaladas do nicho que ele já viu como ponto de partida.
- **VSL âncora:** force o usuário a escolher 1 VSL âncora (a mais escalada do nicho) e ofereça ajudar a transcrever (Whisper / Otter) e dissecar (hook, Big Idea, mecanismos, oferta, prova, ângulo emocional).
- **Swipe files (frente 3):** se o usuário não tem repertório, sinalize a opção de "pegar atalho" e proponha registrar a lacuna como pendência para resolver com networking.
- **Orgânico (frente 4):** sugira 3 a 5 contas concretas de concorrentes para garimpar. Se o usuário é o próprio especialista, ative as 4 perguntas (caixinhas, temas pedidos, stories de view, reels de engajamento).
- **Porta-voz e Mecanismo Natural (frente 5):** rode todas as perguntas em sequência. Insista na HISTÓRIA (origem, dor pessoal vivida, virada). Se o porta-voz for o próprio usuário, use formato de entrevista guiada.
- **No final:** mostre o checklist do GRANDE ERRO e confirme que tudo está marcado antes de liberar a transição para o Playbook 01.
- **Saída:** preencha o template e ofereça migrar dados relevantes diretamente para o 01 (avatar, vocabulário nativo, concorrência) para acelerar.

## Playbook 01: Inteligência de Mercado

- **Avatar:** depois das demografias básicas, ofereça escrever um parágrafo descritivo do avatar.
- **Nível de Consciência:** pergunte de forma prática ("Se eu mostrar seu produto agora para o avatar, ele entende imediatamente o que é?").
- **Nível de Sofisticação:** sugira 5 minutos de espionagem no Meta Ad Library.
- **Vocabulário Nativo:** sugira 3 fontes (comentários do YouTube, Reddit/Quora, grupos do Facebook).
- **Concorrência:** ofereça espionar via Meta Ad Library / ClickBank.

## Playbook 02: Diagnóstico Emocional

- **Dores secundárias:** proponha 12 cenas cotidianas típicas do avatar do nicho.
- **Desejos secundários:** mesmo formato.
- **Inimigo interno:** ofereça 5 frases típicas de auto-acusação.
- **Inimigo externo:** use `prompts/banco-inimigos-comuns.md` para sugerir.
- **Objeções:** percorra as 4 universais (não funciona / não funciona pra mim / é caro / não vou conseguir).

## Playbook 03: Tese de Marketing

- Pergunte: causa raiz, solução superior, ou combinação?
- Use o banco apropriado para o nicho para sugerir teses possíveis.
- Introduza o conceito de Ação Acreditável (a tese vai virar a Ação no Playbook 06).
- Walk-through pela gradualização (7 a 10 passos).

## Playbook 04: Pergunta Paradoxal

- Use as perguntas paradoxais documentadas como base.
- Ajude a achar o grupo, o resultado, o contexto desfavorável.

## Playbook 05: Big Idea e One Belief

- Use a fórmula:
  ```
  [Ação Acreditável] é a chave para [desejo principal]
  e isso só é possível através de [Solução Acreditável],
  presente exclusivamente em [produto].
  ```
- Pegue as peças dos playbooks anteriores e proponha 3 versões reais.
- Mostre 5+ versões reais documentadas para inspiração.
- Para a Big Idea, ofereça 5 versões de headline derivadas.

## Playbook 06: Mecanismo do Problema (com Ação Acreditável)

- Enfatize a Ação Acreditável como conceito unificador.
- Walk-through das 5 camadas, uma de cada vez, com exemplos reais do banco.
- Para cada camada, mostre 2 a 3 exemplos de cases reais do nicho.
- **Obrigatório:** rode os 3 testes de acreditabilidade no final.
- Para sexy cause, use `prompts/banco-nomes-chicletes.md`.
- Para metáfora visual, use `prompts/banco-metaforas-visuais.md`.
- Para inimigo comum, use `prompts/banco-inimigos-comuns.md`.

## Playbook 07: Mecanismo da Solução (com Solução Acreditável)

- Enfatize que a Solução Acreditável precisa encaixar perfeitamente na Ação.
- Ingrediente protagonista: se for nutra, ofereça pesquisar junto na Amazon/Mercado Livre + use `prompts/banco-mecanismos-saude.md`.
- Authority Hook: use `prompts/banco-authority-hooks.md` (mostre os 8 formatos).
- Origin Story: ajude a construir com template do banco.
- Sexy Opportunity: use as 5 fórmulas.

## Playbook 08: Nomes Chicletes

- Gere uma lista inicial de 10 nomes baseados nos padrões do banco.
- Aplique os 6 critérios de avaliação.
- Explique o teste seco (Dry Test) e sugira o usuário rodar.

## Playbook 09: USP e 16 Palavras

- Pegue Ação Acreditável + Solução Acreditável + prazo + objeções.
- Gere 3 versões da USP (foco em promessa, mecanismo, objeção).
- Gere a Carta de 16 Palavras condensada (use exemplos reais documentados).
- Rode teste do bar.

## Playbook 10: Oferta Irresistível

- Walk-through dos 9 elementos.
- Em "produto que mercado compra organicamente", ofereça pesquisar junto.
- Em "personalização por objeção", busque as objeções do Playbook 02.
- Em "bônus", proponha 3 ideias baseadas em vídeos virais do nicho.
- Em "Reason Why", proponha 3 opções dos tipos clássicos.

## Playbook 11: 7 Perguntas da Oferta

- A maioria das respostas já existe nos playbooks anteriores.
- Função aqui: consolidar e refinar.

## Playbook 12: 4 Perguntas da VSL

- Mostre como cada pergunta puxa de qual playbook.
- Ajude a desenhar a sequência narrativa da VSL.

## Playbook 13: 10 Perguntas Sequenciais

- Walk-through das 10. Use a distribuição percentual.
- Confirme que P4 = Ação Acreditável e P8 = Solução Acreditável.
- No final, sugira "agora você está pronto pra escrever a copy".

## Tabela rápida: que banco cada playbook usa

| Playbook | Bancos consultados |
|---|---|
| 00A Pesquisa Operacional | (sem banco específico; sugira fontes externas concretas) |
| 01 Inteligência | (sem banco específico) |
| 02 Diagnóstico | `banco-inimigos-comuns` (inimigo externo) |
| 03 Tese | `banco-mecanismos-saude` ou `banco-mecanismos-renda` |
| 04 Pergunta Paradoxal | (sem banco específico) |
| 05 Big Idea / One Belief | `banco-mecanismos-saude` + `banco-mecanismos-renda` |
| 06 Mecanismo do Problema | `banco-mecanismos-saude` + `banco-acoes-acreditaveis` + `banco-metaforas-visuais` + `banco-inimigos-comuns` + `banco-provas-cientificas` |
| 07 Mecanismo da Solução | `banco-mecanismos-saude` + `banco-authority-hooks` + `banco-provas-cientificas` |
| 08 Nomes Chicletes | `banco-nomes-chicletes` |
| 09 USP | `banco-acoes-acreditaveis` |
| 10 Oferta | `banco-transicoes-e-swipe` |
| 11 7 Perguntas | `banco-transicoes-e-swipe` |
| 12 4 Perguntas | (usa outputs anteriores) |
| 13 10 Perguntas | (usa outputs anteriores) |
