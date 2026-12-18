# Plano de Conteúdo (passo 4: a escrita)

Fonte: aula 1, aula 2 (Notion) e aula 3. Escrever se resume a duas perguntas: o que escrever (a mensagem) e como escrever (o ângulo e o fluxo). O Plano de Conteúdo do Notion tem estes campos; a skill sempre os preenche e entrega junto com a peça.

## Campos do Plano (formato do Notion)

```
PLANO DE CONTEÚDO
Formato: [Carrossel | Legenda | Reels | Stories]
Objetivo e tipo: [sentimento → tipo]
Status: A fazer
Data de publicação: [data ou em branco]
Tema: [...]
Mensagem: [um aprendizado principal]
Ângulo: [o ângulo da história]
Fluxo:
  Título → [as palavras que descrevem o ângulo]
  Corpo → [desenvolvimento da mensagem]
  Final → [frase marcante sobre a mensagem]
Template: [T### ou "sem template"]
Doador do gancho: [ORG-###, escolhido na fase de gancho]
Análise: ✅ / ❌   (preenchida depois da publicação, ver analise.md)
```

## 1. O que escrever: a mensagem

Depois do tema, defina a mensagem principal: o aprendizado que a pessoa leva, uma frase só. É a única coisa que você quer que ela lembre.

Exemplo do curso: tema "por que você precisa de uma assessora de casamento" → mensagem "Deixe o estresse do casamento de lado. Concentre-se em ser a noiva."

Teste: se a mensagem precisa de "e" ligando duas ideias, são duas peças.

Quando o tema já é interessante o bastante, o próprio tema vira a mensagem (foi o caso do post viral da aula 3).

## 2. Como escrever: o ângulo

Pegue a mensagem e pense em formas de contá-la como história. Siga os 4 passos do curso:

1. Pegue a mensagem.
2. Escolha 2 ou 3 palavras-chave que despertem curiosidade em quem lê.
3. Imagine cenários que nascem dessas palavras.
4. Escolha o cenário mais interessante. Esse é o ângulo.

Exemplo do estudo de caso: palavras-chave "emoções" e "compra" → cenários (cada coisa que comprei por causa de como me faz sentir: xampu, cama, café) → ângulo escolhido.

**Checklist do ângulo (critérios da skill).** A aula 3 mostra um checklist de ângulo na tela, mas ele não foi capturado no material. Estes 6 critérios são da skill, não do curso:
1. Cabe numa cena concreta (um objeto, um lugar, um momento).
2. A pessoa se reconhece na primeira linha.
3. Junta duas palavras que normalmente não andam juntas.
4. Provoca o sentimento escolhido (um ângulo de aprendizado que só entretém falha o objetivo).
5. A mensagem fica a uma frase de distância do fim.
6. Dispensa termo técnico para ser entendido.

Gere 3 a 5 ângulos, pontue pelos critérios, recomende 1 e mostre os outros. O usuário decide.

## 3. O fluxo: título, corpo, final

| Parte | Função | Regra |
|---|---|---|
| Título | O ângulo da mensagem | Texto final fechado só depois do corpo (ver [hook.md](hook.md)) |
| Corpo | O desenvolvimento da mensagem | Exemplos da vida real (abaixo) |
| Final | A mensagem numa frase marcante | Use a frase de assinatura (power line) da marca se existir |

### Corpo: exemplos que vêm da vida real

Exemplo de vida real precisa vir da vida real. Técnica da aula 3: olhe ao redor e escolha 3 coisas que você vê, ouve ou toca. É mais fácil achar palavra para o que está na sua frente do que para o que você imagina. A skill pede ao usuário esses 3 itens (ou usa os dele, se ele contou a cena) e constrói o corpo em cima deles.

Sem cena real do usuário, a skill nunca inventa caso, nome, fala ou número. Use uma destas saídas:
- cena do próprio criador, perguntada no intake;
- placeholder explícito `[NOME]`, `[IDADE]`, `[NÚMERO]` para o usuário completar;
- cena ilustrativa em segunda pessoa ("Você dorme no sofá. Acorda no corredor."), marcada como ilustrativa, sem nome, fala, idade ou número de personagem fictício.

Para deixar o conteúdo prático, depois de a pessoa entender a mensagem, mostre uma aplicação do que a marca ensina (como na aula 3).

### Final

A mensagem em uma frase marcante. Marca que já usa frase de assinatura repete a mesma no fim de toda peça (a aula 4 recomenda uma ou duas, sempre repetidas). Criador iniciante segue o método: uma frase marcante nova, curta, que a pessoa consiga repetir.

Depois do final, no máximo 1 convite explícito (seguir, comentar, enviar a um amigo). A aula 4: as pessoas só maratonam o conteúdo se você pedir.

## Escolha do template

Com o ângulo definido, liste os candidatos (`python3 scripts/template.py --lista <tipo>`), leia 2 ou 3 com `python3 scripts/template.py T###` e escolha um, dizendo por quê. Template é andaime: as lacunas viram fato real da marca e o que a peça não pede sai. O exemplo resolvido do curso (`--com-exemplo`) é só para entender a intenção do template; nenhuma frase dele entra na peça.

## Saída desta fase

O bloco `PLANO DE CONTEÚDO` inteiro, com Fluxo em rascunho (título provisório). O usuário confirma o plano antes da fase de craft quando mudar o ângulo ou a mensagem; se só ajustar palavra, siga.
