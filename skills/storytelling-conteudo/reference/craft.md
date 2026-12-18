# Craft (escrever a peça por formato)

Entrada: `PLANO DE CONTEÚDO` confirmado e 2 ou 3 templates escolhidos. Leia as regras da casa (`~/.claude/skills/forja-skill/dna/regras.md`) antes de escrever. Todos os formatos seguem o mesmo fluxo do curso: título (ângulo), corpo (desenvolvimento), final (mensagem em frase marcante). O título só fecha na fase [hook.md](hook.md).

Regras de forma, valem em todo formato:
- Uma frase por linha, com respiro (alavanca 1 da DNA).
- Conectores de fala (Mas, E, Então, Olha). Nenhum conector acadêmico.
- Cena sensorial com nome próprio e uma fala entre aspas quando houver caso real. Sem caso real: placeholder visível.
- Uma mensagem. Se uma frase não serve a ela, sai.
- Contraste do curso fica fora, inclusive em par equilibrado sem "não". Afirme o que é, no positivo.
- A estrutura vem do template (`scripts/template.py T###`); as palavras, não. Nenhuma frase do exemplo do curso entra na peça.
- Zero número, nome ou fato inventado. Dado de ciência, saúde ou mercado vai para a nota de checagem (ver [audit.md](audit.md)).

## Carrossel

Estrutura (aula 4): capa, corpo, fechamento. Entre 6 e 9 slides funciona bem (os exemplos do curso têm de 4 a 9).

| Slide | Papel | Texto |
|---|---|---|
| 1 | Capa: gancho (o ângulo) | Título legível de longe, sem gritar. Subtítulo curto, com convite ("Arraste para o lado") |
| 2 a N-1 | Corpo | 1 a 3 frases por slide. Uma frase em destaque (as "palavras marcantes") |
| N | Fechamento | Final: a mensagem numa frase (power line) + 1 convite explícito |

Cada slide termina deixando a pessoa com vontade do próximo: a última linha abre a seguinte. Um slide, uma ideia.

Entregue slide a slide neste formato, já com o layout de [carrossel-design.md](carrossel-design.md):

```
SLIDE 1 (capa) | pacote T5, gancho
Título: ...
Subtítulo: ...
Destaque: [palavras em cor secundária]
```

## Legenda

```
Linha 1: o título (o ângulo), fechável sozinho na prévia do feed
Corpo: 4 a 10 linhas curtas, uma frase por linha
Final: a mensagem em frase marcante
Convite: 1 (seguir, comentar uma palavra, enviar a alguém)
Texto alternativo: 1 a 2 frases descrevendo o conteúdo (ajuda o algoritmo a entender e entregar)
```

Legenda que acompanha carrossel não repete os slides. Ela traz a cena pessoal que os slides só resumem, e termina no mesmo final.

## Roteiro de Reels curto

Falado, de 15 a 40 segundos, entre 40 e 100 palavras (regra da skill; o curso diz só que o fluxo vale para roteiros de Reels).

```
HOOK (0 a 3 s): fala + texto na tela (o título/ângulo)
CORPO: 3 a 6 frases curtas, uma por linha, cada uma com imagem ou gesto indicado
FINAL: a mensagem em uma frase (frase de assinatura da marca, se houver)
CONVITE: 1
LEGENDA: curta, mesmo final
```

Escreva para ser falado: frase que a pessoa diria em voz alta sem tropeçar. Para depurar o registro falado, use a skill `fala-simples` (opcional).

## Sequência de stories

De 4 a 7 stories. Um story, uma ideia.

| Story | Papel |
|---|---|
| 1 | Título (o ângulo), com pergunta ou enquete que abre curiosidade |
| 2 a N-1 | Corpo, uma cena ou um passo por story |
| N | Final (a mensagem) + interação (caixa de pergunta, enquete, resposta por DM) |

Stories também servem de apoio a um carrossel: a enquete nos stories antes de publicar o carrossel é a rotina da aula 3 (ver [analise.md](analise.md)).

## Production bar (saída da fase)

- [ ] A peça entrega o sentimento do Plano? Releia como a pessoa do intake.
- [ ] Uma mensagem só, e ela está no final.
- [ ] Todo exemplo vem de cena real do usuário ou está marcado como placeholder.
- [ ] O corpo usa 3 coisas vistas, ouvidas ou tocadas, quando o tipo é educativo ou inspiracional.
- [ ] O formato respeita os limites acima.
- [ ] Scan central OK (ver [audit.md](audit.md)).

Passou? Siga para hook. Falhou? Reescreva o corpo, não a regra.
