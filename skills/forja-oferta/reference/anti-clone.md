# Trava contra clone

O swipe empresta mercado e forma. A trava garante que a oferta não saia parecida demais com a de outro.

## 1. Lista de ocupados

Ao fim da coleta, grave `<briefing>/ocupados.json` no formato do scan central:

```json
{
 "_nota": "Nomes e frases que o mercado já usa: o briefing não pode repetir. Gerado na coleta.",
 "bloqueia": [
  {"nome": "ocupado: <de onde veio>", "regex": "<termo ou frase, com \\b nas pontas>"}
 ]
}
```

Entram: nomes de mecanismo, sexy causes, sexy opportunities, nomes de produto e de método, metáforas centrais, autoridades e histórias de origem das VSLs e anúncios do mapa e da âncora. Termos genéricos do nicho (a palavra "sono", "emagrecer") não entram: só nome próprio ou expressão marcada.

## 2. Etiqueta de origem

Todo campo do briefing traz a origem. Campos de substância (Ação, Solução, mecanismo, nome, prova, história, preço, bônus) não aceitam [SWIPE]. Se o único jeito de preencher é copiar uma doadora, o campo fica [PENDENTE].

## 3. Checagem de distância (antes das saídas)

1. Rode o scan com a lista só nas saídas que viram copy (BRIEFING.md e ONE-PAGER.md); o coleta.md, o MAPA e o DOSSIÊ citam os ocupados de propósito e passam só pelo scan de forma: `python3 ~/.claude/skills/forja-skill/dna/scan_forma.py <briefing>/BRIEFING.md --local ~/.claude/skills/forja-oferta/forma.local.json --local <briefing>/ocupados.json`. O scan aceita vários `--local`.
2. Ação Acreditável: não repete verbo e objeto de nenhuma VSL do mesmo subnicho.
3. Nome: não divide o núcleo (o substantivo principal) com nenhum ocupado. Se um nome que veio do material colide, a distância vence: o nome do material vai para a decisão 4 do usuário como "colide com [ocupado]", ao lado de alternativas.
4. Oferta: não repete o pacote preço + garantia + urgência de uma doadora só.
5. One Belief: ao lado das One Beliefs do subnicho na `_selecao.md`, ela é outra crença.

O resultado vai para o MAPA DE MERCADO.
