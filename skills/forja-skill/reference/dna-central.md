# DNA central: como as skills usam

Até 11/11/2026 cada skill gerada levava uma cópia de 223 KB da DNA (dna-card, disguise e ai-tells). As cópias ficavam velhas, uma foi editada à mão e nenhuma chegava aos escritores externos. Agora a DNA mora só em `~/.claude/skills/forja-skill/dna/`, e as skills apontam para ela.

## O que a skill gerada tem

```
nome-da-skill/
├── SKILL.md            aponta para dna/regras.md central
├── ESCRITOR.md         cartão do escritor externo (resume as regras que valem para o formato)
├── forma.local.json    liga os opcionais do formato e acrescenta padrões só da skill
└── reference/
    ├── audit.md        roda o scan central com --local; juízos do dna/juizo.md
    └── ...
```

Nada de pasta `dna/` dentro da skill.

## Quem lê o quê

| Quem | Lê | Quando |
|---|---|---|
| Claude conversando ou dirigindo | `dna/regras.md` | antes de escrever |
| Escritor externo (DeepSeek, GPT, Sonnet em lote) | `ESCRITOR.md` da skill | sempre; escreve.py e escreve-gpt.sh mandam este arquivo |
| Audit | `dna/scan_forma.py` com o `forma.local.json` da skill | depois de escrever e depois do polish |
| Diretor | `dna/juizo.md` | no audit e na revisão do lote |
| Diretor ao fechar lote | `dna/vicios-observados.md` | acrescenta o que a revisão pegou |

## Quando uma regra muda

1. Edite `dna/regras.md` e, se for mecânica, `dna/forma.json` (sobe a `versao`).
2. Rode `python3 dna/scan_forma.py` num lote recente para ver se a regra nova acusa o que devia e nada a mais.
3. Se a regra muda o que o escritor precisa saber, atualize os `ESCRITOR.md` das skills que ela afeta. Esse é o único ponto que ainda exige passar skill por skill.

## Exportar (repositório, servidor de automação)

Fora do Mac a forja-skill pode não estar instalada. Na cópia que vai sair, rode:

```bash
bash ~/.claude/skills/forja-skill/scripts/empacotar_dna.sh <pasta-da-cópia> [caminho-da-dna-no-destino]
```

O script copia a DNA para `<cópia>/dna-central/` com um arquivo `VERSAO` e troca os caminhos. Ele se recusa a rodar na skill instalada.

## Skills antigas

As skills geradas antes de 11/11/2026 (copy-email, fala-simples, forja-mini-vsl, forja-quiz-nhb, forja-pesquisa, forja-pagina-maxima) ainda têm a cópia antiga em `dna/`. Elas migram uma por vez, pelo modo padronização: trocar `dna/` por `forma.local.json` e apontar audit e SKILL.md para a DNA central, criar o `ESCRITOR.md` e testar.
