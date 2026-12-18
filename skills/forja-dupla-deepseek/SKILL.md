---
name: forja-dupla-deepseek
description: Use when the user wants a copy piece written by the DeepSeek model (via API) and directed by Claude, combining the writing skills already installed with the anti-slop validator. Triggers PT: escrever com o deepseek, rascunho no deepseek, usar o deepseek pra escrever, dupla deepseek claude, forja-dupla-deepseek, deepseek escreve, testar o deepseek na copy. Triggers EN: write with deepseek, deepseek drafts claude directs. Applies to any writing skill (forja-ads, forja-mini-vsl, forja-vsl, forja-oferta, master-hooks, copy-email, hooks-nativos). Claude does briefing, retrieval, dossier, form audit and revision; DeepSeek writes the draft in one API call.
---

# forja-dupla-deepseek

Irmã da `forja-dupla`. Mesmos papéis fixos, mesmo fluxo em 7 fases, mesma auditoria. Só troca o escritor: o DeepSeek escreve o rascunho pela API, o Claude dirige e audita. As skills de copy instaladas continuam sendo a fonte da verdade e nenhuma é alterada.

## Diferença de mecânica em relação ao Gemini

O `agy` é um agente: lê a skill e o dossiê sozinho. O DeepSeek aqui é **só um modelo**: recebe uma chamada de chat com tudo dentro (SKILL.md da skill de copy no system, dossiê e anexos no user) e devolve o texto. Consequências:

- O que não está no prompt não existe para ele. Doador de swipe, clichês do nicho, briefing: tudo entra pelo dossiê ou por `--anexo`.
- Não há custo fixo de ferramentas por chamada. Custa o que o prompt pesa, e o cache da API abate o SKILL.md repetido entre peças.
- Ele **pensa por padrão** (`reasoning_content`). O `max_tokens` cobre raciocínio e resposta juntos; com limite baixo a resposta vem vazia. Padrão 16000.

## Regras invioláveis

1. **Escritor padrão: `deepseek-v4-pro`** (decisão do usuário em 22/10/2026, junto com a forja tripla: é o DeepSeek-V4-Pro-0813, versão oficial de 13/08/2026; a API não aceita o nome com data). `deepseek-flash` (hoje V4.1-Flash, o apelido muda de versão sem aviso) só se o usuário pedir o mais barato. Ids atuais em `https://api.deepseek.com/models`.
2. **Nunca automatizar checagem de fatos.** Auditoria só de forma. Invenção vai em nota separada no fim da entrega.
3. **O DeepSeek nunca escreve em disco.** Devolve pelo stdout e o Claude grava.
4. **O DeepSeek não roda nada.** Não tem ferramenta nenhuma nesta chamada.
5. **Máximo duas rodadas de revisão.** Depois o Claude reescreve o trecho na mão.
6. **Uma chamada por entregável.**
7. **Retrieval é do Claude.** Escolhe os doadores e cola por `--anexo`.

## Fases

| Fase | O que faz |
|---|---|
| 1. Briefing | Lê o material ou entrevista o usuário. Fecha avatar, promessa, mecanismo, prova, restrições |
| 2. Retrieval | Escolhe doadores no swipe da skill de copy e trava a estrutura |
| 3. Dossiê | `DOSSIE-<peça>.md` na pasta do projeto. Ver [reference/dossie.md](reference/dossie.md) |
| 4. Escrita | `scripts/escreve.sh` chama a API com a skill, o dossiê e os anexos |
| 5. Auditoria | `scripts/auditar.sh`: Slop Score + scan de regras. Prioridades em [reference/auditoria.md](reference/auditoria.md) |
| 6. Revisão | Nova chamada com a correção específica em `--extra`, nunca "melhore". Máximo duas |
| 7. Entrega | Grava o .md final e a nota de invenções para conferência manual |

## Comandos

