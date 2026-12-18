# Exemplos de referência

A skill-padrão-ouro de copy é a **forja-ads**:

```
~/.claude/skills/forja-ads/
```

Ela absorveu a copy-ads em 11/11/2026, depois de um bake-off com teste antes e depois. Quando precisar de um modelo concreto de skill de copy, leia a forja-ads. Ela tem:

- Roteador de modos fino (`reference/modos.md`), com modo interativo e modo lote
- Núcleo único de regras (`core/regras.md`) e a parte mecânica delas em dados (`core/forma.json`) verificada por script (`core/scan_forma.py`)
- Cartão do escritor (`ESCRITOR.md`): o que um modelo externo recebe no lugar do SKILL.md
- Retrieval no swipe vivo por script, com doador por peça
- Critique de régua única, audit por script + 3 juízos, polish que termina rodando o scan

**Lições do bake-off que toda skill nova herda:**

- Frase de exemplo que chega ao escritor vira clone no lote: a regra descreve o tipo do que se quer, sem dar a frase. Se precisar ilustrar, use outro nicho e marque "não copie".
- Dossiê de lote em tópicos secos, sem frase pronta.
- Uma regra mora em um lugar só; as referências apontam para ele.
- Exemplos BOM precisam passar no próprio scan da skill.

Para um exemplo de skill de ingestão (não de geração), veja a **swipe-builder**, que mostra o padrão aplicado a uma skill que só cataloga.
