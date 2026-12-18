---
name: storytelling-conteudo
description: "Use when the user wants organic content with storytelling for Instagram: a carousel, caption, short Reels script or stories sequence, built on the Amanda and Rico (Storytale) 6-step method. Triggers PT: conteúdo com storytelling, criar carrossel, legenda com storytelling, roteiro de reels com história, sequência de stories, ideias de tema, plano de conteúdo, conteúdo que para a rolagem, storytelling-conteudo. Triggers EN: storytelling content, storytelling carousel, content plan, scroll-stopping content."
user-invocable: true
---

# storytelling-conteudo

Carrossel, legenda, Reels curto ou stories no método de 6 passos do curso da Amanda e do Rico. Cada peça nasce de um sentimento escolhido antes do texto e fecha numa mensagem só. A estrutura vem de um template do curso; o gancho, de um doador real do swipe de orgânicos.

## Onde está cada coisa

- Regras da casa: `~/.claude/skills/forja-skill/dna/regras.md` (central). Leia antes de escrever.
- `forma.local.json`: o que este formato bloqueia a mais (negrito, dinheiro, escassez, contraste do curso).
- `ESCRITOR.md`: cartão dos escritores em lote (DeepSeek, GPT, Sonnet).
- `reference/`: uma referência por etapa (tabela abaixo), mais [estudo-de-caso](reference/estudo-de-caso.md) e [nichos](reference/nichos.md).
- Templates (101): `python3 scripts/template.py T029` (só a estrutura) ou `--lista educativo`. Nunca abra os arquivos inteiros.
- Doadores de gancho: `python3 scripts/doador_org.py --nicho X` (código ORG).

## Dois jeitos de rodar

- **Interativo:** pergunte só o que faltar do intake; confirme o Plano uma vez se mudar mensagem ou ângulo.
- **Lote** (forja-tripla): não pergunte nada; um brief por peça, com template e doador diferentes ([lote](reference/lote.md)). Suposições numa lista curta no fim.

## Fluxo

| Etapa | Referência | O que faz |
|---|---|---|
| 1. Intake | [intake](reference/intake.md), [sentimentos-e-tipos](reference/sentimentos-e-tipos.md) | As 5 entradas |
| 2. Tema | [tema](reference/tema.md) | 4 fontes de tema |
| 3. Plano | [plano](reference/plano.md), [templates](reference/templates.md) | Mensagem, ângulo, template |
| 4. Craft | [craft](reference/craft.md) | A peça no formato pedido |
| 5. Design | [carrossel-design](reference/carrossel-design.md) | Pacote T1 a T6 e layout (só carrossel) |
| 6. Gancho | [hook](reference/hook.md) | Modelado de um doador ORG |
| Audit | [audit](reference/audit.md) | Scan central por script + juízos do diretor |
| Critique | [critique](reference/critique.md) | Nota de 0 a 40 |
| Polish | [polish](reference/polish.md) | Lapidação e novo scan |
| Análise | [analise](reference/analise.md) | Passos 5 e 6, depois de publicar |

## Saída

```
Modo · sentimento/tipo · template T### · doador ORG-### · Scan: OK · Critique: X/40

PLANO DE CONTEÚDO
[A PEÇA, limpa: slides, legenda, roteiro ou stories]
INDICAÇÃO DE DESIGN (carrossel) · próximo passo: instagram-carousel
CHECKLIST DE ANÁLISE
NOTA DE CHECAGEM
Pendências: marcadores a preencher, suposições do modo lote
```

## Princípios

- Fato, nome e número vêm do usuário ou viram marcador; saúde e ciência vão para a nota de checagem.
- O escritor recebe a estrutura do template, nunca o exemplo do curso, porque exemplo vira clone.
- O gancho copia a forma do doador e troca todo o conteúdo.
