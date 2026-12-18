# A forja-tripla dentro do briefing

Três escritores (Claude Sonnet 5.5, DeepSeek V4.1 Flash, GPT-5.6 Sol) servem onde o valor está em ter muitas opções curtas e diferentes para escolher. Não servem para fatos (avatar, diagnóstico, oferta em números) nem para julgamento (os 3 testes, o nível de mecanismo).

## Rodada 1: espinhas (etapa 3)

- Cada escritor propõe 1 ou 2 espinhas completas em 6 linhas: tese, Ação Acreditável, Solução Acreditável, por que o que o público tentou falhou, prova disponível, Big Idea provisória.
- Uma espinha é de um autor só: cadeia lógica não se mistura entre modelos.
- O diretor roda os 3 testes de acreditabilidade em cada uma, tira as que repetem uma VSL do mapa (anti-clone.md) e leva de 3 a 6 ao usuário.

## Rodada 2: embalagem (etapa 5, com a One Belief travada)

Campos: Big Idea e headlines derivadas (05), nome chiclete do mecanismo e da oportunidade (08, se a rota pede), metáfora visual (06), USP em 3 focos e carta de 16 palavras (09), 3 ângulos de lead, ideias de bônus e reason why (10). Pergunta paradoxal só se o condicional estiver ligado.

Briefs cruzam campo × estrutura × lente. Exemplo para a Big Idea: o que fica em foco (mecanismo, autoridade, contraste, resultado) × superestrutura × prazo. Cada estrutura vai para os três escritores.

## Como rodar

1. Dossiê seco (saidas.md) com a espinha travada, os fatos permitidos e a lista de ocupados como vocabulário reservado.
2. Pasta do lote com `config.sh` (cada brief com as linhas "- Tamanho: X a Y palavras", para a lista inteira, e "- Voz e formato: ..."): `SKILL=forja-oferta`, `DOSSIE=<dossiê seco>`, `FORMATO_BASE="candidatos de campo de briefing"`, `PREFIXO=cand` (o arquivo de cada peça sai como `cand-NNN.md`), `ANEXOS=()`.
3. Os escritores recebem o `ESCRITOR.md` da forja-oferta (lista de candidatos, uma por linha). O Sonnet roda em subagente.
4. O diretor roda o scan central com a lista de ocupados (`--local ocupados.json`), junta as listas, tira duplicatas, aplica os critérios do playbook do campo (os 6 do 08, os 4 do 05, o teste do bar) e leva de 3 a 5 finalistas por campo, com o modelo de cada um marcado.
5. Lote de até 40 peças por rodada, por causa do limite do plano do GPT.
