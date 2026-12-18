# Fase 2: Retrieval (seleção da VSL doadora)

> Roda DEPOIS do One Pager. Entrada: nicho, subnicho, formato, ângulo do briefing. Saída: uma doadora confirmada e o blueprint adaptado declarado. Banco bundlado: `~/.claude/skills/forja-vsl/swipe/_index.md` (e `_selecao.md`), `~/.claude/skills/forja-vsl/swipe/saude/`, `~/.claude/skills/forja-vsl/swipe/diversos/`.

## Princípio

O banco de VSLs é a DOADORA de FORMA, não de conteúdo. Você empresta a estrutura (a sequência de blocos), o ritmo (como a doadora acelera e segura a atenção) e o tom (o registro de voz do porta-voz). A substância, ou seja, o avatar, a promessa, o mecanismo, o produto, o vocabulário, vem inteira do briefing.

Estrutura migra entre nichos. Vocabulário não. Uma VSL de reconquista pode doar o arco perfeito para uma VSL de emagrecimento, porque o esqueleto persuasivo é agnóstico ao tema. O que você nunca importa é a linguagem da doadora: os termos do nicho dela, os nomes de produto, as gírias do avatar dela. Esses vêm do One Pager.

Quando esse princípio entra em conflito com o "match de nicho", a forma vence. A melhor doadora é a que tem o arco mais limpo e mais próximo do que o briefing precisa, mesmo que o tema seja outro.

## Sequência obrigatória

### Passo 1: Leia o One Pager

Confirme em uma frase o que você está buscando. Modelo:

> Buscando doadora: nicho saúde, subnicho pele-rugas, formato vsl-falada rotulada, ângulo de mecanismo único com porta-voz especialista feminina.

Você precisa de três coordenadas antes de abrir o banco: nicho, subnicho e formato. Se o One Pager não deixou claro o formato pretendido (vsl-falada, advertorial, webinar, funil sem preço), pergunte antes de seguir.

### Passo 2: Abra `~/.claude/skills/forja-vsl/swipe/_selecao.md` (formato, duração, pós-quiz, preço, performance) e o `_index.md` ao lado, e filtre por prioridade

O índice lista todas as VSLs catalogadas, cada uma com nicho, subnicho, formato, porta-voz, produto, one belief e aderência à estrutura. Filtre nesta ordem, do mais forte ao mais fraco:

1. **Nicho** (exato): saúde aponta para `~/.claude/skills/forja-vsl/swipe/saude/`, qualquer outro para `~/.claude/skills/forja-vsl/swipe/diversos/`.
2. **Subnicho** (exato se existir): emagrecimento, pele-rugas, reconquista, renda-extra-ia, e assim por diante. O índice já agrupa por subnicho na "Navegação rápida" do topo.
3. **Formato**: vsl-falada, advertorial-vsl, webinar, funil de qualificação sem preço. Combine com o formato que o One Pager pediu.
4. **Aderência à estrutura**: prefira "Total" sobre "Parcial" e "Híbrida". "Total" significa arco limpo, com os blocos todos presentes e na ordem, o que dá uma doadora mais segura de seguir. "Parcial" e "Híbrida" servem quando o briefing pede um corte específico (funil sem preço, oferta direta curta, narrativa de pesadelo longa).

### Passo 3: Proponha de 1 a 3 doadoras

Selecione as candidatas mais próximas e declare por que cada uma entra. Critério:

- **Match cheio** (mesmo nicho, mesmo subnicho, aderência Total): a candidata mais forte. Pegue 1 ou 2.
- **Match parcial** (mesmo nicho, subnicho vizinho, arco compatível): pegue 1.
- **Match de forma** (nicho diferente, arco aplicável): pegue 1 quando o subnicho do briefing tem pouca ou nenhuma cobertura no banco, ou quando a melhor forma disponível vive em outro nicho.

Apresente assim, curto e justificado:

> Candidatas:
> 1. VSL-SAU-028 (pele-rugas, vsl-falada rotulada, Total): match cheio, mesmo subnicho e formato, arco limpo de mecanismo único.
> 2. VSL-SAU-029 (pele-rugas, mesmo template de oferta do 028, Total): alternativa direta, mesma família estrutural.
> 3. VSL-DIV-009 (reconquista, narrativa advertorial longa, Total): match de forma, entra só se o briefing pedir lead de pesadelo longo em vez de mecanismo.

