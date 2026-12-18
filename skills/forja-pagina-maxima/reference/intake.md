# Fase 1: Intake e mapa dos blocos

**Com a copy já escrita, esta fase não vale: use [so-design.md](so-design.md),** que inverte o intake e lê a copy em vez de perguntar.

Colete antes de escrever uma linha. Pergunte em blocos, não uma a uma, e ofereça o que já der para deduzir das fontes que o usuário mandou.

## O que precisa existir

| Campo | Por que trava a página sem ele |
|---|---|
| Oferta e promessa em uma frase | é o bloco 1 inteiro |
| Persona e as 5 ruminações | é o bloco 3, e sem elas ele vira texto de marca |
| Entregáveis, com nome e uma frase de valor cada | blocos 6 e 8 |
| Bônus | bloco 6 |
| Preço, parcelamento e âncora | blocos 8, 9, 10, 12 |
| Link do checkout | blocos 9 e 12 |
| Garantia | bloco 13 |
| CNPJ, e-mail, cidade | bloco 14 |
| Prova social disponível | decide se o bloco 2 existe |
| Autoridade e credenciais | decide se o bloco 11 existe |
| Material visual real | decide o que a fase 5 pode fazer |
| Preço que o criativo anuncia | a dobra tem que confirmar esse número |

Sob escada de planos, três campos a mais:

| Campo | Por que trava a página sem ele |
|---|---|
| Quais entregáveis ficam no essencial | o essencial precisa cumprir a promessa da dobra sozinho |
| Preço e âncora de cada plano | são dois cards, com dois riscados |
| Os dois links de checkout | blocos 9 e 12 |

## Fontes que encurtam o intake

Peça antes de perguntar. Quase tudo já existe em algum lugar:

- **VSL ou mini-VSL da oferta:** entrega promessa, mecanismo nomeado, dor, história e oferta prontos.
- **Página antiga da mesma oferta:** entrega preço, garantia, CNPJ, âncora e o que já foi testado.
- **Briefing da forja-oferta:** entrega persona, causa raiz e posicionamento.
- **Quiz do funil:** entrega o vocabulário exato da persona.

Leia tudo antes de perguntar qualquer coisa. Pergunte só o que sobrou.

## As duas perguntas obrigatórias

**Pergunte sempre, nas duas.** Mesmo quando usuário mandou briefing completo, mesmo quando a resposta parece óbvia, mesmo quando ele pediu "só a copy". Não decida por ele e não deduza da oferta.

Quando ele não responde ou manda seguir, vale a coluna padrão, que é o método original.

### Pergunta 1: modelo de preço

> A página vai rodar com **um plano** ou com **escada de dois planos**?
>
> 1. **Plano único.** Um preço, um card, repetido nos blocos 9 e 12. É o padrão do método.
> 2. **Escada de dois planos.** Um plano de entrada com o núcleo da promessa e um premium com todos os bônus, lado a lado no mesmo bloco 9. O criativo continua anunciando o preço de entrada. Pede que os order bumps saiam do checkout.

Se ele escolher a escada, leia [../theory/escada-de-planos.md](../theory/escada-de-planos.md) antes de seguir, e confira a regra de partição: o essencial cumpre a promessa do bloco 1 sozinho. Se não cumprir, diga isso e recomende plano único. A decisão continua sendo dele.

Se ele escolher a escada, pergunte também: **existe order bump no checkout hoje?** Se existe, ele sai, e o conteúdo dele provavelmente é o premium.

### Pergunta 2: variantes de estrutura

> Quer alguma destas variantes? Todas são opcionais e a página funciona sem nenhuma.
>
> 1. **Bloco 3 como mitos** em vez das 5 ruminações de dor. Serve quando a persona trava por uma crença errada, e não por uma dor.
> 2. **Garantia como bloco próprio** logo depois do preço, em vez de só dentro do FAQ.
> 3. **Botão na dobra** que desce até a oferta. Não é checkout, é âncora interna.
> 4. **Barra fixa no mobile** com o preço de entrada, apontando para a oferta.
> 5. **Depoimento com nome e horário**, quando existe o texto e não existe o print.
> 6. **Nenhuma.** Segue o método puro.

Múltipla escolha. Detalhe de cada uma em [../theory/variantes-de-estrutura.md](../theory/variantes-de-estrutura.md).

### A saída das duas perguntas

```
CONFIG:
  modelo de preço ....... plano único | escada de dois planos
  order bump ............ n/a | sai do checkout
  bloco 3 ............... dor latente | 3 mitos
  garantia .............. dentro do FAQ | bloco próprio
  botão na dobra ........ não | âncora interna
  barra fixa de mobile .. não | âncora interna
  depoimento ............ print real | card com horário | bloco removido
```

O `CONFIG` acompanha a página até a fase 10. Craft, design, critique e audit leem daqui.

## O mapa dos blocos

Saída obrigatória desta fase. Percorra os 14 e marque o destino de cada um antes de escrever:

```
MAPA:
  01 vender sozinho ......... [fonte]
  02 depoimentos ............ [fonte] | REMOVIDO (sem prova real)
  03 dor latente ............ 5 ruminações de [fonte]
  ...
  11 autoridade ............. [fonte] | REMOVIDO (não fortalece a promessa)
  ...
  14 rodapé ................. CNPJ [x] e-mail [x] cidade [x]
```

Bloco sem fonte é bloco que você vai inventar. Volte e pergunte.

Anote no mapa a variante escolhida ao lado do bloco que ela afeta, para que a fase 3 não precise voltar aqui: `03 dor latente ......... 3 mitos, fonte [x]`.

## Mais duas perguntas que economizam retrabalho

1. **Existe presente surpresa na oferta?** Se existe, ele nunca aparece na página, e você precisa saber disso antes de listar os entregáveis.
2. **Onde a página vai morar?** Subdomínio já existente ou primeiro da conta muda a fase 10 inteira.

## Gate

`brief=pass` só depois de duas coisas: o `CONFIG` respondido nas duas perguntas obrigatórias, e o mapa dos 14 blocos completo, com cada bloco apontando para uma fonte real ou marcado como removido por decisão consciente.
