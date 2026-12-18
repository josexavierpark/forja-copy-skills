# Como montar o dossiê

O dossiê é o que o Gemini lê. Ele carrega a substância; a skill de copy carrega a forma.

Grave como `DOSSIE-<peça>.md` na pasta do projeto, dentro do diretório de trabalho. Arquivo dentro do workspace tem leitura liberada por padrão, então o Gemini abre sem pedir permissão.

## Por que arquivo, e não prompt

Cada chamada do `agy` já carrega de 30k a 90k tokens fixos, sem cache entre chamadas. Colar o briefing inteiro no prompt engorda isso a cada volta de revisão. Com dossiê em arquivo, o prompt fica curto e a revisão só manda a correção.

## Estrutura

Oito seções, nesta ordem. Corte a que não se aplica, nunca invente conteúdo para preencher.

1. **Produto e destino.** O que é, para onde manda o leitor, e como esse destino deve ser chamado no texto. Diga explicitamente o que é proibido chamar de curso, treinamento ou programa quando for tráfego frio.
2. **Avatar.** Comportamento concreto, não demografia. "Acorda cinco vezes por noite e já tentou largar no berço" vale mais que "mãe de 25 a 40 anos". Use o vocabulário nativo do público quando o material trouxer.
3. **Big Idea.**
4. **Única Crença.** A frase que a peça inteira existe para fazer a pessoa aceitar.
5. **Mecanismo.** Nome chiclete sensorial de 2 a 4 palavras, com a explicação concreta do que acontece. Nunca sigla.
6. **Causa raiz do problema.** O que dispara o sintoma, em linguagem física.
7. **Prova disponível.** O que é real e pode ser usado. Se autorizar prova fabricada para teste, escreva isso no dossiê com todas as letras, porque a auditoria não checa veracidade.
8. **Restrições.** Do nicho, do compliance e do cliente. Aqui entram as promessas proibidas e as ressalvas obrigatórias.

Fecha com **Formato pedido**: suporte, tamanho e disfarce (confissão, alerta, descoberta acidental, bastidor).

## Regras

Escreva o dossiê em português, com as mesmas restrições de estilo da casa. O Gemini absorve o tom do que lê.

Não coloque estrutura de blocos no dossiê. A estrutura vem da skill de copy e dos doadores do swipe, escolhidos pelo Claude na fase de retrieval.

Não mande o Gemini garimpar swipe. Se um doador importa, cite o código e resuma o movimento estrutural em duas linhas dentro do dossiê.
