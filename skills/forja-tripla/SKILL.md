---
name: forja-tripla
description: Use when the user wants a batch of copy pieces (ads, CTAs, hooks, short scripts) written by three models in parallel and directed by Claude: Claude Sonnet 5.5, DeepSeek V4.1 Flash and GPT-5.6 Sol (low effort). Triggers PT: forja tripla, escrever com os três modelos, tripla sonnet deepseek gpt, lote com três escritores, dividir entre os modelos, usar o sol, escrever com o gpt. Triggers EN: triple forge, three-model batch, write with sonnet deepseek and gpt. Claude does dossier, briefs, scan, revision and the final .md; the three models write.
---

# forja-tripla

Três escritores, um diretor. Claude monta o dossiê e um brief por peça, divide os briefs entre os três modelos, roda o scan de forma, revisa e monta o entregável. As skills de copy (forja-ads, master-hooks, ...) continuam sendo a fonte da verdade de como escrever.

## Os três escritores (padrão desde 11/11/2026, decisão do usuário)

| Escritor | Como roda | Custo | Velocidade |
|---|---|---|---|
| **Claude Sonnet 5.5** | subagente `Agent` com `model: sonnet`, 11 a 12 peças por subagente, grava com Write | assinatura | ~1 a 2 min por lote |
| **DeepSeek V4.1 Flash** (`deepseek-flash`) | API, `forja-dupla-deepseek/scripts/escreve.sh` (o `rodar.sh` passa `--modelo deepseek-flash`) | por token, mais barato que o Pro | ~9 s por CTA curta (teste de 11/11) |
| **GPT-5.6 Sol** (`gpt-5.6-sol`, esforço `low`) | Codex CLI headless, `scripts/escreve-gpt.sh` (`-c model_reasoning_effort="low"`) | assinatura ChatGPT, login do Codex da máquina (plano Plus ou superior) | ~45 s por CTA curta, contando a leitura dos arquivos (teste de 11/11) |

Histórico: de 22/10 a 10/11/2026 a tripla usou DeepSeek V4 Pro e GPT-5.6 Luna. Para voltar a eles num lote: `MODELO_DEEPSEEK=deepseek-v4-pro` no `config.sh` e `escritor: "luna"` no `specs.json` (o `rodar.sh` ainda aceita). Para trocar o modelo ou o esforço do GPT num lote: `MODELO_GPT` e `ESFORCO_GPT` no `config.sh`.

O Gemini saiu da forja (o 3.1 Pro sumiu do agy em out/2026). A `forja-dupla` (Gemini) continua instalada, fora da tripla.

## Fluxo

1. **Dossiê** (`DOSSIE-*.md`): fatos permitidos (só os verificáveis), dores no vocabulário do público, princípios do playbook que valem para todas as peças, proibições de forma. Proibir no dossiê as fórmulas gastas de lotes anteriores.
2. **Briefs**: `gerar_briefs.py` cruza eixos (mecânica × voz × momento × âncora × tamanho) e grava `briefs/brief-NNN.md` + `specs.json` com o campo `escritor` em rodízio (`sonnet`, `deepseek`, `sol`). A mecânica é o que diferencia uma peça da outra; cada mecânica vai para os três modelos. O script de briefs é escrito para cada lote (o exemplo original não vem no pacote, por ser de cliente).
3. **config.sh** na pasta do lote:
   ```bash
   SKILL=forja-ads
   DOSSIE="/caminho/absoluto/DOSSIE-x.md"
   FORMATO_BASE="bloco final de CTA de anúncio de captação"
   EXTRA="regras extras da peça (só fatos do dossiê, expressões proibidas, ...)"
   ANEXOS=("/caminho/doadores.md" "$HOME/.claude/skills/forja-ads/reference/componentes.md")
   ```
4. **Rodar**: DeepSeek e Sol pelos scripts, em paralelo (é API e CLI, sem navegador; cabe nos 8 GB):
   ```bash
   S=~/.claude/skills/forja-tripla/scripts
   bash $S/rodar_todos.sh <pasta> deepseek > log-deepseek.txt 2>&1 &
   for p in 0 1 2; do bash $S/rodar_todos.sh <pasta> sol $p 3 > log-sol-$p.txt 2>&1 & done
   ```
   Sonnet: 3 subagentes em background, cada um com a lista dos seus briefs, lendo dossiê + doadores + referências da skill de copy, gravando `sonnet/cta-NNN.md`.
