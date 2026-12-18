# Guia das skills da Forja de Copy

Para cada skill: o que ela faz, como pedir e o que a separa de um prompt comum. Estão em ordem de uso real (as mais chamadas primeiro dentro de cada grupo).

Três coisas valem para todas as skills de escrita:

- **Doador real, não imaginação.** A escrita parte de uma peça que já rodou (anúncio com dias no ar, VSL catalogada, funil real). O Claude modela a estrutura e a psicologia da peça e troca todo o conteúdo pelo da sua oferta.
- **Forma verificada por script.** A DNA central (`forja-skill/dna/`) bloqueia os vícios de texto de IA: travessão, "não é X, é Y", palavras-vício, CTA fraca, Title Case. O `scan_forma.py` e o Slop Score medem; nada sai sem passar.
- **Prova não se inventa.** Número, nome, estudo e depoimento vêm do material ou de você. O que falta sai marcado como `[CONFIRMAR]` ou `[PENDENTE]`.

## Anúncio

### forja-ads
**Faz:** anúncio de tráfego frio que vende o clique para VSL, quiz ou teste (nunca direto para página de produto pago). Modela um anúncio do swipe, bate o controle, escreve do zero, gera ganchos, bullets, CTA, versão UGC, variações e adaptação de nicho. Também disseca a estrutura invisível de um anúncio que você colar.

**Como pedir:** "forja-ads: modelar um anúncio para a minha oferta de [nicho]", "me faça 10 ganchos para esse anúncio", "estrutura invisível desse anúncio", "reescreve com outro ângulo".

**O que a torna diferente:** traz 2.016 anúncios reais catalogados (transcrição, gancho literal, dias no ar, 7 camadas) e 149 ganchos orgânicos do TikTok, com um buscador em Python puro. O motor verbatim reescreve o doador bloco a bloco, seguindo a sequência exata dele, em vez de "se inspirar". Uma ideia por anúncio (regra do 1) e Slop Score no fim.

### master-hooks
**Faz:** hooks, ganchos, headlines, micro-leads, leads de VSL, nomes chiclete e super estruturas, para qualquer nicho. Também analisa e desconstrói hooks.

**Como pedir:** "uma leva de 20 hooks para [oferta]", "desconstrói esse hook", "nome chiclete para o mecanismo".

**O que a torna diferente:** sistema completo num lugar só: 9 elementos, 8 pilares, 7 fórmulas, 10 tipos, 955+ templates, Dial Back (calibrar a intensidade), produção visual e checklist.

### hooks-nativos
**Faz:** hooks de vídeo curto (Reels, TikTok, Shorts) no método do hook nativo: a fala e o texto na tela dos 3 primeiros segundos.

**Como pedir:** "hook de reels para [tema]", "3 aberturas para esse vídeo".

**O que a torna diferente:** sai em 3 variações por estrutura, com a fala e o texto na tela separados, e passa por revisão anti-AI-slop obrigatória. Feita para Trial Reels e teste rápido.

### raio-x-ad
**Faz:** teardown completo de um anúncio em vídeo. Baixa, extrai frames inteligentes, transcreve com Groq Whisper e entrega um relatório só: observação visual, 7 camadas, blueprint persuasivo, transcrição literal, mapa de blocos com tempo e tradução para PT-BR.

**Como pedir:** "raio-x desse anúncio: [link ou arquivo]".

**O que a torna diferente:** olha o vídeo de verdade (frames), não só o texto. Precisa de `ffmpeg`, `yt-dlp` e chave da Groq.

## Oferta e VSL

### forja-oferta
**Faz:** o briefing de oferta antes da primeira palavra de copy: pesquisa, avatar, tese, pares de Ação Acreditável e Solução Acreditável, mecanismo, One Belief, Big Idea, nome chiclete, USP, oferta, bônus. Entrega BRIEFING, ONE-PAGER para a forja-vsl, DOSSIÊ para a forja-tripla e MAPA DE MERCADO.

**Como pedir:** `/forja-oferta` (modo principal), `/forja-oferta conversa` (campo a campo), `/forja-oferta mecanismo` ou `nome` ou `usp` (cirúrgico).

**O que a torna diferente:** cada campo carrega a origem (`[MATERIAL]`, `[EXPERT]`, `[SWIPE código]`, `[PENDENTE]`), então dá para ver o que é fato e o que é hipótese. Três rotas de entrada (material, semeada pelo swipe, concorrente âncora) e checagem anti-clone de distância do concorrente antes de entregar.

### forja-vsl
**Faz:** VSL longa completa em 9 blocos (lead, background, emocional, descoberta, mecanismo do problema, mecanismo da solução, product build up, oferta, fechamento), a partir do briefing ou One Pager.

**Como pedir:** "forja-vsl: escrever a VSL a partir deste One Pager".

**O que a torna diferente:** traz 80 VSLs catalogadas e dissecadas como doadoras. No modo verbatim (padrão), reescreve a VSL doadora trecho a trecho com três escritores e portões de código; no clássico, escreve de dentro para fora (mecanismos primeiro, lead por último). O produto nunca aparece antes da oferta.

### forja-mini-vsl
**Faz:** mini-VSL de 3 a 6 minutos para vender low ticket, inclusive logo depois de um quiz.

