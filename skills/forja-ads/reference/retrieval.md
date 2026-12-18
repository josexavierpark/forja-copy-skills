# Retrieval: doadores do swipe vivo

O swipe vivo (swipe-builder) tem mais de 1.500 anúncios. Nunca abra os arquivos inteiros; use o script. Para ver o total atual: `python3 ~/.claude/skills/forja-ads/scripts/buscar_swipe.py status`.

## Buscar

```
python3 ~/.claude/skills/forja-ads/scripts/buscar_swipe.py buscar <palavras> --nicho saude|diversos [--estrutura "<estrutura>"] [--formato <formato>] [--min-dias 10] [--limite 12] [--sem-proprios]
```

Cada linha: código | subnicho | formato | estrutura | dias no ar ou ROAS | gancho literal.

- **Escrevendo para uma oferta própria, use `--sem-proprios`.** O desempate por ROAS põe os seus vencedores no topo, e modelar o próprio vencedor vira clone. O próprio anúncio só entra como fonte no modo 1 (bater o controle).
- Rode 2 ou 3 buscas com palavras diferentes (dor, cena, público) se a primeira vier fraca. Estrutura migra entre nichos: um doador de outro subnicho com a forma certa vale mais que um do mesmo nicho com a forma errada.
- Para variações e lotes, escolha doadores de `--estrutura` diferentes. Um doador por peça; não repita doador no lote.

## Abrir

```
python3 ~/.claude/skills/forja-ads/scripts/buscar_swipe.py abrir <CÓDIGO> [<CÓDIGO>...] [--max 6000]
```

Do doador vem a forma: a ordem dos movimentos, o tamanho dos blocos, o ritmo, o tipo de abertura e de fecho. Não vem tema nem frase, exceto no gancho (abaixo).

## Gancho modelado do doador

O gancho imita o gancho de UM doador ao pé da letra na sintaxe: mesmo tamanho, mesma construção, mesmo tipo de primeira imagem. Só o conteúdo muda para o nicho da peça. Registre o código do doador e o gancho original nas pendências, ao lado do gancho novo.

## Doador para a cadeia verbatim

Nos modos verbatim ([engine-verbatim.md](engine-verbatim.md)), o código escolhido aqui vai direto para `modelar.py --anuncio <CÓDIGO>`, que abre o doador sozinho. Sempre `--sem-proprios`, e um doador por peça.

## Orgânicos (ganchos)

O swipe de orgânicos fica em `~/.claude/skills/forja-ads/swipe-org/` (só o `_index.md`): 149 vídeos não pagos do TikTok, com o gancho falado, a tradução, o texto na tela, o formato e o porquê de funcionar. É de vários nichos: busque pela forma do gancho (tipo de hook, formato) ou sem palavras, por recência, sempre com `--dir ~/.claude/skills/forja-ads/swipe-org`. O `abrir` não serve para ORG: o gancho literal já vem na linha. Uso em [hooks.md](hooks.md).

## Em lote (forja-tripla)

O diretor escolhe os doadores e coloca cada um no brief da sua peça. O escritor não busca: usa o doador do brief.