5. **Scan** (obrigatório antes de revisar): `python3 $S/scan.py <pasta>` e, quando a skill de copy tiver núcleo (hoje a `forja-ads`), `python3 ~/.claude/skills/<skill>/core/scan_forma.py <pasta>/{sonnet,deepseek,sol} --lote`. Expressão acima do teto de repetição (1 a cada 4 peças) é reescrita antes de entregar, começando pela mais comum (travessão, "não é X, é Y", negação em série, expressões banidas, dinheiro, vaga com número, tamanho fora do brief, 4-gramas repetidos entre peças).
6. **Revisão**: guardar a v1 antes. Corrigir à mão com `revisar_mao.py` (em `modelos-lote/`) (pares exatos old/new em JSON) ou rodar de novo o escritor com o `EXTRA` mais rígido.
7. **Montar** o .md final agrupado por mecânica (`modelos-lote/montar.py`, copiado para a pasta do lote), com o modelo de cada peça marcado.

## Gotchas aprendidos (lote de 100 CTAs, 22/10/2026)

- **Componente obrigatório não é mecânica.** Na v1, "valor" virou uma de 25 mecânicas e o usuário reprovou. Valor e urgência entram no dossiê como espinha obrigatória de TODA peça (ponte, comando, valor, urgência, segundo comando); o brief diz qual valor e qual urgência lideram. O scan cobra a espinha.
- **Molde de vencedor vira clone.** No lote de 90 ads (22/10), dar as frases dos vencedores no dossiê fez os três modelos copiarem o vocabulário: ~30 corpos com "ritual de 5 minutos" e ~30 com "parece loucura... batalha". Correção que funcionou: "vocabulário reservado" (frases do vencedor só nos briefs de variação dele) + uma ideia própria por tema + casos reais em rodízio + scan que barra o reservado. Zero ocorrência na rodada 2.
- **Respeite o caminho da pessoa.** Anúncio de captação leva à página: nada de "termina/volta lá a sua inscrição".

- **Fato no dossiê vira cauda repetida.** "Nome, e-mail e WhatsApp, leva menos de um minuto" apareceu em 33 de 67 peças. Quando um detalhe só serve a uma mecânica, diga no `EXTRA` que só ela pode usar.
- **Luna** (valem para o Sol até prova em contrário): o `EXTRA` não pode proibir comando de terminal, senão ele não lê arquivo e devolve `ERRO LEITURA` (o `rodar.sh` já libera só cat/sed/head). Na primeira rodada ele abriu 11 de 33 peças com três linhas soltas de título antes da CTA e misturou vozes; resolveu com: "comece direto no movimento da mecânica, sem linhas de título; mantenha uma voz só". Também confundiu o bebê da expert com o da mãe.
- **Momento do lançamento:** diga no `EXTRA` que aula que já passou não se oferece como próxima. Os três escorregam nisso.
- **Sonnet** sai mais limpo de primeira; erra a faixa de palavras por 1 ou 2.
- **DeepSeek:** `deepseek-flash` é apelido que muda de versão (em 11/11/2026 a API devolve `DeepSeek-V4.1-Flash` no `GET /models`; conferir lá antes de lote grande). Nome datado (`deepseek-v4-0813`) é recusado pela API oficial; existe só em OpenRouter, NVIDIA e DigitalOcean.
- **Codex:** o script procura `$CODEX_BIN`, depois `codex` no PATH, depois a extensão do ChatGPT no Antigravity (Mac). O login é o do `~/.codex` do usuário que roda. Plano Plus tem limite de uso por janela: lote grande pode bater no teto (o script tenta 2 vezes e marca FALHOU). O Sol no `low` gasta menos desse limite que o Luna.

Relacionadas: `forja-dupla-deepseek`, `forja-ads` (absorveu a copy-ads em 11/11/2026; tem `ESCRITOR.md`, que os scripts mandam aos escritores no lugar do SKILL.md), `anti-slop` (Slop Score).
