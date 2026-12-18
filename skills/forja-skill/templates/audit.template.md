# Audit

<!-- Template da forja-skill. Troque {{nome-da-skill}} e os juízos do formato. Apague este comentário. -->

## 1. Scan por script

```
python3 ~/.claude/skills/forja-skill/dna/scan_forma.py <arquivo.md|pasta> --local ~/.claude/skills/{{nome-da-skill}}/forma.local.json [--lote] [--nomes "nomes próprios do dossiê"]
```

O scan aplica os padrões da DNA central (`forja-skill/dna/forma.json`) mais o que o `forma.local.json` desta skill liga. Em lote, `--lote` aponta abertura, comando final e sequências de 4 palavras repetidas acima do teto.

Conserte cada linha marcada e rode de novo até sair OK. Não declare aprovado sem rodar: o veredito é o código de saída do script.

## 2. Juízos que o script não faz

Leia a peça e passe pela lista de `~/.claude/skills/forja-skill/dna/juizo.md`. Mais os juízos deste formato:

1. {{juízo específico do formato}}
2. {{juízo específico do formato}}
3. {{juízo específico do formato}}

Para cada problema, cite o trecho. Veredito numa linha: `Scan: OK · Juízo: OK` ou o que falta.

## 3. Ao fechar um lote

O que a revisão pegou e o scan não pegava entra em `~/.claude/skills/forja-skill/dna/vicios-observados.md`.
