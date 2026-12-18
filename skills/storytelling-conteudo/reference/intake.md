# Intake (passos 1 e 2: objetivo e tipo)

Fecha o `INTAKE` antes de qualquer tema ou texto. Entrada mínima: 5 itens. Se o usuário já mandou algum, não pergunte de novo.

## As 5 perguntas

Faça todas numa mensagem só, com opções numeradas para responder rápido.

1. **Marca e nicho.** Quem fala e sobre o quê (uma linha). Há tom de voz definido? Há frase de assinatura (power line)?
2. **Público.** Quem é a pessoa, em uma frase concreta (ex: mãe de bebê de 0 a 3 anos que acorda 4 vezes por noite).
3. **Sentimento.** Como ela deve se sentir ao terminar?
   1. Inspiração. 2. Aprendizado. 3. Alegria. 4. Percepção. 5. Pertencimento. 6. Admiração. 7. Não sei, sugira.
4. **Tema.** 1. Tenho um tema. 2. Quero ideias pelas 4 fontes do curso (ver [tema.md](tema.md)).
5. **Formato.** 1. Carrossel. 2. Legenda. 3. Roteiro de Reels curto. 4. Sequência de stories. 5. Carrossel mais legenda.

Pergunta extra, só para carrossel: a marca já tem identidade visual (cores e fontes)? Se sim, a skill adapta o pacote; se não, indica um dos 6 de [carrossel-design.md](carrossel-design.md).

## Regras do intake

- Sentimento 7 ("sugira"): proponha 2 opções com a razão de cada (critério em [sentimentos-e-tipos.md](sentimentos-e-tipos.md)) e siga com a primeira se o usuário não responder.
- Nicho novo: leia [nichos.md](nichos.md) para ver se há calibração pronta (sono infantil, curso de tecnologia, infoprodutos).
- Prova e dado: pergunte se existe caso real (nome, situação, número). Sem caso, a peça usa a vivência do próprio criador (ver [plano.md](plano.md)) ou placeholder explícito.
- Pressa ("faz rápido"): o intake continua. Reduza a uma mensagem de 5 linhas, nunca pule.

## Saída

```
INTAKE
Marca/nicho: [...]
Público: [pessoa concreta]
Sentimento: [um dos 6]  →  Tipo: [tipo correspondente]
Tema: [definido | pedir ideias]
Formato: [...]
Identidade visual: [existe | indicar pacote | n/a]
Prova disponível: [caso real | nenhuma]
```

Declare `intake=pass` no preflight só com os 5 itens preenchidos e confirmados pelo usuário.
