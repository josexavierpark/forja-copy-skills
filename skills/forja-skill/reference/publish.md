# Publish (verificar e instalar)

Roda depois do teste. As skills de copy ficam em `~/.claude/skills/<nome-da-skill>/` e são detectadas sozinhas.

## 1. Verificação por script

```bash
python3 ~/.claude/skills/forja-skill/scripts/verificar_skill.py ~/.claude/skills/<nome-da-skill>
```

Ele confere:
- SKILL.md até 500 palavras (aviso até 650, falha acima);
- `ESCRITOR.md` presente, curto e sem links;
- `forma.local.json` válido, ligando só opcionais que existem na DNA central;
- links relativos que resolvem;
- todo exemplo marcado como BOM, GOOD ou Certo passa no scan central;
- nenhum caminho pessoal (pasta do usuário, SSD);
- ênfase em caixa alta acumulada;
- cópia antiga da DNA (`dna/ai-tells.md`) ainda dentro da skill.

Falha no script, não publica: conserte e rode de novo.

## 2. Frontmatter

`name` igual ao nome da pasta, `description` só com gatilhos (PT e EN), `user-invocable: true`.

## 3. Relatório

```
SKILL PUBLICADA: <nome>
Local: ~/.claude/skills/<nome>/
Peça: <tipo de copy>
DNA: central (forja-skill/dna, versão <versao do forma.json>)
Verificação: <falhas 0, avisos N>
Teste: <resumo do COMPARATIVO.md>
Invocar com: /<nome>
```

## 4. Exportar

Para levar a skill para outra máquina, para o repositório ou para os servidor de automação, copie a pasta e, na cópia, rode `scripts/empacotar_dna.sh` ([dna-central.md](dna-central.md), seção Exportar). Depois, se for para o repositório, o saneamento de sempre (`skill-para-exportar/sanear.py`) e o `git grep` de conferência.
