# Modo "só o design": a copy já existe

Entrada: uma copy pronta e aprovada, em markdown, doc ou HTML antigo. Saída: a mesma copy, desenhada e publicada.

Aqui o intake se inverte. Nas fases normais a skill pergunta para poder escrever; neste modo ela **lê para descobrir o que já foi decidido**, e só pergunta o que a copy não responde.

Uma coisa não muda: **a ordem dos 14 blocos continua sendo contrato**. Design não conserta bloco fora de ordem, e nenhuma nota de acabamento compensa um checkout no bloco 5.

## As três ferramentas continuam obrigatórias

Este modo é a fase 4 no centro, então ele roda o que a fase 4 roda, inteiro:

| Ferramenta | Papel |
|---|---|
| skill **frontend-design** | gosto e ponto de vista; os defaults de IA a evitar |
| skill **ui-ux-pro-max** | paletas, pares de fonte, regras de UX |
| [checklist-10k.md](checklist-10k.md) | oito eixos, nota por seção, piso 8 |

Paleta nova para esta oferta, como sempre ([design.md](design.md)). Copy reaproveitada não autoriza sistema visual reaproveitado: a página que a pessoa já viu é a que denuncia o molde.

O piso 8 continua travando a fase 7. Ele é a única nota que este modo tem, porque o critique inteiro julga texto.

## Fase 1 invertida: ler a copy

Três saídas obrigatórias, nesta ordem.

### 1. O mapa reverso

Percorra a copy e marque a que bloco cada pedaço corresponde:

```
MAPA REVERSO:
  01 vender sozinho ......... presente
  02 depoimentos ............ presente, 3 prints
  03 dor latente ............ presente, 5 ruminações
  04 transição .............. AUSENTE
  ...
  09 primeiro card .......... presente
  ...
  12 segundo card ........... AUSENTE (a copy tem um card só)
```

Bloco ausente e bloco fora de ordem são achados, não erros a corrigir por conta própria. Liste os dois e devolva ao usuário antes de desenhar, com a recomendação e o custo de cada opção. Quem decide continua sendo ele, e o que ele decidir entra no `CONFIG`.

O caso mais comum é o bloco 12 ausente: a copy foi escrita com um card só. Repetir o card do bloco 9 é trabalho de design, não de copy, e é a recomendação padrão.

### 2. O `CONFIG` extraído

O mesmo bloco da fase 1, preenchido pela leitura em vez da pergunta:

```
CONFIG (extraído da copy):
  modelo de preço ....... escada de dois planos   [dois preços na copy]
  bloco 3 ............... dor latente             [5 ruminações]
  garantia .............. dentro do FAQ           [pergunta 4 do FAQ]
  botão na dobra ........ não                     [nenhuma menção]
  barra fixa de mobile .. n/a                     [decisão de design, perguntar]
  depoimento ............ print real              [3 arquivos citados]
```

Anote a evidência ao lado de cada linha. O que a copy não responde vira pergunta, e o que ela responde não vira pergunta: perguntar o que já está escrito é sinal de que ninguém leu.

Duas linhas do `CONFIG` são de design e continuam sendo perguntas mesmo com a copy pronta: **barra fixa de mobile** e **botão na dobra**, porque nenhuma das duas depende do texto.

### 3. A lista do que falta para publicar

Copy aprovada quase nunca traz o que a página precisa. Levante antes de desenhar:

- link do checkout, um por plano
- preço, parcelamento e âncora de cada card
- CNPJ, e-mail em domínio próprio e cidade, para o bloco 14
- os arquivos de imagem citados, ou a decisão de gerar o que a fase 5 permite gerar
- o preço que o criativo anuncia, que a dobra tem que confirmar

Item que falta é marcador de pendência, e marcador de pendência aborta o empacotar na fase 9.

## Gate

```
brief=pass  quando o mapa reverso está completo, o CONFIG extraído tem evidência
            em cada linha, e a lista do que falta foi respondida ou aceita como
            pendência conhecida
```

## O que roda, e o que muda

| Fase | Neste modo |
|---|---|
| 1 Intake | invertida, como acima |
| 2 Retrieval | roda, e escolhe a doadora pela oferta e pelo tipo de prova, não pelo texto |
| 3 Craft | **não roda.** A copy é do usuário |
| 4 Design | roda inteira, com as três ferramentas |
| 5 Imagens | roda inteira |
| 6 Critique | **vira leitura, e não trava.** Ver abaixo |
| 7 Audit | roda, com as seções de copy suspensas. Ver abaixo |
| 8 Polish | só os passes 3 e 4 (celular e primeira dobra), sem tocar no texto |
| 9 Empacotar | roda inteira, com os quatro guardas |
| 10 Publicar | roda inteira |

### O critique neste modo

As 10 heurísticas de [critique.md](critique.md) julgam texto, e o texto não é seu. Pontue mesmo assim, e **entregue a nota como leitura, sem piso e sem travar nada**. O usuário decide se quer mexer.

Uma exceção: o item 10 (o visual avança do problema para a solução) é de design, e ele continua valendo com o peso de sempre.

Quando a nota de copy sair muito baixa, diga em uma frase qual bloco puxou para baixo e ofereça reescrever aquele bloco. Oferecer é o limite; reescrever copy aprovada sem pedido não acontece.

### O audit neste modo

Continuam travando `audit=pass`, sem exceção nenhuma:

- **Estrutura:** ordem dos 14 blocos, nenhum checkout antes do bloco 9, card do 12 idêntico ao do 9, parcelamento antes do preço à vista, âncora dentro do teto, rodapé completo
- **Coerência:** nome, número e preço iguais em todas as ocorrências, cada card abrindo o checkout do plano que descreve
- **Verdade:** nenhuma pessoa real gerada por IA, nenhum print processado por IA, nenhum depoimento inventado
- **Design:** os oito eixos, nenhuma seção abaixo de 8
- **Técnico:** a seção inteira

Ficam suspensas, e viram observação no relatório em vez de reprovação:

- frases de rótulo nos títulos de bloco
- palavras-vício, CTA fraca e abertura-cacoete
- em-dash e "Não é X, é Y" **no texto que veio do usuário**

O em-dash continua reprovando em tudo que **você** escreveu na página: microcopy de botão, selo, legenda de imagem, texto de FAQ que você formatou. A suspensão vale para o texto de origem, não para o seu.

Quando um item suspenso aparecer, liste no relatório com a linha e a sugestão de troca. É informação para o usuário decidir, e não motivo para segurar a publicação.

## O erro que este modo comete

Redesenhar a copy sem perceber. Trocar a ordem de dois argumentos porque o layout ficou melhor, cortar uma frase porque não coube no card, transformar um parágrafo em três bullets porque fica mais leve.

Bullet e parágrafo mudam o que a frase faz: parágrafo argumenta, bullet lista. Copy aprovada em parágrafo continua em parágrafo.

Se o texto precisa mudar para caber, o layout está errado, não o texto. Volte ao layout. Quando a mudança for mesmo necessária, pergunte antes e mostre as duas versões.