**Como pedir:** "mini-vsl para o resultado desse quiz", "vsl curta para [oferta]".

**O que a torna diferente:** 5 blocos anotados (lead, agitação, ação acreditável, solução acreditável, oferta) sobre a Única Crença, e um swipe de 24 mini-VSLs com os marcos de onde entram mecanismo, produto e oferta (`marcos.json`).

### forja-quiz-nhb
**Faz:** funil de quiz completo: headline do anúncio, arco de perguntas, página de resultado, captura e ponte para a oferta, mais o handoff para a forja-mini-vsl.

**Como pedir:** "criar quiz para [oferta]", "funil de quiz que pré-vende".

**O que a torna diferente:** arquitetura oculta NHB: o quiz cria o problema (arco positiva, neutra, negativa) até a pessoa assumir o problema como dela. Banco de 9 funis reais anotados.

## Página e e-mail

### forja-pagina-maxima
**Faz:** página de vendas low ticket em 14 blocos, do texto ao HTML pronto, com escada de dois planos (essencial e premium). Também diagrama uma copy que você já tem.

**Como pedir:** "criar página de vendas para [oferta]", "já tenho a copy, quero só o design", "adicionar plano premium".

**O que a torna diferente:** vai até o arquivo publicado, com design pelas skills `frontend-design` e `ui-ux-pro-max` e checklist de acabamento. Tabela de páginas doadoras com quando usar cada uma.

### copy-email
**Faz:** e-mail de resposta direta que leva para VSL ou página: broadcast, e-mail de venda, sequência automática, carrinho abandonado.

**Como pedir:** "sequência de 5 e-mails para [oferta]", "e-mail de carrinho".

**O que a torna diferente:** o e-mail ganha no assunto e na primeira linha, e cada linha entrega a próxima. Um CTA forte, prova específica, gates de preflight antes de escrever.

## Conteúdo e roteiro

### storytelling-conteudo
**Faz:** conteúdo orgânico com história para Instagram: carrossel, legenda, Reels curto, sequência de stories, ideias de tema e plano de conteúdo.

**Como pedir:** "carrossel com storytelling sobre [tema]", "plano de conteúdo do mês".

**O que a torna diferente:** método de 6 passos para história que para a rolagem, calibração por nicho, design de carrossel e busca de gancho orgânico no swipe de TikTok.

### engenharia-de-roteiro
**Faz:** disseca vídeo viral e audita roteiro de Reels, Shorts e YouTube longo por atos, curva de picos de interesse e função de cada frase. Aponta o que cortar, revisa o CTA e reescreve quando pedido.

**Como pedir:** "disseca esse reel: [link]", "audita meu roteiro" (colando o texto).

**O que a torna diferente:** toda análise sai em duas versões independentes (o Claude e o DeepSeek), para comparar leituras. Transcreve com a `transcricao-groq`.

### fala-simples
**Faz:** escreve e reescreve roteiro de vídeo no registro falado, e mede quão simples um roteiro é.

**Como pedir:** "deixa esse roteiro mais falado", "mede a simplicidade desse roteiro".

**O que a torna diferente:** o estilo tem número. Os alvos foram medidos num corpus real de roteiros falados e um validador confere (tamanho e variação de frase, futuro sintético, muleta de fala). Léxicos trocáveis por nicho (fitness, renda extra, sono de bebê, emagrecimento e genérico).

## Multimodelo

### forja-tripla
**Faz:** lote de peças (anúncios, CTAs, ganchos, roteiros curtos) escrito por três modelos em paralelo: Claude Sonnet, DeepSeek Flash e GPT Sol. O Claude monta o dossiê, os briefs, revisa e entrega o `.md` final.

**Como pedir:** "forja tripla: 30 CTAs para [oferta]".

**O que a torna diferente:** três vozes diferentes no mesmo lote evitam a monotonia de um modelo só. Precisa da chave do DeepSeek e do `codex` com login.

### forja-dupla
**Faz:** uma peça com rascunho do Gemini e direção do Claude (briefing, busca no swipe, dossiê, auditoria de forma e revisão), usando qualquer skill de escrita.

**Como pedir:** "escreve com o gemini: [peça]".

**O que a torna diferente:** o modelo que escreve não é o que revisa. Precisa do CLI `agy`.

### forja-dupla-deepseek
**Faz:** o mesmo da forja-dupla, com o DeepSeek escrevendo em uma chamada de API.

**Como pedir:** "escreve com o deepseek: [peça]".

**O que a torna diferente:** rascunho barato e rápido, com o Claude cuidando de tudo que exige juízo. Precisa da chave do DeepSeek.

## Meta

### forja-skill
**Faz:** cria skills de copy novas (a skill, não a copy): entrevista, destilação de fontes, blueprint, scaffold, revisão, teste com lote real e publicação.

**Como pedir:** "criar uma skill de copy para [tipo de peça]".

**O que a torna diferente:** guarda a DNA central (`dna/regras.md`, `forma.json`, `scan_forma.py`, `juizo.md`, `vicios-observados.md`) que as outras skills usam. Mudou a regra num lugar, mudou em todas.

## Dependências

- `frontend-design` e `ui-ux-pro-max`: design da página na `forja-pagina-maxima`.
- `transcricao-groq`: transcrição de vídeo para a `engenharia-de-roteiro`.
