# Forja de Copy: 20 skills de resposta direta para o Claude Code

Skills de copywriting em PT-BR para o Claude Code, com os bancos de swipe embutidos. Versão de 18/12/2026.

São as skills de copy mais usadas no dia a dia (medido pelo histórico de uso), mais as dependências que elas chamam. Cada uma traz o método, os scripts e, quando o método pede, o banco de referências reais que serve de doador.

## Instalar

Precisa de `python3` e do Claude Code. Mac ou Linux (no Windows, WSL).

```bash
git clone https://github.com/josexavierpark/forja-copy-skills.git
cd forja-copy-skills
bash instalar.sh
bash verificar.sh
```

O `instalar.sh` copia cada pasta de `skills/` para `~/.claude/skills/`. Se já existir uma skill com o mesmo nome, a versão antiga vai para `~/.claude/skills-backup/<data>/` antes da cópia. Feche e abra o Claude Code depois.

O `verificar.sh` confere o que está instalado e o que falta (chaves, programas), sem gastar crédito.

## O que vem

| Grupo | Skill | Para que serve |
|---|---|---|
| Anúncio | `forja-ads` | Anúncio de tráfego frio que vende o clique para VSL, quiz ou teste. Modela um doador real do swipe, escreve do zero, gera ganchos, variações, UGC, outro ângulo |
| Anúncio | `master-hooks` | Hooks, headlines, micro-leads e nomes chiclete: 9 elementos, 8 pilares, 7 fórmulas, 955+ templates |
| Anúncio | `hooks-nativos` | Hooks de vídeo curto (Reels, TikTok, Shorts): 3 variações de fala + texto na tela por estrutura |
| Anúncio | `raio-x-ad` | Teardown completo de um anúncio em vídeo: frames, transcrição, 7 camadas, mapa de blocos, tradução |
| Oferta e VSL | `forja-oferta` | Briefing de oferta antes da copy: tese, mecanismo, One Belief, Big Idea, nome chiclete, USP, oferta |
| Oferta e VSL | `forja-vsl` | VSL longa em 9 blocos, a partir do briefing ou One Pager |
| Oferta e VSL | `forja-mini-vsl` | Mini-VSL de 3 a 6 minutos para low ticket, inclusive a que vem depois do quiz |
| Oferta e VSL | `forja-quiz-nhb` | Funil de quiz que cria o problema e pré-vende a oferta (arquitetura NHB) |
| Página e e-mail | `forja-pagina-maxima` | Página de vendas low ticket em 14 blocos, do texto ao HTML publicado |
| Página e e-mail | `copy-email` | E-mail de resposta direta: broadcast, venda, sequência, carrinho |
| Conteúdo | `storytelling-conteudo` | Carrossel, legenda, Reels e stories com storytelling em 6 passos |
| Conteúdo | `engenharia-de-roteiro` | Disseca vídeo viral e audita roteiro por atos e curva de picos de interesse |
| Conteúdo | `fala-simples` | Reescreve roteiro no registro falado e mede a simplicidade por script |
| Multimodelo | `forja-tripla` | Lote de peças escrito por três modelos em paralelo, com o Claude dirigindo |
| Multimodelo | `forja-dupla` | Rascunho no Gemini, direção e revisão no Claude |
| Multimodelo | `forja-dupla-deepseek` | Rascunho no DeepSeek (uma chamada de API), direção e revisão no Claude |
| Meta | `forja-skill` | Cria skills de copy novas e guarda a DNA central (regras de forma) que as outras usam |
| Dependência | `frontend-design`, `ui-ux-pro-max` | Design da página na fase 4 da `forja-pagina-maxima` |
| Dependência | `transcricao-groq` | Transcrição de vídeo com Groq Whisper, usada pela `engenharia-de-roteiro` |

O guia com o que cada skill faz, como pedir e o que a torna diferente está em [GUIA.md](GUIA.md).

## Bancos de dados embutidos

| Banco | Onde | Tamanho |
|---|---|---|
| Swipe de anúncios | `skills/forja-ads/swipe/` | 2.016 anúncios (634 de saúde, 1.382 diversos), com transcrição, gancho, estrutura invisível e 7 camadas |
| Swipe de orgânicos | `skills/forja-ads/swipe-org/` | 149 ganchos falados de vídeos não pagos do TikTok, com tradução e porquê de funcionar |
| Swipe de VSLs | `skills/forja-vsl/swipe/` | 80 VSLs com roteiro, dissecação em 9 blocos e tabela de seleção |
| Swipe de mini-VSLs | `skills/forja-mini-vsl/swipe/` | 24 mini-VSLs com roteiro e marcos de mecanismo, produto e oferta |
| Funis de quiz | `skills/forja-quiz-nhb/swipe/` | 9 funis reais (quiz + mini-VSL anotados) |
| Páginas doadoras | `skills/forja-pagina-maxima/swipe/` | Tabela de páginas doadoras de forma e quando usar cada uma |

O buscador do swipe de anúncios roda sem nenhuma dependência:

```bash
python3 ~/.claude/skills/forja-ads/scripts/buscar_swipe.py buscar emagrecer --nicho saude --limite 5
```

## Chaves e programas opcionais

O modo padrão das skills de escrita roda só com o Claude Code. Algumas funções pedem mais:

| Função | Precisa de |
|---|---|
| Escritor DeepSeek (`forja-tripla`, `forja-dupla-deepseek`, `engenharia-de-roteiro`) | `DEEPSEEK_API_KEY` no ambiente ou em `~/.config/deepseek/.env` |
| Escritor GPT (`forja-tripla`) | CLI `codex` com login feito |
| Escritor Gemini (`forja-dupla`) | CLI `agy` (Antigravity) |
| Transcrição (`raio-x-ad`, `engenharia-de-roteiro`) | `ffmpeg`, `yt-dlp` e chave da Groq em `~/.config/raio-x-ad/.env` ou `~/.config/groq/apigroq.txt` |

Nenhuma chave vem no repositório. Crie os arquivos você mesmo.

## O que ficou de fora

Este repositório não traz dados de clientes, anúncios próprios com métricas, links de Drive ou Notion, caminhos de máquina nem credenciais. Os swipes são de anúncios públicos de terceiros (Biblioteca de Anúncios da Meta e TikTok), guardados para estudo de estrutura. Use como referência de forma: a regra das skills é modelar a estrutura, nunca copiar a frase.

As skills que dependem de infraestrutura pessoal (catalogação no Notion, garimpo com navegador logado, publicação de quiz com painel) não estão aqui.
