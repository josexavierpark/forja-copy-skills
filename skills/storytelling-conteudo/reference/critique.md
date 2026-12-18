# Critique (scoring da peça)

Avalia a peça contra 10 heurísticas, 0 a 4 cada, total 0 a 40. É tabela com nota e justificativa de uma linha, não opinião solta. Os juízos de fluidez e de reflexo de IA estão em `~/.claude/skills/forja-skill/dna/juizo.md`.

## As 10 heurísticas

| # | Heurística | 0 | 4 |
|---|---|---|---|
| 1 | Sentimento entregue | Peça informa e não provoca o sentimento do Plano | Uma pessoa concreta do intake sentiria exatamente o objetivo |
| 2 | Mensagem única | Duas ou mais ideias competem | Uma mensagem, e ela fecha a peça |
| 3 | Título e ângulo | Rótulo genérico ("Dicas de sono") | Cena ou palavra inesperada, com promessa que o corpo cumpre |
| 4 | Corpo com cena real | Abstração e lista de conselhos | 3 elementos vistos, ouvidos ou tocados, ligados à mensagem |
| 5 | Final marcante | Resumo que repete o corpo | Frase curta que a pessoa repetiria, ou a frase de assinatura |
| 6 | Fluidez | Bloco acadêmico, conectores formais | Linha única, conectores de fala, ritmo de quem conta |
| 7 | Especificidade | "Muitas mães", "um bebê" | Objeto, hora, nome ou número reais (ou placeholder explícito) |
| 8 | Protagonismo do leitor | A marca fala de si | A pessoa se reconhece na primeira linha |
| 9 | Adequação ao formato | Estoura limite de slides, palavras ou stories | Respeita [craft.md](craft.md) e traz o layout do pacote |
| 10 | Zero reflexos de IA | Scan com falhas ou 3+ juízos do juizo.md | Scan OK e nenhum juízo |

## Procedimento

1. Leia a peça como a pessoa do intake, no celular.
2. Pontue cada heurística com uma linha de justificativa.
3. Some e leia a banda.

| Score | Banda | Ação |
|---|---|---|
| 35 a 40 | Excepcional | Liberar |
| 28 a 34 | Pronta | Liberar com 1 ou 2 melhorias |
| 20 a 27 | OK | Reescrever as heurísticas abaixo de 3 antes de liberar |
| menos de 20 | Crítica | Voltar ao Plano (mensagem e ângulo) |

## Red flags por persona

- **Pessoa do público no sofá:** parou na primeira linha? Sentiu o que o Plano promete?
- **Cética:** há promessa sem âncora? Cena parece montada?
- **Primeira vez no perfil:** entende de quem é e o que fazer depois?
- **Mobile em movimento:** o slide 1 e a primeira linha seguram sozinhos?

## Saída

```
CRITIQUE (X/40)
1 Sentimento: n/4, [justificativa]
... (10 linhas)
Banda: [...]
Red flags: [...]
3 melhorias prioritárias: [...]
```

Não infle a nota. Peça real tira de 28 a 32. Justifique cada nota.
