# Ficha de ideia única

Cada anúncio da modelagem verbatim recebe a sua própria ficha, com UMA ideia. O escritor usa tudo o que recebe: se a ficha trouxer os dois mecanismos, três metáforas e a história do expert, o anúncio sai com todos eles, e isso derruba a conversão (regra do 1). O anúncio vende a curiosidade do clique; a explicação fica para o vídeo.

Nunca entregue ao escritor a ficha completa da oferta. Ela serve a quem escolhe as ideias (você ou o Selecionador), e daí saem as fichas de ideia única, uma por arquivo, em `fichas/<oferta>-ideias/<ideia>.md`.

## Formato

Seis linhas, em tópico seco (frase bem escrita na ficha vira frase copiada no anúncio):

```
Público: quem é, em que situação está, qual o sintoma que ela reconhece.
Expert: nome, credencial em poucas palavras.
Promessa: o resultado central, sem prazo inventado.
CTA específica: o que a pessoa faz depois do clique (assistir ao vídeo, fazer o teste, responder o quiz).
Ideia única do anúncio: o único conceito que este anúncio carrega, numa linha seca, e o que fica em aberto como curiosidade.
Fica para o vídeo, não citar: palavra-chave 1, palavra-chave 2, palavra-chave 3.
```

Regras de cada linha:

- Ideia única do anúncio: o `ganchos.py` lê essa linha pelo rótulo exato. Escreva o conceito (o vilão, o nome chiclete, a cena, o erro) e diga o que o anúncio não explica. Uma linha seca por mecanismo, quando a ideia for um mecanismo: só o nome deixa o modelo inventar o que ele é.
- Fica para o vídeo, não citar: palavras-chave separadas por vírgula, com os outros conceitos da oferta. O `modelar.py` e o `ganchos.py` procuram cada palavra no corpo e no gancho e mandam cortar na mesma conversa. Use a forma curta que de fato apareceria no texto (o nome do outro mecanismo, a palavra técnica, o termo da outra metáfora).
- Nada de exemplo de frase, de gancho ou de CTA pronta: o modelo copia.
- Número, estudo, prazo e nome de pessoa só se forem reais e conferidos; o que faltar fica de fora (o acabamento marca com `[CONFIRMAR: ...]` o que aparecer sem estar na ficha).

## Exemplo genérico (nicho fictício, não copie as palavras)

Arquivo `fichas/postura-escritorio-ideias/cadeira.md`:

```
Público: pessoas de 30 a 55 anos que trabalham sentadas mais de 6 horas e sentem a lombar travar no fim do dia.
Expert: [NOME], fisioterapeuta.
Promessa: passar o dia de trabalho sem a lombar travar.
CTA específica: assistir à apresentação em vídeo do expert.
Ideia única do anúncio: o vilão é o jeito de levantar da cadeira, repetido dezenas de vezes por dia; o anúncio não diz qual é o jeito certo.
Fica para o vídeo, não citar: alongamento, músculo do quadril, respiração, travesseiro.
```

Cada outra ideia da mesma oferta (o músculo do quadril, a respiração) ganha o próprio arquivo, com esta aqui na lista "não citar".