```bash
# escrever
bash scripts/escreve.sh --skill forja-ads --dossie bake-off-gemini/DOSSIE-1-oferta.md \
  --saida saida/anuncio-01.md --palavras "180 a 220" --formato "anúncio de feed, confissão de mãe"

# com doador do swipe colado no contexto
python3 ~/.claude/skills/swipe-builder/scripts/buscar_swipe.py abrir <CÓDIGO> > doador.md
bash scripts/escreve.sh --skill forja-ads --dossie DOSSIE.md --anexo doador.md

# auditar (sempre as N peças do MESMO autor juntas)
bash scripts/auditar.sh saida/anuncio-*.md
```

Opções: `--modelo deepseek-flash`, `--esforco high`, `--pensar off` (desliga o raciocínio), `--max-tokens`, `--timeout`, `--temperatura`, `--preco`, `--extra`.

## Chave da API

Ordem de busca: `DEEPSEEK_API_KEY` no ambiente, depois `~/.config/deepseek/.env` (padrão da casa para credenciais), depois a credencial que o DeepSeek Harness gravou em `~/.dsh/.credentials.yaml`.

## Auditoria, armadilha de medição e skills compatíveis

Iguais à `forja-dupla`: peça curta pede CTA repetida e voz de cliente; peça longa pede ritmo em primeiro lugar; sempre checar o vício do Claude de repetir a fórmula de oferta. Templating só é medido com N peças do mesmo autor na mesma chamada. Skills de texto puro rodam direto; as que publicam ou automatizam ficam com o Claude.

## Placar

Anúncio de 200 palavras, `copy-ads` (arquivada em 11/11/2026; hoje é a `forja-ads`), mesmos 3 dossiês, Slop Score médio (menor é melhor):

| escritor | média | por peça |
|---|---|---|
| **DeepSeek Flash** (15/09/2026) | **1,4** | 1,9 / 0,0 / 2,4 |
| Gemini 3.1 Pro | 7,1 | 5,5 / 4,7 / 11,0 |
| Claude Opus 5 | 32,4 | |
| Gemini 3.8 Flash | 41,9 | |

Mini-VSL de 1000 palavras, `forja-mini-vsl` com `dna-card.md` por `--anexo`, mesmos 3 dossiês (15/09/2026):

| escritor | média | por peça | onde perde |
|---|---|---|---|
| Gemini 3.1 Pro | **23,7** | 25,5 / 8,4 / 37,1 | ritmo (metrônomo de 12 frases) |
| DeepSeek Flash | 32,6 | 30,0 / 37,8 / 30,0 | templating 100 nas três (63% de esqueleto reusado entre duas ofertas) |
| Claude Opus 5 | 34,7 | | |

Em peça longa o Flash **perde para o Gemini** e empata com o Claude. Os dois erram em eixos opostos: o Gemini tem ritmo de metrônomo (conserta linha a linha), o Flash recicla a abertura e o fecho entre peças ("fica comigo até o fim", "acabou de responder o teste", "eu quero te entregar hoje"), o que exige reescrever bloco. Contramedida antes de escrever: dar a cada peça um doador diferente por `--anexo` e proibir no `--extra` os esqueletos já usados. Em peça longa o raciocínio passa de 10k tokens: `--max-tokens` padrão 32000; com 16000 a resposta vem cortada ou vazia.

Peças do teste no corpus local do autor, nao incluso no repo. Custo por peça curta: ~4k tokens de entrada (cache abate ~3k a partir da segunda) e ~3k de saída, dos quais ~85% é raciocínio. 13 a 16 s por chamada.

**Onde o DeepSeek escorrega (conferência manual):** inventa prova com aparência de citação (estatística "segundo a Revista Brasileira de Epidemiologia", "3 dos 4 métodos", "36 horas de queima"), cria escassez ("só até amanhã à noite") e, em nicho técnico, resvala para voz de especialista. A forma é limpa; a checagem de fatos é do usuário, como sempre.
