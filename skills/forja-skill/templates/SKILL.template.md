---
name: {{nome-da-skill}}
description: "Use when the user wants to {{o que a pessoa quer, em uma frase, sem descrever o fluxo}}. Triggers PT: {{gatilhos em português, separados por vírgula}}, {{nome-da-skill}}. Triggers EN: {{gatilhos em inglês}}."
user-invocable: true
---

<!-- Template da forja-skill. Regras: até 500 palavras neste arquivo; o detalhe vai para reference/; frases declarativas com o motivo ao lado, sem caixa alta nem ameaça; nenhum exemplo de frase do nicho da skill (se precisar ilustrar, outro nicho e "não copie"). Apague este comentário. -->

# {{nome-da-skill}}

{{O que a skill entrega, para onde a peça leva e o princípio dela, em 2 a 4 linhas.}}

## Onde está cada coisa

- Regras da casa: `~/.claude/skills/forja-skill/dna/regras.md` (central, vale para todas as skills de copy). Leia antes de escrever.
- `forma.local.json`: o que a DNA central liga ou acrescenta para este formato.
- `ESCRITOR.md`: o cartão que um modelo externo (DeepSeek, GPT, Sonnet em lote) recebe no lugar deste arquivo.
- `reference/`: {{lista curta das referências e para que serve cada uma}}.
{{- Banco de exemplos ou swipe, se houver: como buscar, nunca abrir inteiro.}}

## Dois jeitos de rodar

- **Interativo** (o usuário está conversando): com brief completo, produz direto. Sem brief, roda a entrevista ([reference/intake.md](reference/intake.md)) e confirma o brief uma vez.
- **Lote** (forja-tripla, forja-dupla, subagente): não pergunta nada. Suposições vão numa lista curta no fim, fora da peça.

## Fluxo

| Etapa | Referência | O que faz |
|---|---|---|
{{| 1. ... | [reference/....md](reference/....md) | ... |}}
| Audit | [reference/audit.md](reference/audit.md) | scan central por script + juízos do diretor |
| Critique | [reference/critique.md](reference/critique.md) | régua da peça, com trecho citado |
| Polish | [reference/polish.md](reference/polish.md) | lapidação; termina rodando o scan de novo |

## Saída

```
{{linha curta de metadados: modo, fonte, scan, critique}}

[A PEÇA, limpa]

Pendências: [marcadores a preencher, suposições do modo lote]
```
