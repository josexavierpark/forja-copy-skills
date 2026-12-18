# Auditoria de forma

Roda `scripts/auditar.sh`. Três camadas: Slop Score, scan de regras e sinais de ritmo.

Veracidade não entra aqui. Prova, número, nome de depoimento e escassez vão para nota separada no fim da entrega, sem alteração do texto.

## Como ler o Slop Score

Reprova em 30 ou mais. Qualquer eixo em 50 ou mais é conserto obrigatório, mesmo com nota geral boa.

Passe sempre as N peças do mesmo autor na mesma chamada. Uma peça sozinha não mede templating, e peças de autores diferentes juntas se penalizam pelo vocabulário do briefing comum.

## O que cada eixo pede

**Templating alto.** O escritor repetiu esqueleto entre peças. Olhe a linha "esqueletos reusados": ela nomeia a frase. Conserto: reescrever aquele movimento numa das peças, não em todas. Em peça longa, boa parte da repetição vem do formato (abertura pós-quiz, bloco de oferta), então confira se o esqueleto repetido é escolha ou é exigência da estrutura.

**Ritmo alto.** No Gemini, quase sempre é metrônomo: muitas frases seguidas do mesmo tamanho. Conserto: juntar duas frases curtas numa longa a cada três ou quatro linhas, e cortar uma no osso logo depois. Não reescreva o parágrafo inteiro.

**Concisão alta.** Enchimento. Corte a frase que repete a ideia anterior com outras palavras.

**Tells alto.** Excesso de regra-de-três, dois-pontos e vocabulário denunciador. Quebre as listas de três em duas ou quatro.

## Sinais de ritmo do scan próprio

- **Metrônomo de 6 ou mais** frases seguidas no mesmo compasso: conserto obrigatório.
- **Menos de 15% de frases curtas**: o texto está pesado, falta frase de impacto.
- **Frase média abaixo de 10 palavras**: monotonia picada, vício típico do Gemini em texto longo.
- **Frase média acima de 18**: vício de texto empolado.

## Prioridade por formato

**Curto (anúncio, hook, e-mail):** CTA repetida entre peças; voz de cliente e não de especialista; ritmo.

**Longo (mini-VSL, VSL, página):** ritmo em primeiro lugar, é onde o Gemini desaba; depois a abertura, onde ele recicla molde; depois o bloco de oferta.

**Sempre:** o vício do próprio Claude, que é repetir a fórmula de oferta e de CTA entre peças. Cobrar variedade de um lado e não do outro invalida a auditoria.

## Revisão

Devolva ao Gemini com a correção nomeada e o trecho citado. Nunca "melhore o ritmo". Diga qual sequência de frases está no mesmo compasso e o que fazer com ela.

Duas voltas no máximo. Na terceira, o Claude reescreve o trecho na mão: sai mais barato que outra chamada de 40k tokens.
