---
name: forja-skill
description: "Use when the user wants to create, scaffold, generate, standardize, or rebuild a copywriting skill (not the copy itself, the skill that writes copy). Triggers in Portuguese: criar skill de copy, gerar nova skill, montar skill de anúncio/VSL/e-mail/sales page, fazer uma skill que escreve copy, forja-skill, padronizar minha skill de copy. Triggers in English: create a copy skill, build a copywriting skill, scaffold a new skill, generate a skill that writes copy, standardize a copy skill."
user-invocable: true
---

# forja-skill

Meta-skill que cria skills de copy (não escreve copy). Desde 11/11/2026 ela guarda a **DNA central** de todas as skills de copy, e as skills geradas apontam para ela em vez de copiá-la.

## Quando não usar

- Para escrever a peça: use a skill final (forja-ads, master-hooks, hooks-nativos).
- Para skill que não é de copy: use a writing-skills.
- Para anúncio cold: a forja-ads já cobre; ofereça clonar o padrão dela.

## A DNA central (`dna/`)

- [regras.md](dna/regras.md): as regras da casa, com o motivo de cada uma.
- [forma.json](dna/forma.json) + [scan_forma.py](dna/scan_forma.py): a parte mecânica, verificada por script, em três níveis (bloqueia, conta por densidade, opcionais por formato).
- [juizo.md](dna/juizo.md): o que exige leitura; é do diretor.
- [vicios-observados.md](dna/vicios-observados.md): registro vivo do que a revisão pega nos escritores atuais.

A pesquisa que deu origem a isso (o ai-tells e o disguise completos) fica em `(corpus local do autor, nao incluso no repo)`, para consulta. Ela não entra em skill nenhuma. Como as skills usam a DNA: [reference/dna-central.md](reference/dna-central.md).

## Fluxo

| Etapa | Referência | O que faz |
|---|---|---|
| 1. Intake | [intake.md](reference/intake.md) | Entrevista e `SKILL_BRIEF`. Pausa para confirmar |
| 2. Destilar fontes | [destilar.md](reference/destilar.md) | Se há documentos, extrai o método. Senão, pula |
| 3. Blueprint | [blueprint.md](reference/blueprint.md) | A forma que toda skill gerada tem |
| 4. Scaffold | [templates/](templates/) | Escreve os arquivos a partir dos templates. Pausa para confirmar |
| 5. Authoring pass | [authoring-rules.md](reference/authoring-rules.md) | description, tamanho, linguagem, exemplos |
| 6. Teste | [test-harness.md](reference/test-harness.md) | Lote real pelos escritores da tripla, medido |
| 7. Publish | [publish.md](reference/publish.md) | `scripts/verificar_skill.py` e instalação |

## Como invocar

- **Sem argumento:** ofereça criar do zero, padronizar uma skill existente ou testar uma skill.
- **Com caminho de uma skill:** modo padronização. Compare com o blueprint, mostre o plano de migração (inclusive trocar a cópia antiga `dna/` pela DNA central) e confirme antes de mexer.
- **Parciais:** "só intake", "padronizar [caminho]", "verificar [caminho]", "testar [caminho]".

## Princípios

- A forja-skill segue a DNA nas próprias mensagens: sem travessão, sem clichê de IA, PT-BR acentuado.
- Skill gerada descreve o tipo do que quer e não dá frase para copiar: exemplo que chega ao escritor vira clone no lote.
- O teste mede a skill nos escritores e no modo em que ela é usada; o resultado vem de script, não de autoavaliação.
- Nunca invente swipe ou prova: aponte para o banco ([swipe-builder](../swipe-builder/)) ou peça ao usuário.