### Passo 4: O usuário confirma ou troca

A proposta é sua. A palavra final é do especialista. O usuário pode confirmar uma das candidatas ou trocar por qualquer outra do banco, inclusive de outro nicho. Esse override é esperado e legítimo: como estrutura migra, a melhor doadora pode estar fora do nicho do briefing, e quem conhece o projeto enxerga isso melhor do que o filtro. Não discuta a troca, registre-a e siga.

### Passo 5: Abra o arquivo da doadora escolhida

Vá até a pasta do nicho e abra só o arquivo da doadora confirmada:

- Códigos VSL-SAU-* ficam em `~/.claude/skills/forja-vsl/swipe/saude/`.
- Códigos VSL-DIV-* ficam em `~/.claude/skills/forja-vsl/swipe/diversos/`.

O caminho exato está no campo "Arquivo" da entrada no índice. Leia o **resumo estratégico** (one belief, big idea, mecanismo do problema, mecanismo da solução, porta-voz, produto) e a **segmentação dos 9 blocos** (a sequência verbatim dissecada). Ignore o script literal palavra a palavra: você quer o arco e o ritmo, não as frases.

### Passo 6: Declare o blueprint adaptado

Antes de escrever a primeira linha de copy, declare o arco da doadora já traduzido para o briefing. É aqui que a forma da doadora encontra a substância do One Pager.

## Regra: uma doadora serve forma inteira

Uma única doadora entrega estrutura, ritmo e tom juntos. Isso mantém a VSL coerente, porque o arco e a voz nasceram da mesma peça e conversam entre si. É o padrão.

Separar é opcional e só sob pedido do usuário: puxar o arco de uma doadora e o tom de outra. Faça apenas quando o especialista pedir de forma explícita, e registre quais blocos vêm de onde no blueprint adaptado. Por padrão, não misture.

## Formato do blueprint adaptado

```
BLUEPRINT ADAPTADO (doadora: [CÓDIGO]: [produto/subnicho da doadora])

Briefing: [nicho/subnicho/produto do One Pager]
Aderência da doadora: [Total / Parcial / Híbrida]

Arco (9 blocos da doadora aplicados ao briefing):
1. Lead / Hook: [como abrir com o avatar e a promessa do briefing]
2. Background Story: [contexto e porta-voz do briefing]
3. Emotional / problema: [a dor do avatar do briefing]
4. Mecanismo do Problema: [a causa-raiz nomeada do briefing]
5. Discovery: [a virada de descoberta no contexto do briefing]
6. Mecanismo da Solução: [como o produto do briefing resolve]
7. Project Buildup / produto: [apresentação do produto do briefing]
8. Prova: [provas e depoimentos disponíveis no briefing]
9. Oferta / CTA: [oferta, preço, garantia e ação do briefing]

Ritmo herdado: [como a doadora controla o pace, em uma frase]
Tom herdado: [registro da voz da doadora, em uma frase]
Tom/arco de doadora secundária: [só se o usuário pediu separação; senão, "n/a"]
```

Espere a confirmação do usuário sobre o blueprint adaptado antes de passar para o craft.

## Quando o subnicho não tem cobertura

Se o subnicho do briefing não existe no banco, suba um nível: pegue a doadora de nicho mais próximo com o arco compatível e declare que entra por forma, não por tema. Exemplos do banco atual:

- Briefing de saúde sem subnicho exato em `~/.claude/skills/forja-vsl/swipe/saude/`: use a VSL de saúde com aderência Total e arco mais próximo do ângulo pedido.
- Briefing de renda extra com ângulo de demonstração ao vivo: VSL-DIV-002 e VSL-DIV-005 doam o arco de prova demonstrativa, mesmo que o subnicho difira.
- Briefing de oferta com mecanismo educacional (erros + segredos, framework nomeado): VSL-DIV-008 e VSL-DIV-010 doam o arco de "lead com ensino".

Em todos os casos, a regra é a mesma: a forma migra, o vocabulário fica no briefing.
