# Coleta

Segunda etapa do modo forjar. Junta, em paralelo e só lendo arquivos, o que a rota pede. Nada aqui ainda decide a espinha: a coleta produz matéria-prima com origem marcada.

Subagentes sem navegador podem rodar em paralelo (cabe nos 8 GB). Com navegador, um por vez.

## 1. Material do expert (rotas A e C)

Leia o material inteiro e extraia para os campos, com [MATERIAL]. Separe o que é do expert do que é sugestão de quem analisou o material (casos com nome e cidade, estudos citados numa análise, nomes de uma rodada anterior): isso entra como [PROPOSTA ANTERIOR], vale como hipótese e nunca como fato. Campos: mecanismo natural (o que o método faz de diferente), provas que existem, história do expert, entregáveis, oferta atual, vocabulário do público nas perguntas e depoimentos. O que não aparece fica vazio.

## 2. Entrevista curta (rota B, e o que faltar nas outras)

Sete perguntas, uma mensagem só, ao usuário ou ao produtor:
1. O que é o produto e o que a pessoa recebe?
2. Quem assina embaixo, e por que essa pessoa?
3. O que o método faz de diferente do que o público já tentou?
4. Que provas existem hoje (casos, números, prints, depoimentos)?
5. Que preço e garantia são possíveis?
6. O que não pode ser prometido ou dito?
7. Qual promessa o expert aceita assinar?

Respostas entram como [EXPERT]. Sem resposta, o campo fica [PENDENTE].

## 3. Swipe de VSLs

Fonte: `~/.claude/skills/swipe-vsl/swipe/`. Escolha pela tabela `_selecao.md` (subnicho, formato, duração, pós-quiz, preço, performance) e abra as fichas pelo título das seções (a numeração varia entre fichas).

Três papéis:
- **Mapa de mercado**: 5 a 8 VSLs do mesmo subnicho ou do mesmo desejo, preferindo mais dias no ar e mais anúncios. Dizem o que o mercado já promete e já nomeou.
- **Molde de arquitetura**: 1 ou 2 VSLs com o mesmo formato de funil e tipo de produto, de preferência de outro nicho. Dizem quais blocos, em que ordem, com que duração.
- **Transplante**: 1 VSL de outro nicho com o mesmo tipo de Ação Acreditável. Diz como esse tipo de argumento já foi feito.

O que cada parte da ficha alimenta (sempre com origem [SWIPE código]):

| Parte da ficha | Alimenta | Como entra |
|---|---|---|
| Metadados (formato, duração, porta-voz, performance) | consciência e concorrência (01); escolha da peça | fato de mercado |
| One Belief, Big Idea, tese | mapa de concorrência; tipo de tese (03) | lista de ocupados |
| Ação e Solução Acreditáveis | o teste 1 (o que já mora na cabeça do público) | evidência; a nossa precisa de ângulo novo |
| Mecanismo do problema, sexy cause, inimigo | régua de nível; intensidade de inimigo usual | tipo; nomes vão para os ocupados |
| Mecanismo da solução, autoridade, origem | molde do 07 no nicho; padrões de nome | tipo; nomes vão para os ocupados |
| Prova dominante | que prova o nicho exige; PENDÊNCIAS | tipo |
| As 7 perguntas da oferta | faixa de preço, tipo de garantia, tipo de urgência | anatomia; nunca os bônus nem os números |
| Estrutura e 9 blocos | ONE-PAGER e doadora para a forja-vsl | molde |
| Script | vocabulário do público e cenas da dor (01, 02) | só falas do público; frases do vendedor vão para os ocupados |

Escreva cada padrão sem nenhum substantivo do nicho da doadora (ex.: "uma causa que une dois sintomas que o público trata como separados"). Monte a lista de ocupados conforme [anti-clone.md](anti-clone.md).

## 4. Swipe de anúncios

`python3 ~/.claude/skills/swipe-builder/scripts/buscar_swipe.py buscar <palavras> --nicho saude|diversos --min-dias 10 [--sem-proprios]`. Use para medir sofisticação (quantos rodam a mesma promessa com mecanismo nomeado) e para levantar ganchos e nomes em circulação, que entram na lista de ocupados. Nunca abra os arquivos do swipe inteiros.

## 5. Pesquisa de público

Se existe pesquisa da forja-pesquisa para a oferta, ela alimenta o 01 e o 02 com origem [PESQUISA]: desejos, dores, objeções, medos, crenças, inimigos, vocabulário. Se não existe e a rota é B, rode a forja-pesquisa antes ou trate o 01 e o 02 como hipótese.

## 6. Concorrente âncora (rota C)

Se a âncora não está no swipe de VSLs e a VSL está acessível, catalogue com a swipe-vsl antes de seguir. Se não está acessível, use a dissecação que existir e registre a catalogação nas PENDÊNCIAS. Monte o paralelo camada por camada (núcleo, mecanismo, vilão, prova, oferta) e marque onde a nossa oferta é diferente. A âncora entra inteira na lista de ocupados.

## 7. Saída da coleta

`coleta.md` na pasta do briefing: o que veio de cada fonte, com origem, e a lista de VSLs usadas por papel. Ela alimenta o MAPA DE MERCADO das saídas.
