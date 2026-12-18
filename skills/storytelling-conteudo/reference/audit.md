# Audit

## 1. Scan por script

Grave a peça em arquivo (só a peça, sem o Plano) e rode:

```
python3 ~/.claude/skills/forja-skill/dna/scan_forma.py <arquivo.md|pasta> --local ~/.claude/skills/storytelling-conteudo/forma.local.json [--lote] [--nomes "nomes próprios do dossiê"]
```

O scan aplica os padrões da DNA central (`forja-skill/dna/forma.json`) mais o que o `forma.local.json` desta skill bloqueia: negrito, dinheiro, escassez, o contraste do curso ("Muitos acham que", "Na prática,") e verbo de venda. Em lote, `--lote` aponta abertura, convite final e sequências de 4 palavras repetidas acima do teto.

Conserte cada linha marcada e rode de novo até sair OK. O veredito é o código de saída do script, não a leitura.

## 2. Juízos que o script não faz

Leia a peça e passe pela lista de `~/.claude/skills/forja-skill/dna/juizo.md`. Mais os juízos deste formato:

1. **Sentimento e mensagem.** A peça provoca o sentimento do Plano e fecha numa mensagem só? Duas ideias competindo: corte uma.
2. **Gancho modelado.** A capa ou a primeira linha tem a forma do doador ORG do Plano (sintaxe, ritmo, tamanho) e conteúdo inteiramente da marca? Gancho que copiou palavras do doador traduzidas, ou que ignorou o doador, volta para [hook.md](hook.md).
3. **Template sem clone.** Nenhuma frase do exemplo do curso sobreviveu com o nicho trocado. Confira com `python3 scripts/template.py T### --com-exemplo`.
4. **Fatos.** Caso, nome, idade ou número que o usuário não deu e não está como marcador. Promessa de resultado. Frase que serviria a qualquer assunto se trocasse o substantivo. Na cena em "eu" de quem fala, todo detalhe (o que fez, viu, sentiu, quanto tempo levou) precisa estar no dossiê; o que não estiver vira [CENA_REAL]. No teste de 20/11/2026 o escritor inventou objeto, gesto e meses de estudo na biografia da porta-voz.
5. **Formato.** Slides, palavras ou stories dentro do limite de [craft.md](craft.md); o carrossel traz a indicação de design.
6. **Fidelidade ao método.** Sentimento e tipo declarados, ângulo cumprido pelo corpo, fluxo título, corpo e final, Plano preenchido e checklist de análise entregue.

Para cada problema, cite o trecho. Veredito numa linha: `Scan: OK · Juízo: OK` ou o que falta.

## 3. Nota de checagem (quando houver)

Afirmação de saúde, ciência ou mercado não se corrige sozinha: vai num bloco separado, no fim da entrega.

```
NOTA DE CHECAGEM (o usuário confere; a skill não corrigiu o texto)
- [afirmação], slide/linha [n]: [por que precisa de fonte]
```

## 4. Ao fechar um lote

O que a revisão pegou e o scan não pegava entra em `~/.claude/skills/forja-skill/dna/vicios-observados.md`.
