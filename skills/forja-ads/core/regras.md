# Regras da casa (núcleo único)

Fonte única das regras de forma para anúncio cold. Toda referência da skill aponta para cá; o `ESCRITOR.md` resume este arquivo para o modelo que escreve; o `scan_forma.py` verifica a parte mecânica com os padrões de `forma.json`. Mudou uma regra: mude aqui e no `forma.json`, em nenhum outro lugar.

## 1. Destino

O anúncio vende o clique, nunca o produto. O destino é sempre VSL, quiz, teste ou página de captação gratuita.

| Destino | Como chamar |
|---|---|
| VSL longa | esse vídeo, essa apresentação, essa explicação |
| Mini-VSL | esse vídeo rápido, essa demonstração |
| Quiz ou teste | esse teste, essa avaliação rápida, esse diagnóstico |
| Captação (evento, material) | essa aula, esse material, esse passo a passo |

Nunca: curso, treinamento, programa, produto, mentoria. Na captação, a pessoa ainda não começou nada: nunca "termine" ou "volte lá" a inscrição.

## 2. Dinheiro

Padrão: nenhuma quantia em dinheiro, nem preço, desconto, "grátis valendo R$ X" ou faturamento.
Exceção só quando o dossiê trouxer o número E o lote autorizar por escrito (linha `Dinheiro: âncora autorizada` no brief): aí vale uma âncora do valor do conteúdo gratuito, nunca o preço do que se vende. Renda ou resultado em reais do narrador só se for fato do dossiê.

## 3. Fatos

Prova, número, nome, prazo, vaga e urgência vêm do dossiê ou do brief. Sem o dado: escreva sem ele, ou use marcador explícito ([NOME], [IDADE], [RAZÃO_REAL]). Nunca invente estudo, especialista, escassez ("só até amanhã", "sai do ar") nem caso com cara de real.

O nome do mecanismo vem do brief e é idêntico em todas as peças do lote. Sem nome no brief: descreva o mecanismo sem batizar. Nome novo só quando usuário pedir sugestão.

## 4. CTA: a espinha de 5 partes

1. Ponte: uma linha que liga o que a pessoa acabou de sentir ao próximo passo.
2. Comando: o gesto concreto (o que tocar, responder, assistir).
3. Valor: o que ela leva do destino, com fato do dossiê (sem quantia, ver regra 2).
4. Urgência com razão real. Use a razão do dossiê; sem ela, use um dos tipos de razão abaixo, nunca prazo inventado.
5. Segundo comando: curto, fecha a peça.

Tipos de razão para agir agora (o diretor sorteia um tipo por peça e escreve no brief; o escritor cria a frase, nunca copia exemplo):

| Tipo | O que a frase diz |
|---|---|
| Custo de cada dia | o que a pessoa perde ou repete a cada dia sem resolver |
| Momento da dor | o próximo horário ou situação em que o problema volta |
| Hábito que se reforça | quanto mais tempo, mais o padrão se firma (só se o dossiê sustenta) |
| Evento do dossiê | data, aula, abertura ou fechamento que o dossiê traz |
| Agir enquanto lembra | fazer agora, enquanto a cena ainda está fresca, porque leva pouco tempo |
| Comparação com o esforço atual | o passo é menor que o esforço que ela já faz todo dia |
| Primeiro passo pequeno | o compromisso para começar é mínimo |

Vídeo de até 30 segundos: as 5 partes cabem em 2 ou 3 frases. O comando é um gesto concreto que combina com a voz da peça. Nenhum comando nem última frase igual em mais de 1 de cada 4 peças do lote.

## 5. Formato manda no corte

| Tamanho | Blocos |
|---|---|
| Até 30 s ou 90 palavras | gancho, tensão, mecanismo ou prova (um), CTA comprimida |
| 30 a 90 s ou 90 a 250 palavras | gancho, cena, mecanismo do problema, caminho, prova se houver, CTA |
| Acima de 90 s ou 250 palavras | anatomia completa (regras-de-ouro.md), com objeção e depoimento |

A ordem dos blocos vem do doador aberto no swipe. Bullets e segundo CTA só acima de 250 palavras.

## 6. Forma (o scan verifica)

- Zero travessão (— ou –). Troque por vírgula, ponto, dois-pontos ou parênteses.
- Zero oposição binária "não é X, é Y" e variantes ("não era falta de X, era Y", "X não é o culpado"). Nomeie o culpado real direto, no positivo.
- Zero duas frases seguidas começando com "Não".
- Zero palavras e fórmulas da lista em `forma.json` (vício de IA, conector acadêmico, CTA nua, abertura-cacoete).
- Sem emoji, negrito, hashtag ou rótulo ("CTA:", "Gancho:") na peça.
- PT-BR com acentuação de norma culta, inclusive tá, pra, tô.

## 7. Dossiê de lote

O dossiê que vai para os escritores traz os fatos em tópicos secos, sem frase pronta: "ciclo do sono: cerca de 40 min", "trocas por noite: 15 a 17", "destino: teste, 9 perguntas, 1 minuto". Frase bem escrita no dossiê vira a mesma frase em todas as peças. Exemplos de frase também não entram: nem no dossiê, nem no brief.

## 8. Lote

Quando houver mais de uma peça:
- abertura, comando de CTA e última frase não se repetem em mais de 1 de cada 4 peças;
- frase pronta do dossiê não é copiada igual em várias peças: reescreva com as palavras da voz da peça;
- um detalhe de fato que só serve a uma mecânica fica só nela;
- as frases do anúncio vencedor ficam reservadas às peças de variação dele;
- o diretor roda `core/scan_forma.py <pasta> --lote` antes de revisar: o que passar do teto de repetição é reescrito, começando pelas peças que repetem a expressão mais comum.
