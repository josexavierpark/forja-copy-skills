# Hooks (modos 3 e 15; serve os modos 1, 2, 10 e 16)

Desde 11/11/2026, todo gancho é MODELADO de um gancho real que já funcionou (o doador): sintaxe, ritmo, tamanho e jeito de abrir copiados quase ao pé da letra, conteúdo trocado pelo assunto da peça. Um doador por gancho, nunca dois misturados. Foi o método que o usuário aprovou como o melhor até agora; gancho gerado por estrutura saiu reprovado.

## Os doadores de cada leva

Para cada corpo (ou cada ideia, no modo 3 sem corpo), três origens, nesta ordem de preferência:

1. Orgânico: um ORG do swipe de orgânicos (`swipe-org/` desta skill, 149 ganchos de vídeos não pagos do TikTok, de vários nichos). A busca é por forma, porque ele é de vários nichos:
   `python3 ~/.claude/skills/forja-ads/scripts/buscar_swipe.py buscar [tipo de hook ou formato] --dir ~/.claude/skills/forja-ads/swipe-org --limite 15`
   Sem palavras, a lista vem por recência. O gancho literal está na linha; o espelho tem só o índice (o `abrir` não serve para ORG).
2. Nicho: um anúncio do mesmo nicho da oferta, `buscar <dor/cena> --nicho saude|diversos --sem-proprios`.
3. Outro nicho: um anúncio de nicho diferente com abertura do tipo certo, também com `--sem-proprios`.

Regras de escolha:

- Nunca anúncio da própria empresa, nem para gancho (o `ganchos.py` recusa quem tem ROAS no índice).
- Prefira doador que abre em cena, diálogo ou pergunta concreta. Evite doador de apresentação pessoal ("oi, eu sou...") e qualquer gancho que precise de placeholder no primeiro segundo.
- Doador em inglês ou espanhol: modele a forma em português falado, natural.
- Não repita doador dentro da leva, e nenhum gancho repete as três primeiras palavras de outro.

## Com corpo pronto (modos 1, 2, 10, 16 e remessas do motor verbatim)

Use o script, que roda no Opus o `modelagem/prompts/09-ganchos-doadores.md` (texto de método do usuário e nosso, sem exemplo de frase):

```
python3 ~/.claude/skills/forja-ads/modelagem/bin/ganchos.py --pasta <pasta com ad-*.md> --mapa <mapa.json>
```

`mapa.json`, uma entrada por corpo:

```
{"ad-<CÓDIGO>-original": {"ficha": "<caminho absoluto da ficha de ideia única>",
  "doadores": [["orgânico","ORG-<n>"],["nicho","<código>"],["outro nicho","<código>"]]}}
```

Para cada corpo saem: G0 (a abertura atual, que já veio do doador do corpo), um gancho por doador do mapa e um "do zero" pelo método da hooks-nativos. Os ganchos de todos os corpos saem numa chamada só, para nenhum repetir outro. O script corta na mesma conversa o que a ficha manda deixar para o vídeo (regra do 1) e o que o scan de forma acusar. Resultado no fim de cada `ad-*.md` e em `GANCHOS.md`.

## Modo 3: leva de 10 ganchos sem corpo

Inputs: MUS, MUP, nicho (ângulo opcional). Não há corpo, então você escreve, seguindo as regras do `09-ganchos-doadores.md`:

1. Monte a tabela gancho → doador antes de escrever: 10 doadores diferentes, misturando as três origens (pelo menos 3 orgânicos).
2. Divisão fixa: 5 ganchos falam só do mecanismo do problema e 5 só do mecanismo da solução. Regra do 1: cada gancho carrega uma ideia.
3. Escreva cada um com a construção e o tamanho do gancho doador, trocando só o conteúdo.

Entrega, por gancho: o gancho novo, o texto de tela (3 a 7 palavras), a origem, o código e o gancho original do doador.

## Modo 15: hooks visuais

Input: anúncio ou hook textual + nicho. Gere 3 conceitos, cada um com um doador diferente; o primeiro plano copia o primeiro frame do doador (o campo Formato do índice e o vídeo do ORG ajudam), com o objeto e a cena do nicho da peça.

```
DOADOR: [código] "[gancho original]"
HOOK TEXTUAL: [1 a 2 frases, modeladas do doador]
HOOK VISUAL: [o primeiro plano que segura o dedo, na encenação do doador]
Cena 1: [anomalia: objeto estranho, receita, sintoma]
Cena 2: [reação emocional de pessoa real]
Cena 3: [promessa visual]
Cena 4: [CTA visual + verbal]
```

A cena 1 nunca mostra o produto nem o expert. O banco de cenas por nicho está no apêndice.

