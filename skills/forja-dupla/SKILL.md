---
name: forja-dupla
description: Use when the user wants a copy piece written by the Gemini model and directed by Claude, combining the writing skills already installed with the anti-slop validator. Triggers PT: escrever com o gemini, rascunho no gemini, usar o gemini pra escrever, dupla gemini claude, forja-dupla, delegar a escrita, escrever com agy. Triggers EN: write with gemini, gemini drafts claude directs, delegate the drafting. Applies to any writing skill (forja-ads, forja-mini-vsl, forja-vsl, forja-oferta, master-hooks, copy-email, hooks-nativos). Claude does briefing, retrieval, dossier, form audit and revision; Gemini 3.1 Pro writes the draft.
---

# forja-dupla

Dois modelos com papéis fixos. O Gemini 3.1 Pro escreve o rascunho, o Claude dirige e audita. As skills de copy já instaladas continuam sendo a fonte da verdade sobre como escrever, e nenhuma delas é alterada.

A escolha do escritor não é preferência. Ela veio de um bake-off de 15 peças medido pelo validador de `anti-slop/`, documentado no corpus local do autor, nao incluso no repo.

## Por que o Gemini escreve

| formato | Gemini 3.1 Pro | Claude Opus 5 | Gemini 3.8 Flash |
|---|---|---|---|
| anúncio (200 palavras) | **7,1** | 32,4 | 41,9 |
| mini-VSL (1000 palavras) | **23,7** | 34,7 | fora |

Menor é melhor. O ganho do Gemini está em templating, a variedade estrutural entre peças diferentes, que é a coisa mais cara de consertar depois porque exige reescrever a peça inteira. O ganho do Claude está em ritmo, que se conserta linha a linha. Daí a divisão.

O 3.8 Flash está descartado para escrita: perde nos dois eixos, custa o dobro em tokens de entrada e escorrega para a voz do especialista, o que denuncia o anúncio.

## Regras invioláveis

1. **Escritor padrão: `gemini-3.1-pro-high`, que saiu do agy em out/2026: hoje rodar com `--modelo gemini-4-argon-high`.** Desde 22/10/2026 o Gemini está fora da forja tripla (ver `forja-tripla`); esta skill fica para quando o usuário pedir o Gemini explicitamente.
2. **Nunca automatizar checagem de fatos.** A auditoria cuida de forma. Prova inventada, número e escassez ficam para a revisão humana do usuário. Quando aparecer invenção, aponte em nota separada no fim da entrega, sem alterar o texto por conta própria.
3. **O Gemini nunca escreve em disco.** Ele devolve pelo stdout e o Claude grava o arquivo.
4. **O Gemini nunca roda script nem comando.** Diga isso no prompt. A auditoria é do Claude.
5. **Máximo duas rodadas de revisão.** Passou disso, o Claude reescreve o trecho na mão.
6. **Uma chamada por entregável.** Cada chamada do `agy` carrega de 30k a 90k tokens fixos e não tem cache entre chamadas. Fatiar em pedaços pequenos multiplica o custo.
7. **Retrieval é do Claude.** Mandar o Gemini garimpar swipe é pagar o pedágio de contexto de novo por um trabalho que o Claude faz com os arquivos locais.

## Fases

| Fase | O que faz |
|---|---|
| 1. Briefing | Lê o material do cliente ou entrevista o usuário. Fecha avatar, promessa, mecanismo, prova e restrições |
| 2. Retrieval | Escolhe os doadores no swipe da skill de copy que vai ser usada e trava a estrutura |
| 3. Dossiê | Escreve `DOSSIE-<peça>.md` na pasta do projeto: briefing, estrutura escolhida, referências e restrições. Ver [reference/dossie.md](reference/dossie.md) |
| 4. Escrita | `scripts/escreve.sh` chama o `agy` apontando para a skill de copy e o dossiê |
| 5. Auditoria | `scripts/auditar.sh` roda o Slop Score e o scan de regras. Prioridade por formato em [reference/auditoria.md](reference/auditoria.md) |
| 6. Revisão | Devolve ao Gemini com correção específica, nunca com "melhore". No máximo duas voltas |
| 7. Entrega | Grava o .md final e escreve a nota de invenções para conferência manual |

## Comandos

```bash
# escrever
bash scripts/escreve.sh --skill forja-ads --dossie bake-off-gemini/DOSSIE-1-oferta.md \
  --saida saida/anuncio-01.md --palavras "180 a 220" --formato "anúncio de feed, confissão"

# auditar (uma peça ou o conjunto do mesmo autor)
bash scripts/auditar.sh saida/anuncio-01.md
bash scripts/auditar.sh saida/anuncio-*.md
```

Trocar o modelo: `--modelo gemini-3.8-flash-high`. Ver os disponíveis com `agy models`.

## Auditoria mínima por formato

**Peça curta (anúncio, hook, e-mail):** ritmo, CTA repetida entre peças, voz de cliente e não de especialista.

**Peça longa (mini-VSL, VSL, página):** ritmo em prioridade máxima, porque é onde o Gemini desaba (frase média de 9 palavras e até 12 frases seguidas no mesmo compasso), mais a abertura, onde ele recicla molde entre peças.

**Sempre:** o vício do próprio Claude, que é repetir a fórmula de oferta e de CTA. Se a auditoria cobra variedade do Gemini, cobra do Claude também.

Detalhe de cada scan em [reference/auditoria.md](reference/auditoria.md).

## Armadilha de medição

O eixo templating compara esqueletos entre textos. Medir uma peça sozinha não mede templating, e medir peças de autores diferentes na mesma chamada faz um penalizar o outro pelo vocabulário do briefing comum. Rode sempre as N peças do mesmo autor juntas.

Em mini-VSL, parte do esqueleto repetido vem do formato (abertura pós-quiz e bloco de oferta pedem os mesmos movimentos), então leia o número com essa ressalva.

## Skills que funcionam nesse fluxo

Texto puro, rodam direto: `forja-mini-vsl`, `forja-vsl`, `forja-oferta`, `forja-ads`, `hooks-nativos`, `copy-email`, `copywriting`, `master-hooks`.

Ficam com o Claude: qualquer skill que publica ou automatiza (`forja-quiz-live`, `swipe-page`, `garimpo-diario`, as fases de publicação da `forja-pagina-maxima`), porque dependem de navegador, CLI do Notion e credenciais.
