# Variantes (modos 9 e 10)

Reembalagem do mesmo anúncio para teste. A promessa central e os sagrados (mecanismo, prova, CTA destino) não mudam; a roupagem muda inteira.

## Modo 9: transformar em UGC

Copy com cara de vídeo gravado por pessoa comum, não por copywriter.

### Conversões obrigatórias

- Frases curtas, ordem falada, contração natural (tá, pra, tô) com acentuação correta.
- Abre em situação real, no meio da vida ("gente, eu não ia postar isso, mas...").
- Testemunho em 1ª pessoa ou quase-fofoca: "eu vi", "eu testei", "minha mãe fez", "minha amiga me mostrou".
- Ceticismo do próprio narrador embutido ("eu achei que era besteira").
- Prova vira observação doméstica: roupa caindo, marido comentando, glicosímetro na mesa. Nada de "estudos comprovam" na boca de gente comum.
- CTA com as 5 partes em fala simples, sem tom de anúncio ("deixei o teste que ela me mandou aqui embaixo, faz antes de dormir hoje").
- Zero header, zero bullet: UGC é fala corrida em parágrafos curtos.

### Personas UGC (escolha 1; default: a mais próxima do avatar)

Avatar transformado | expert explicando informal | esposa contando do marido | amiga revelando | filho/filha contando dos pais | pessoa reagindo a uma descoberta | estilo fofoca ("não era pra eu contar isso").

Entrega: 1 versão UGC completa + linha indicando a persona usada. Se o usuário pedir mais, gere com personas diferentes.

## Modo 10: variações para teste

Dois jeitos. **Por eixo** (padrão com anúncio colado): 5 versões, cada uma puxando um eixo. **Por estrutura** (padrão com brief, herdado da copy-ads): 3 versões, cada uma com um doador de `--estrutura` diferente no swipe, sem nenhuma frase em comum entre elas. A versão por estrutura roda pela cadeia verbatim ([engine-verbatim.md](engine-verbatim.md)): um doador e uma ficha de ideia única por versão, sem critique nem polish. O usuário pode pedir N e eixos específicos.

| Versão | Eixo | O que muda |
|---|---|---|
| 1 | Científica | Causa e efeito explicado, autoridade, tom de descoberta |
| 2 | Emocional | Cena de rotina, vergonha/virada, relação (casamento, filhos, espelho) |
| 3 | Conspiratória | Indústria vs alternativa simples, "o que não te contam" |
| 4 | UGC | Roda o modo 9 embutido |
| 5 | Prova social | Abre no resultado de terceiro, empilha casos, viralização |

Regras:

- Cada versão é REESCRITA completa sob o eixo (o eixo comanda o anúncio inteiro, como um ângulo), não o mesmo texto com 2 frases trocadas.
- Hooks diferentes entre as 5 (tipos distintos, ver [hooks.md](hooks.md)).
- Cada versão precisa ser um conceito novo pro algoritmo: se duas ficaram parecidas, mate uma e puxe outro eixo (agressividade, avatar, história usada, formato).
- Entrega compacta: as versões em sequência, separadas por régua, cada uma com rótulo de 1 linha (eixo + hook type). Critique/audit rodam sobre o conjunto; score individual só se o usuário pedir.
