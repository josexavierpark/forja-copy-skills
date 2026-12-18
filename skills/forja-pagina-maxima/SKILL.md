---
name: forja-pagina-maxima
description: "Use when the user wants to build a low-ticket sales page in the 14-block method, or to publish one as a live page with its own URL. Triggers PT: criar página de vendas, página de vendas low ticket, página de 14 blocos, montar landing de low ticket, publicar página de vendas, subir página no ar, página máxima, escada de planos, dois planos na página, plano essencial e premium, reviver oferta que parou de vender, já tenho a copy quero só o design, desenhar minha copy, diagramar copy de página de vendas, transformar copy em página, forja-pagina-maxima. Triggers EN: low ticket sales page, 14-block sales page, build a sales page, publish a landing page, two-tier pricing page, add a premium plan, design my existing sales copy, turn finished copy into a designed page. Also when the user already has a VSL, a quiz or an old page and wants it turned into a sales page."
user-invocable: true
---

# forja-pagina-maxima

Escreve, desenha e publica uma página de vendas de low ticket na estrutura fixa de 14 blocos.

O método diz que low ticket ignora coisa bonita: o design existe para vender hoje. Continua valendo, e **a ordem dos 14 blocos é contrato**. A skill acrescenta o acabamento, porque a mesma estrutura com cara de template vende menos.

## Restrições absolutas (DNA, invioláveis)

Carregue [dna/dna-card.md](dna/dna-card.md) em toda invocação (`dna=loaded`). Tier-1: zero em-dash, zero "Não é X, é Y", zero palavra-vício, zero CTA fraca, zero Title Case em PT-BR.

Cinco desta peça:

1. **Checkout só a partir do bloco 9.** Antes da ancoragem, nenhum link de pagamento. Âncora interna para a oferta é permitida quando usuário liga a variante.
2. **Zero frase de rótulo.** "Provas reais", "A virada", "O que você recebe" anunciam o bloco em vez de vender.
3. **Nunca gerar o expert por IA, nunca processar print de depoimento por IA** ([imagens.md](reference/imagens.md)).
4. **Nenhum nome de autor de método** na página nem no material.
5. **Variante nenhuma entra sem o usuário escolher.** As duas perguntas obrigatórias da fase 1 são feitas sempre, inclusive quando o briefing veio completo. Sem resposta, vale o método puro.

Apoio: [theory/](theory/), [swipe/](swipe/), [scripts/](scripts/), [templates/](templates/). Opções: [escada-de-planos.md](theory/escada-de-planos.md) e [variantes-de-estrutura.md](theory/variantes-de-estrutura.md).

## Gates de preflight

```
PAGINAMAXIMA_PREFLIGHT: brief=pass dna=loaded config=respondido estrutura=mapeada doador=escolhido checkout=bloco9 rotulos=zero imagens=integras audit=pending
```

`audit=pass` libera empacotar, que aborta sozinho se sobrar marcador de pendência.

No modo só design, `rotulos=zero` vira `rotulos=observado` e a fase 3 não roda. Todo o resto do preflight continua igual, o piso 8 do design incluído.

## Workflow (10 fases)

| # | Fase | Referência |
|---|---|---|
| 1 | Intake e mapa dos blocos | [intake.md](reference/intake.md) |
| 2 | Retrieval do doador | [retrieval.md](reference/retrieval.md) |
| 3 | Craft, bloco a bloco | [craft.md](reference/craft.md) |
| 4 | Direção de design | [design.md](reference/design.md) |
| 5 | Imagens e bundle | [imagens.md](reference/imagens.md) |
| 6 | Critique | [critique.md](reference/critique.md) |
| 7 | Audit | [audit.md](reference/audit.md) |
| 8 | Polish | [polish.md](reference/polish.md) |
| 9 | Empacotar | [empacotar.md](reference/empacotar.md) |
| 10 | Publicar e verificar | [publicar.md](reference/publicar.md) |

Ordem fixa. A 4 vem depois da 3 de propósito: design que nasce antes da copy manda na copy.

A fase 4 roda três ferramentas de fora, e nenhuma substitui a outra: a skill **frontend-design** dá gosto e ponto de vista, a skill **ui-ux-pro-max** dá paleta, par de fonte e regra de UX, e o **checklist dos $10k** ([checklist-10k.md](reference/checklist-10k.md), dentro da própria skill) dá o piso, com nota por seção e refação abaixo de 8. A fase 7 confere a nota de novo, na página final. [design.md](reference/design.md)

O `CONFIG` que sai da fase 1 atravessa as fases 3, 4, 6 e 7. Ele guarda o que o usuário escolheu sobre preço e sobre estrutura, e é a única autoridade sobre qual variante está ligada.

## As duas perguntas que a skill sempre faz

Na fase 1, sem exceção, e as duas com o método puro como padrão:

1. **Modelo de preço:** plano único, ou escada de dois planos com o premium levando os bônus. [escada-de-planos.md](theory/escada-de-planos.md)
2. **Variantes de estrutura:** bloco 3 como mitos, garantia como bloco próprio, botão na dobra, barra fixa de mobile, depoimento com horário. Múltipla escolha, e "nenhuma" é resposta válida. [variantes-de-estrutura.md](theory/variantes-de-estrutura.md)

A skill recomenda com base na oferta e diz quando desaconselha. Quem decide é o usuário.

## Como invocar

- **Sem argumento:** 6 ações: página nova, desenhar uma copy que o usuário já tem, converter VSL ou quiz, auditar pronta, publicar escrita, transformar página de plano único em escada de dois planos.
- **Com briefing:** valide o intake e pule para a fase 2, **depois de fazer as duas perguntas**. Briefing completo não responde por elas: escada e variantes são decisão do usuário, não dedução da oferta.
- **Parciais:** "só a copy", "só empacotar", "só publicar", "auditar [path]".
- **Copy pronta, só o design:** caminho próprio, com o intake invertido e o critique sem piso. [so-design.md](reference/so-design.md)
- **Só a escada:** numa página já escrita, refaz os blocos 6, 8, 9 e 12 e a dobra, sem tocar no resto. É o caso de reviver oferta que parou de vender.

## Calibração de voz

| Ruim | Bom |
|---|---|
| `A virada` (título de bloco) | `Na terceira noite, o berço deixa de ser briga` |
| `Transforme suas noites` | `Quero começar hoje à noite` |
| `Muitas mães relatam melhora` | `Print da Camila às 4h47: "dormiu 40 minutos"` |
| `Prints reais enviados por mães` | (nada: o print fala sozinho) |

## Formato de saída

O HTML único, a pasta `img/` em WebP, o `.zip` e os metadados: brief, doador, nota do critique, audit, URL publicada.

## Princípios operacionais

- Aplique a DNA também nas suas mensagens: sem em-dash, PT-BR acentuado, sem clichê de IA.
- Preço é variável de teste. A âncora ancora, não engana.
- Nunca invente depoimento, número ou credencial. Peça ao usuário ou tire o bloco.
- Pergunte as duas da fase 1 antes de escrever qualquer linha, e não deduza a resposta do briefing.
- Sob escada, o plano de entrada cumpre a promessa da dobra sozinho. Se não cumpre, avise e recomende plano único.
- Se a prova social não é daquela oferta, mude o título para uma afirmação verdadeira.
