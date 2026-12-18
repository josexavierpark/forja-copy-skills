# Fase 7: Audit

Scans binários. Passa ou não passa, sem nota. Rode contra [dna/ai-tells.md](../dna/ai-tells.md) Anexo A.

No modo só design, as seções de copy ficam suspensas e viram observação no relatório. Estrutura, coerência, verdade, design e técnico continuam travando ([so-design.md](so-design.md)).

## Scans automáticos

```bash
PAG=<caminho do html>

echo "em-dash:        $(grep -c '—' "$PAG")"                        # tem que ser 0
echo "nao-e-x-e-y:    $(grep -ciE 'não é [^,.]{2,30}, é ' "$PAG")"   # tem que ser 0
echo "checkout:       $(grep -c 'pay\.hotmart\|checkout' "$PAG")"    # 2 sob plano único, 4 sob escada
echo "ancora-oferta:  $(grep -c 'href="#oferta"' "$PAG")"            # 0 sob método puro
echo "marcadores:     $(grep -ciE '#CHECKOUT|\[MOCKUP|\[PRINT|\[FOTO|\[LOGO|lorem ipsum' "$PAG")"
```

Palavras-vício, CTAs fracas e aberturas-cacoete: varra a lista do Bloco 1 e 2 do card.

## Frases de rótulo

Não existe lista fechada, então use o teste: **se o título pudesse ser trocado por "Seção 7" sem a página perder informação, ele é rótulo.**

Exemplos que já foram cortados de página real: "Provas reais", "A sua madrugada", "A virada", "O que muda", "O que você recebe", "É pra você?", "Quanto isso vale", "Quem guia você", "Como chega até você".

## Estrutura

- [ ] Os 14 blocos estão presentes na ordem, com no máximo o bloco 2 e o 11 ausentes por decisão registrada
- [ ] Nenhum link de checkout antes do bloco 9
- [ ] O card do bloco 12 é idêntico ao do bloco 9
- [ ] Parcelamento antes do preço à vista em todos os cards
- [ ] Âncora dentro do teto e com origem visível
- [ ] Rodapé com CNPJ, e-mail em domínio próprio, cidade e disclaimer
- [ ] A página bate com o `CONFIG` da fase 1, variante por variante

**Sob plano único:**

- [ ] Exatamente 2 botões de compra, com o mesmo destino

**Sob escada de dois planos:**

- [ ] Exatamente 4 botões de compra: essencial e premium nos blocos 9 e 12
- [ ] O checkout do essencial e o do premium são links diferentes
- [ ] Nenhum dos dois checkouts tem order bump
- [ ] O preço que o criativo anuncia é o do plano de entrada, e aparece na dobra
- [ ] A âncora riscada de cada card está entre 3x e 4x
- [ ] A proporção entre os dois planos está entre 1,8x e 3x

**Com âncora interna ligada:**

- [ ] Toda âncora aponta para um `id` que existe no documento
- [ ] Nenhuma âncora interna leva a checkout
- [ ] O botão da dobra tem o microcopy do preço de entrada logo abaixo
- [ ] A barra fixa some quando o bloco de oferta entra em tela
- [ ] O rodapé aparece inteiro com a barra fixa na tela

## Coerência

- [ ] Nome do produto igual em todas as ocorrências
- [ ] Nome do mecanismo igual em todas as ocorrências
- [ ] Números (alunos, prazo, preço) iguais em todas as ocorrências
- [ ] Preço da página igual ao do checkout, parcelamento incluído
- [ ] Sob escada, cada card abre o checkout do plano que ele descreve
- [ ] Garantia com um lugar só na página, sem repetir entre bloco próprio e FAQ

## Verdade

- [ ] Nenhum depoimento, número ou credencial inventado
- [ ] Todo print é da oferta que o título diz que é
- [ ] Nenhuma pessoa real gerada por IA
- [ ] Nenhum print de prova processado por IA
- [ ] Nome e horário de depoimento em card são reais, não decorativos
- [ ] Presente surpresa não revelado

## Design

A nota sai na fase 4, e é conferida aqui de novo, na página como ela ficou. Copy revisada e imagem trocada mexem no que foi pontuado.

- [ ] Checklist dos $10k pontuado seção por seção, na versão final do HTML
- [ ] Nenhuma seção abaixo de 8
- [ ] Contraste AA em todo texto sobre cor
- [ ] Zero token de cor declarado que nenhum elemento usa
- [ ] A paleta não repete a da página anterior nem cai num dos três defaults de IA
- [ ] Sob escada, os dois cards com a mesma altura em 360px, sem corte de texto
- [ ] Com barra fixa, o rodapé aparece inteiro com ela na tela

Os oito eixos e o que reprova cada um estão em [checklist-10k.md](checklist-10k.md). Seção abaixo de 8 volta para a fase 4 ([design.md](design.md)), e a nota de cada seção entra no relatório.

## Técnico

- [ ] Acentuação PT-BR completa
- [ ] Toda imagem citada existe no disco
- [ ] `loading="lazy"` fora da primeira dobra
- [ ] Zero alvo clicável abaixo de 44px
- [ ] Zero rolagem lateral em 360px

Qualquer item reprovado bloqueia `audit=pass`. Conserte a página, nunca o relatório.
