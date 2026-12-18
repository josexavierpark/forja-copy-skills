# Motor verbatim (modos 4, 5, 11 e criação por estrutura: 2, 10, 16)

A sequência de prompts do autor do método, rodada ao pé da letra numa conversa limpa. Venceu por 5 x 0 a leitura às cegas contra o método próprio da skill (11/11/2026, etapa 2b dos robôs de ads), e desde então é o motor de modelagem da forja-ads. Tudo o que ela precisa mora em `modelagem/`:

- `modelagem/prompts/01` a `06`: texto do autor do método. Nunca altere uma palavra, nem para corrigir acento.
- `modelagem/prompts/07-acabamento.md`: formato de gravação, avatar e instruções; o corpo fica intacto.
- `modelagem/prompts/09-ganchos-doadores.md`: ganchos modelados de doadores ([hooks.md](hooks.md)).
- `modelagem/bin/modelar.py`, `ganchos.py`, `rodar_pacote.py`: a cadeia, os ganchos e os 3 modelos em paralelo.
- `modelagem/fichas/LEIA-ME.md`: o formato da ficha de ideia única.

## A cadeia

Uma conversa por anúncio, uma mensagem por vez, sem nada da skill dentro:

1. `01-papel`: o modelo vira extrator de estrutura invisível.
2. `02-exemplo`: uma extração feita pelo autor do método, como padrão de entrega. (As respostas de 1 e 2 ficam em `modelagem/cache/`, uma por modelo.)
3. `03-extrair` + o anúncio doador: o modelo devolve a estrutura invisível, bloco a bloco. Fica em `modelagem/estruturas-<modelo>/<CÓDIGO>.md` e no `<CÓDIGO>-estrutura.md` da pasta de saída.
4. `04-modelar` + a ficha de UMA ideia: o modelo reescreve o doador na mesma estrutura, com o público, o expert, os mecanismos e a promessa da ficha.
5. `07-acabamento`, na mesma conversa: formato, avatar, instruções de edição e de gravação. O corpo só perde escassez que não está na ficha e ganha `[CONFIRMAR: ...]` em nome, número, prazo e ciência que a ficha não traz.

Outro ângulo (modo 5) roda em conversa separada: `05-angulo-papel` (com o anexo das 7 camadas) e `06-angulo` com o anúncio e o nome do ângulo.

## Por que menos é mais

O modelo só vê os prompts, o doador e a ficha de seis linhas. Nada de `core/regras.md`, `estilo.md`, `ESCRITOR.md` ou exemplos na conversa. Cada coisa a mais que chega ao escritor aparece no texto: regra vira frase de regra, exemplo vira clone no lote, contexto vira conceito extra. O doador já carrega a forma que vendeu; o trabalho do modelo é trocar a superfície, e ele faz isso melhor quando não tem mais nada para usar.

## Regra do 1: nunca a ficha completa da oferta

Um anúncio carrega uma ideia: um conceito, um nome chiclete, um vilão. Com a ficha inteira da oferta, o modelo usa tudo o que recebe e o anúncio sai com todos os mecanismos e metáforas, o que derruba a conversão. Por isso:

- cada anúncio recebe uma ficha de ideia única (`fichas/<oferta>-ideias/<ideia>.md`), com a linha "Fica para o vídeo, não citar: ..." listando os outros conceitos;
- quem escolhe a ideia de cada anúncio é o diretor (você), casando a ideia com a estrutura do doador;
- a ficha completa da oferta fica com o diretor e nunca entra na conversa do escritor.

## Portões (em código, no próprio script)

Rodam na mesma conversa, depois do acabamento, nesta ordem:

1. Forma: o `core/scan_forma.py` da skill mede só o corpo. Achou oposição binária, fórmula batida, palavra-vício, CTA nua ou dinheiro: o modelo reescreve só as frases acusadas.
2. Regra do 1: se o corpo citar algo da lista "não citar", o modelo corta (até 2 passadas), sem trocar por outro conceito.
3. Tamanho: teto de +20% sobre as palavras do doador, sem piso. Passou do teto, o modelo corta o que enche (até 2 passadas). Mais curto que o doador é livre.
4. Limpeza: travessão vira vírgula, negrito sai, marcador de seção esquecido no texto sai.

O relatório `MODELAGEM.md` da pasta de saída traz, por peça: palavras do doador e do corpo, desvio, Slop Score do corpo, achados do scan e travessões trocados.

## Sem critique e sem polish

A peça verbatim termina nos portões do script. Ela não passa por [critique.md](critique.md) nem por [polish.md](polish.md): nos testes, o polish reescrevia o texto e apagava justamente o que tinha vencido às cegas. O que o diretor faz depois do script:

- lê o `MODELAGEM.md` e roda `python3 ~/.claude/skills/forja-ads/core/scan_forma.py <pasta>` (só os `ad-*.md` entram);
- se ainda sobrar achado, conserta à mão só a frase acusada, sem reescrever o resto;
- confere os `[CONFIRMAR: ...]` e os lista nas pendências (números e fatos o usuário confere).

## Como rodar

Caminhos usados abaixo:

```
M=~/.claude/skills/forja-ads/modelagem/bin
F=<ficha de ideia única .md>      # nunca a ficha completa da oferta
C=<CÓDIGO do doador>               # ex.: um código SAU- ou DIV- achado pelo retrieval
P=<pasta de saída>
```

