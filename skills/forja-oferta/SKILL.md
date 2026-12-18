---
name: forja-oferta
description: Use when the user wants to build a complete offer or VSL briefing in PT-BR, types /forja-oferta or /forja-oferta <task>, asks to "preencher briefing", "criar briefing de oferta", "começar briefing de VSL", "fazer big briefing", "construir oferta nova", "definir nome chiclete", "criar mecanismo", "criar oferta", "criar USP", "fazer pesquisa de mercado para VSL", "modelar oferta de concorrente", or any pre-copy work in Brazilian direct-response (suplementos nutra, infoprodutos, renda extra) before the first word of copy is written.
---

# Forja de Ofertas

Monta o briefing de oferta ou VSL antes da copy. A substância vem do expert, do material e do usuário; o mercado e a forma, da pesquisa e dos swipes de VSLs e anúncios. Desde 11/11/2026 o caminho principal gera o briefing de uma vez, por rota, e o usuário decide 5 coisas.

## Modos

| Comando | O que faz |
|---|---|
| `/forja-oferta` ou `/forja-oferta forjar` | Modo principal: triagem, coleta, espinha, motor, embalagem, oferta, saídas ([reference/forjar.md](reference/forjar.md)) |
| `/forja-oferta conversa` | O caminho antigo, campo a campo pelos 14 playbooks, para quem quiser aprender ou ir devagar |
| `/forja-oferta <tarefa>` | Cirúrgico: `pesquisa`, `avatar`, `diagnostico`, `tese`, `big-idea`, `mecanismo`, `nome`, `usp`, `oferta`, `lead`, `vsl` ([modos-cirurgicos.md](modos-cirurgicos.md)) |
| `/forja-oferta validar` / `consolidar` | Confere ou consolida um briefing existente |

## O caminho principal, em uma tela

1. **Triagem** ([reference/triagem.md](reference/triagem.md)): rota de entrada (A material, B semeada pelo swipe, C concorrente âncora) e nível de mecanismo (N1, N2, N3). **O usuário confirma.**
2. **Coleta** ([reference/coleta.md](reference/coleta.md)): material, VSLs do swipe, anúncios, pesquisa; na rota B, entrevista curta.
3. **Espinha**: tese e 3 a 6 pares Ação Acreditável + Solução Acreditável, com os 3 testes. **O usuário escolhe.**
4. **Motor**: playbooks 06 e 07 no nível decidido; depois a One Belief (05). **O usuário trava a One Belief.**
5. **Embalagem** ([reference/tripla.md](reference/tripla.md)): Big Idea, nomes, metáfora, USP, ângulos de lead, bônus, pela forja-tripla. **O usuário escolhe.**
6. **Oferta**: playbooks 10 e 11 na versão do ticket; números só do material ou do usuário. **O usuário decide preço, garantia e bônus.**
7. **Saídas** ([reference/saidas.md](reference/saidas.md)): BRIEFING, ONE-PAGER para a forja-vsl, DOSSIÊ seco para a forja-tripla, MAPA DE MERCADO, PENDÊNCIAS. Scan de forma e checagem de distância antes de entregar ([reference/anti-clone.md](reference/anti-clone.md)).

## Regras

- **Forma**: a DNA central (`~/.claude/skills/forja-skill/dna/regras.md`) vale em tudo que a skill escreve, inclusive nas mensagens. O scan: `python3 ~/.claude/skills/forja-skill/dna/scan_forma.py <arquivo> --local ~/.claude/skills/forja-oferta/forma.local.json [--local <briefing>/ocupados.json]`.
- **Origem em todo campo**: [MATERIAL], [EXPERT], [PESQUISA], [SWIPE código], [MERCADO] (nome de categoria ou fato geral do nicho), [PROPOSTA], [PROPOSTA ANTERIOR] (análise ou rodada antiga: hipótese), [DECISÃO DO USUÁRIO] ou [PENDENTE]. Campo de substância (ação, solução, mecanismo, nome, prova, história, preço) nunca tem origem SWIPE. Sem fonte, fica [PENDENTE]: não se preenche com coisa plausível.
- **Não inventar autoridade, estudo nem caso** para cumprir um campo. Campo que não se aplica fica "não se aplica", com o motivo.
- **Checklist honesto**: cada item é feito, hipótese, não se aplica (com motivo) ou pendente de campo. Teste seco de nome e teste com o público são pendências de depois do briefing.
- **Exemplo vira clone**: nada de frase pronta de case nos arquivos que vão para escritores; os bancos em `prompts/` e o swipe servem de tipo e de lista de ocupados.
- Material didático sem nome de autor; PT-BR acentuado; nada de travessão nem de "não é X, é Y".

## Onde ficam os briefings

`~/Copy/Briefings/<slug>/`. Para listar os existentes, leia o `00-STATUS.md` de cada pasta; sem ele, o `BRIEFING.md` ou o `99-CONSOLIDADO.md`.

## Material de apoio

`playbooks/` (teoria, fórmulas, armadilhas dos 14 playbooks), `comportamentos-por-playbook.md` (cada playbook por rota e nível), `prompts/` (bancos de cases: tipo e inspiração, nunca frase pronta), `templates/`, `examples/briefing-diabetox.md` (nutra, N3) e `ESCRITOR.md` (o cartão dos escritores da tripla).