## Os 3 testes (todo gancho, de qualquer origem)

Blob (uma pessoa apática pararia?), Bar (contaria isso a um estranho sem soar vendedor?), Memória (fica na cabeça 3 horas depois?). Falhou um, troque de doador antes de mexer no texto. Proibido em qualquer gancho: travessão, oposição binária, as fórmulas batidas que o scan acusa (pergunta de curiosidade, convite a imaginar, promessa de segredo escondido), preço, cupom ou garantia.

---

## Apêndice: método por estrutura (legado)

Vale só como banco de cenas do modo 15 e como referência do gancho "do zero". O caminho principal acima substitui as fórmulas abaixo.

Fórmula base: **Ângulo + Benefício = Hook.** O hook se decide depois do corpo (exceto no modo 16, onde ele é o contrato). Todo hook é modelado de UM doador do swipe, ao pé da letra na sintaxe (ver [retrieval.md](retrieval.md), "Gancho modelado do doador").

### Modo 3: leva de 10 ganchos

Inputs: MUS, MUP, nicho. Ângulo é opcional: se veio, todos os 10 seguem ele; se não, varie.

Antes de escrever: busque ganchos no swipe (a linha do `buscar` já traz o gancho literal), monte a tabela hook → doador sem repetir doador, e escreva cada hook mantendo a construção e o tamanho do gancho doador, trocando só o conteúdo. Entregue o código e o gancho original ao lado de cada hook.

Divisão fixa:

- **5 hooks puxando o mecanismo do problema** (a causa oculta, o vilão, o erro). Padrão: "[causa real nomeada] está [dano] enquanto você [culpa o óbvio]" ou "o que trava [resultado] mora em [lugar inesperado]".
- **5 hooks puxando o mecanismo da solução** (o ritual, o truque, a receita + benefício com prazo). Padrão: "[ação simples e estranha] está fazendo [avatar] [resultado específico] sem [sacrifício esperado]".

Cada hook: 1-2 frases, com ângulo e código do doador entre parênteses ao final da linha.

### Os 3 testes (todo hook passa antes de entregar)

1. **Blob:** uma pessoa apática rolando o feed pararia? Precisa de cena, número concreto ou contradição visível.
2. **Bar:** você contaria isso pra um estranho num bar sem soar vendedor? Relato natural, gíria OK.
3. **Memória:** fica na cabeça 3 horas depois? Detalhe específico, nome chiclete ou anomalia.

Falhou um teste, reescreve. Anti-padrões (nunca): pergunta retórica genérica, "Imagine se...", "Você não vai acreditar...", "Hoje vou te ensinar...", autoridade declarada abrindo, empilhamento de adjetivos, "A verdade sobre...", "o que ninguém te contou", pergunta-dor genérica que o nicho já saturou.

### Aprofundamento opcional

Quando usuário pedir:

- **Regra 1-5-1:** 1 hook base + 5 variações, uma por gatilho (medo, ganância, autoridade, curiosidade, ego).
- **Dial back:** o mesmo hook em 3 intensidades (100%, 70%, 50%), para testar o quanto de promessa o público aceita.
- Arsenal maior de estruturas: skill master-hooks.

### Modo 15: hooks visuais

Input: anúncio ou hook textual + nicho. Entrega por conceito (gere 3 conceitos):

```
HOOK TEXTUAL: [1-2 frases]
HOOK VISUAL: [o primeiro plano que segura o dedo: objeto estranho, ação inesperada, close]
Cena 1: [objeto estranho / receita / anomalia]
Cena 2: [reação emocional de pessoa real]
Cena 3: [promessa visual (roupa larga, glicosímetro, casal)]
Cena 4: [CTA visual + verbal]
```

Banco de cenas por nicho (amplie pelo tema do anúncio):

- **Emagrecimento:** calça que não fecha, balança caindo, receita sendo preparada, roupa antiga servindo, amiga com inveja, mulher escondendo a barriga em foto.
- **Diabetes:** glicosímetro alto, comida comum como "vilã", pé formigando, idoso acordando de madrugada, receita na cozinha, quadro de explicação.
- **Disfunção erétil:** parceira frustrada virando de lado, comprimido azul com vergonha, casal se reconectando, receita simples, homem confiante no espelho.
- **Memória:** chave perdida na mão, nome esquecido no meio da frase, neto não reconhecido, colher de mel, foto antiga.
- **Renda extra:** tela de celular com saldo, pessoa no carro contando segredo, notificação de depósito, mesa de cozinha com notebook.

Regra: a cena 1 NUNCA mostra o produto nem o expert. Mostra a anomalia.
