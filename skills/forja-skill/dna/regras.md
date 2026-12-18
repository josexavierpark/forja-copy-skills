# Regras da casa (DNA central)

Fonte única das regras de forma de todas as skills de copy. As skills não copiam este arquivo: apontam para ele (`~/.claude/skills/forja-skill/dna/regras.md`). A parte mecânica está em `forma.json` e é verificada por `scan_forma.py`. O que exige leitura está em `juizo.md`, que é do diretor. Mudou uma regra: mude aqui e no `forma.json`.

Cada regra traz o motivo, para que valha também nos casos que a lista não cobre.

## 1. Forma

- **Sem travessão** (—, – ou --). Use vírgula, ponto, dois-pontos, parênteses ou ponto e vírgula. Motivo: o leitor brasileiro associa o travessão a texto de IA.
- **Sem oposição binária**: "não é X, é Y", "isso não é X. É Y.", "não era falta de X, nem de Y", "X não é o culpado". Nomeie o que é, no positivo. Motivo: é a construção que mais denuncia IA em copy brasileira, e o leitor já a reconhece.
- **Sem duas frases seguidas começando com "Não"**. Motivo: a série de negações é o ritmo de metrônomo da IA.
- **Sem as fórmulas do corpus** ("tem nome:", "existe. Funciona.", "não é teoria", "é um passo", "você nunca ouviu falar nisso", "eu sei que parece"). Motivo: são as frases que o usuário já corrigiu à mão em produção.
- **Sem pergunta-moldura** ("A melhor parte? ...", "O detalhe? ..."). Uma pergunta curta respondida na hora ("Por quê? Porque...") cabe uma vez por peça, no meio, nunca abrindo nem fechando.
- **Sem segredo revelado** ("o que ninguém te conta"). Dê a informação direto.
- **Conector e adjetivo comuns** (portanto, contudo, além disso, incrível...) não são proibidos: viram vício quando se acumulam. O scan acusa a partir de 3 em 400 palavras.
- **Acentuação de norma culta**, inclusive em tá, pra, tô. Ponto e vírgula é permitido.
- **Negrito, emoji e hashtag** dependem do formato: fora de roteiro falado e de anúncio; cada skill liga no `forma.local.json` o que não vale para ela.

## 2. Fatos

- Prova, número, nome, prazo, vaga e urgência vêm do dossiê ou do brief. Sem o dado, escreva sem ele ou use marcador ([NOME], [IDADE], [NÚMERO], [RAZÃO_REAL]). Motivo: exigir número de quem não tem o dado empurra o modelo a inventar.
- Nada de escassez inventada ("só até amanhã", "últimas vagas", "sai do ar").
- O nome do mecanismo vem do brief e é idêntico em todas as peças do lote. Sem nome no brief, descreva sem batizar. Nome novo só quando o usuário pedir sugestão. Sigla nunca.
- Quantia em dinheiro: só nas peças cujo formato é vender (página de vendas, bloco de oferta da VSL, e-mail de oferta) e só a do dossiê. Anúncio, quiz e captação não citam dinheiro. A skill declara isso no `forma.local.json` (opcional `dinheiro`).

## 3. Recursos de estilo: cardápio, não checklist

Recursos disponíveis, escolhidos pelo formato e pelo doador, nunca todos na mesma peça:
- frase por linha (só onde o formato pede: legenda, e-mail curto);
- conector de conversa;
- mecanismo nomeado (com o nome do brief);
- cena com nome próprio e fala;
- uma anáfora (no máximo 1 por peça, e em no máximo 1 de cada 4 peças do lote);
- objeção reconhecida no meio (no máximo 1 por peça);
- intertítulo narrativo (só em peça longa de leitura, como página e VSL escrita).

Em lote, o diretor sorteia 2 ou 3 recursos por brief. Motivo: quando toda peça tenta cumprir a mesma lista, o lote sai com a mesma assinatura.

## 4. Exemplos

- Frase de exemplo que chega a quem escreve vira clone no lote. A regra descreve o tipo do que se quer, sem dar a frase.
- Se precisar ilustrar, use um nicho diferente do lote e marque "não copie".
- Todo exemplo bom de uma skill passa no `scan_forma.py`.

## 5. Dossiê de lote

O dossiê que vai para os escritores traz os fatos em tópicos secos ("ciclo: cerca de 40 min"), sem frase pronta. Motivo: frase bem escrita no dossiê reaparece igual em várias peças.

## 6. Lote

- Abertura, comando final e última frase não se repetem em mais de 1 de cada 4 peças.
- Um detalhe de fato que só serve a uma mecânica fica só nela.
- O diretor roda `scan_forma.py <pasta> --lote --nomes "<nomes próprios>"` antes de revisar e reescreve o que passar do teto, começando pela expressão mais repetida.
- O que a revisão pegar entra em `vicios-observados.md`.

## 7. Registro

Cada skill define o próprio registro (léxico, gírias, contrações) pelo público e pelo formato. A DNA só exige norma culta na acentuação.
