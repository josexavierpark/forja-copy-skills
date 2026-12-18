---
name: forja-ads
description: "Use when the user wants to create, model, beat, dissect, rewrite or audit direct-response ads for cold traffic that sell the click to a VSL, quiz or test (never to a paid product page), or wants a full ad built from a single hook. Triggers PT: criar anúncio cold, copy de anúncio frio, anúncio para VSL, anúncio que parece orgânico, anúncio disfarçado, bater o controle, modelar anúncio, estrutura invisível desse anúncio, reescrever com outro ângulo, anúncio 7/8 dígitos, me faça ganchos, bullets pra esse anúncio, melhorar CTA, adicionar depoimento, anúncio UGC, variações desse anúncio, adaptar pra outro nicho, deixar mais agressivo/científico, análise desse anúncio, hooks visuais, criar ad a partir desse hook, auditar copy de anúncio, forja-ads, copy-ads. Triggers EN: cold traffic ad, organic-looking ad, VSL ad copy, beat the control, invisible structure, ad teardown, rewrite ad angle, ad from hook, UGC ad version."
user-invocable: true
---

# forja-ads

Anúncio de resposta direta para tráfego frio. Desde 11/11/2026 esta skill absorveu a copy-ads (arquivada): a entrevista guiada dela é o modo 0. O anúncio vende o clique para VSL, quiz ou teste, e nunca pode parecer anúncio. A estrutura migra entre nichos e ângulos; o vocabulário, não. Mecanismo, prova e CTA reais nunca são inventados.

## Onde está cada coisa

- `core/regras.md`: as regras da casa (destino, dinheiro, fatos, CTA de 5 partes, corte por formato, forma, lote). Fonte única: leia antes de escrever.
- `core/forma.json` + `core/scan_forma.py`: a parte mecânica das regras, verificada por script.
- `ESCRITOR.md`: o cartão que um modelo externo (DeepSeek, GPT, Sonnet em lote) recebe no lugar deste arquivo, nas peças que não são modelagem verbatim.
- `modelagem/`: o motor verbatim (prompts do autor do método, `bin/modelar.py`, `bin/ganchos.py`, `bin/rodar_pacote.py`, `fichas/LEIA-ME.md`). Explicado em [reference/engine-verbatim.md](reference/engine-verbatim.md).
- `reference/`: modos, motores, estilo, ângulos, hooks, componentes, variantes, retrieval, critique, audit, polish.

## Motor de modelagem: verbatim

Desde 11/11/2026, modelar anúncio é rodar a sequência de prompts do autor do método (1 a 4) numa conversa limpa, só com o doador e a ficha de UMA ideia, nos 3 modelos da forja tripla. Ela venceu o método antigo por 5 x 0 às cegas. Vale para os modos 4, 5, 11 e para a criação por estrutura (2, 10 por estrutura, 16); os ganchos dos modos 3 e 15 são modelados de doadores reais. Os prompts do autor do método nunca mudam uma palavra, e o escritor nunca recebe a ficha completa da oferta. Os modos 1 e 12 seguem no [engine-modelagem-legado.md](reference/engine-modelagem-legado.md).

## Dois jeitos de rodar

- **Interativo** (o usuário está conversando): com brief completo, produz direto. Sem brief, roda o modo 0 (entrevista em `reference/entrevista.md`) e confirma o brief uma vez antes de escrever.
- **Lote** (forja-tripla, forja-dupla, subagente, CLI): não pergunta nada. Suposições que precisou fazer vão numa lista curta no fim, fora da peça.

## Fluxo

1. **Modo**: identifique em [reference/modos.md](reference/modos.md). Inputs que faltam viram UMA pergunta compacta (interativo) ou suposição declarada (lote).
2. **Regras**: [core/regras.md](core/regras.md) e, para escrever, [reference/regras-de-ouro.md](reference/regras-de-ouro.md) e [reference/estilo.md](reference/estilo.md).
3. **Fonte**: o anúncio colado, ou doadores do swipe vivo ([reference/retrieval.md](reference/retrieval.md)). Doador dado no brief vale como fonte: não busque outro.
4. **Motor do modo**: escreve. Nos modos verbatim, quem escreve é o `modelagem/bin/modelar.py` ([reference/engine-verbatim.md](reference/engine-verbatim.md)); a peça termina nos portões do script, pula os passos 6 e 7 e só passa pelo scan do passo 5 e pelo Slop Score.
5. **Audit**: rode `python3 ~/.claude/skills/forja-ads/core/scan_forma.py <arquivo> [--lote]` e conserte o que ele apontar; depois os 3 juízos de [reference/audit.md](reference/audit.md).
6. **Critique**: [reference/critique.md](reference/critique.md), régua única.
7. **Polish**: [reference/polish.md](reference/polish.md), e rode o scan de novo no fim.
8. **Slop Score** (peça final ou lote): `bash ~/.claude/skills/forja-ads/scripts/slop-audit.sh <arquivos>` só na entrega (grava no histórico); para medir sem gravar no histórico, use `python3 ~/.claude/skills/forja-ads/scripts/slop_copy.py score <arquivos> --nao-salvar`. Dê nomes únicos aos arquivos (o validador identifica a peça pelo nome).

Modos 4 e 13 são diagnóstico: param no motor. Modos verbatim: motor, scan e Slop Score, sem critique e sem polish (o polish reescrevia o texto que venceu às cegas).

## Saída

```
Modo: [n. nome] · Fonte: [anúncio colado / códigos do swipe] · Scan: OK · Critique: X/32 (no verbatim: Motor: verbatim · Modelos: sonnet/flash/sol)

[A PEÇA, limpa]

Pendências: [marcadores a preencher, suposições do modo lote]
```

## Exemplos de calibração

Ruim: "Você sabia que 97% das mulheres não conseguem emagrecer? Descubra o método exclusivo e transforme sua vida."
Bom: "Minha calça jeans fechou sem eu prender a respiração. Terceira semana do truque que a nutricionista da minha sogra me ensinou."

Ruim: "Clique aqui e saiba mais!"
Bom: "Se a sua tarde também acaba no sofá às 15h, responde as 6 perguntas do teste. No fim ele mostra em que horário o seu corpo trava. Faz antes do jantar de hoje: é a refeição que mais pesa na conta."