**Padrão: sempre os 3 modelos da forja tripla** (decisão do usuário, 11/11/2026: cada anúncio é escrito pelos 3, e ele escolhe a versão). Rodar um modelo só apenas quando usuário pedir isso com essas palavras.

Um modelo só (só com pedido explícito; Sonnet 5.5, pelo `claude -p` da assinatura):

```
python3 $M/modelar.py --motor claude --modelo-claude sonnet --ficha "$F" --anuncio $C --pasta "$P/sonnet"
```

Os 3 modelos da forja tripla em paralelo (o padrão), um processo e uma subpasta por modelo:

```
mkdir -p "$P"
python3 $M/modelar.py --motor claude   --modelo-claude sonnet                      --ficha "$F" --anuncio $C --pasta "$P/sonnet" > "$P/sonnet.log" 2>&1 &
python3 $M/modelar.py --motor deepseek --modelo-deepseek deepseek-flash            --ficha "$F" --anuncio $C --pasta "$P/flash"  > "$P/flash.log"  2>&1 &
python3 $M/modelar.py --motor codex    --modelo-gpt gpt-5.6-sol --esforco-gpt low  --ficha "$F" --anuncio $C --pasta "$P/sol"    > "$P/sol.log"    2>&1 &
wait
```

Rode em segundo plano (`run_in_background`) e espere o aviso: cada modelo leva de 2 a 15 minutos. Mais de um anúncio na mesma remessa: repita `--anuncio COD --ficha-anuncio "COD=<ficha>"` para cada um.

Remessa inteira com ganchos, a partir de um `selecao.json` (formato no cabeçalho do `rodar_pacote.py`):

```
python3 $M/rodar_pacote.py "$P" --ficha-oferta "<uma das fichas de ideia>"
```

A `--ficha-oferta` só é exigida pelo script; cada anúncio usa a ficha de ideia da seleção, e ela nunca chega ao modelo.

Onde cada modelo roda:

- Sonnet 5.5: `claude` no PATH ou `~/.local/bin/claude`, login da assinatura.
- DeepSeek V4.1 Flash: API paga, chave em `DEEPSEEK_API_KEY`, `~/.config/deepseek/.env` ou `~/.dsh/.credentials.yaml`.
- GPT 5.6 Sol (low): Codex da extensão ChatGPT do Antigravity (a versão mais nova da pasta de extensões), login Plus. O Codex não ramifica conversa: cada anúncio refaz a extração, sem cache de estrutura.

Saída de cada subpasta: `ad-<CÓDIGO>-original.md` (Formato, Avatar, Instruções, `Corpo:`), `<CÓDIGO>-estrutura.md` e `MODELAGEM.md`.

## Por modo

| Modo | O que rodar |
|---|---|
| 4. Estrutura invisível | Prompts 1 a 3. Doador do swipe: `--anuncio COD --so-estrutura`. Anúncio colado: salve em arquivo e use `--copy "COLADO=<arquivo>" --anuncio COLADO --so-estrutura`. Entrega o `COLADO-estrutura.md`. Um modelo basta (Sonnet). |
| 5. Outro ângulo | Prompts 05 e 06 do autor do método: `--copy "COLADO=<arquivo>" --anuncio COLADO --so-angulo --angulos "<ângulo>"`, com a ficha de ideia do anúncio para o acabamento (ou `--sem-acabamento` para receber só o texto). Ângulos válidos: a lista do `05-angulo-papel.md`. |
| 11. Outro nicho | Prompt 4 com a ficha de ideia única do nicho destino: `--copy "COLADO=<arquivo>" --anuncio COLADO --ficha <ficha do nicho destino>`. Se o usuário não deu ficha, monte a de ideia única a partir do que ele deu, em tópico seco. |
| 2. Do zero | Monte a ficha de ideia única a partir do brief (escolha UMA das ideias: o mecanismo do problema, o da solução ou a cena), ache um doador pelo retrieval com `--sem-proprios` e rode a cadeia. Ganchos: `ganchos.py` com 3 doadores ([hooks.md](hooks.md)). |
| 16. Hook → anúncio | Doador cuja abertura seja do mesmo tipo do hook dado (retrieval com `--sem-proprios`); ficha de ideia única com a ideia do hook; cadeia normal. Depois, o hook fornecido entra intacto no lugar da primeira frase do corpo, e você ajusta só a costura com a frase seguinte. |
| 10. Variações por estrutura | 3 doadores de `--estrutura` diferentes, um por versão, cada um com a sua ficha de ideia; uma remessa com 3 `--anuncio`. Variações por eixo continuam em [variantes.md](variantes.md). |

Em todos: um doador por peça, nunca anúncio da própria empresa como doador (o modo 1, bater o controle, segue no [engine-modelagem-legado.md](engine-modelagem-legado.md)).

## Entrega

```
Modo: [n. nome] · Motor: verbatim · Doador: [código] · Modelos: [sonnet/flash/sol] · Scan: OK

[A PEÇA de cada modelo, como saiu do script]

Pendências: [CONFIRMAR] a conferir, desvio de tamanho, ideia única usada e lista "não citar"
```

Em modo interativo, mostre as 3 versões lado a lado sem dizer qual modelo escreveu qual, se o usuário quiser escolher às cegas.
