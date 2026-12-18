# Teste (lote real, medido)

A skill gerada é testada nos escritores e no modo em que vai ser usada: um lote pequeno pela forja-tripla, medido por script. Teste escrito "de cabeça" pelo mesmo modelo que fez a skill não prova nada.

## Montagem

1. **Dossiê seco** de uma oferta real (fatos em tópicos, sem frase pronta).
2. **6 a 8 briefs**, variando mecânica e tamanho, com o escritor em rodízio (Sonnet, DeepSeek, GPT). Se a skill usa doador, um doador por brief, o mesmo nos dois braços.
3. **Braço A (antes):** a skill de antes, ou, numa skill nova, só o dossiê e os briefs com uma instrução mínima ("escreva a peça em PT-BR seguindo o brief").
4. **Braço B (depois):** a skill gerada. O DeepSeek e o GPT recebem o `ESCRITOR.md` pelos scripts da tripla; o Sonnet segue a skill num subagente.

Pastas e scripts: os da forja-tripla (`rodar.sh`, `rodar_todos.sh`), com `SKILL=<nome-da-skill>` no `config.sh`.

## Medidas (iguais nos dois braços)

| Medida | Como |
|---|---|
| Violações de forma | `python3 ~/.claude/skills/forja-skill/dna/scan_forma.py <pasta> --local <skill>/forma.local.json` |
| Repetição no lote | mesmo comando com `--lote --nomes "<nomes próprios>"` |
| Cópia de frase do dossiê | sequências de 5 palavras iguais às do dossiê (o `medir.py` do bake-off de 11/11/2026 faz isso) |
| Slop Score | `python3 ~/.claude/skills/forja-ads/scripts/slop_copy.py score <arquivos com nomes únicos> --nao-salvar` |
| Leitura do usuário | as peças lado a lado, num .md |

O eixo de templating do Slop Score satura num lote do mesmo dossiê; use a repetição do scan e a cópia do dossiê para comparar peças.

## Critério

- Zero violação de forma no braço B.
- Repetição no braço B abaixo do teto do lote.
- Cópia do dossiê e repetição menores que no braço A.
- O usuário prefere o braço B na leitura.

Falhou: conserte a skill (em geral, um exemplo ou uma lista que virou clone) e rode o braço B de novo. Registre o que apareceu em `vicios-observados.md`.

## Saída

Um `COMPARATIVO.md` na pasta do teste: o que mudou, a tabela de medidas, o que melhorou, o que piorou e o que ajustar.
