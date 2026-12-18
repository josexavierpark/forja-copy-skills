# Fase 9: Empacotar

Só depois de `audit=pass`.

```bash
~/.claude/skills/forja-pagina-maxima/scripts/empacotar-pagina.sh <arquivo.html> <pasta-de-imagens> <slug>
```

Gera `<slug>.zip` com a pasta já dentro dele, pronta para extrair na raiz do subdomínio.

## Os quatro guardas

O script aborta em vez de gerar pacote quebrado:

1. **Só HTML e WebP entram.** README, rascunho, versão antiga e `.DS_Store` ficam de fora. Material interno numa URL pública é material interno vazado.
2. **Nenhum marcador de pendência sobrevive.** `#CHECKOUT`, `[MOCKUP`, `[PRINT`, `[FOTO`, `[LOGO`, `lorem ipsum`. Página no ar com placeholder é a falha mais cara e a mais fácil de evitar.
3. **Toda imagem citada no HTML existe no pacote.** Confere o HTML contra o disco, não o disco contra o HTML.
4. **Os links de checkout batem com o modelo de preço.** Aceita 2 (plano único) ou 4 (escada de dois planos), e exige que cada link apareça em par, uma vez no bloco 9 e uma no 12.

## O que o quarto guarda pega

Ele existe por causa de um erro que só aparece sob escada e que nenhuma leitura de página encontra: **os dois cards apontando para o mesmo checkout**.

A página fica visualmente perfeita, os dois preços aparecem certos, e quem escolhe o premium paga o essencial. O erro só se descobre na conciliação, dias depois, com o dinheiro já perdido.

O guarda também pega número ímpar de links, que é o sintoma de bloco 12 escrito diferente do bloco 9.

Quando a página usar um gateway fora de Hotmart e Kiwify, acrescente o domínio ao padrão do guarda antes de empacotar, senão ele aborta por não achar checkout nenhum.

## Uma armadilha do próprio script

Os guardas usam `grep -qiF`. O `-F` não é enfeite: sem ele, marcadores como `[MOCKUP` são lidos como classe de caractere de expressão regular, o `grep` reclama de colchete desbalanceado e **o guarda passa a não checar nada, em silêncio**. Quatro dos seis guardas já ficaram mudos por causa disso.

Se editar o script, teste injetando um marcador falso e confirme que ele aborta.

O quarto guarda usa expressão regular de propósito, e não `-F`. Ele foi testado nos quatro cenários: plano único, escada correta, escada com link duplicado e contagem ímpar.

## O nome do slug

O slug vira a URL e entra nos anúncios. Curto, minúsculo, sem acento, hífen no lugar do espaço, e escolhido para não mudar depois.

## Saída esperada

```
ok: N imagens conferidas
ok: escada de dois planos, 2 checkout(s), cada um 2x
pacote pronto: <slug>.zip  (peso)
```

Sob plano único a segunda linha sai como `ok: plano unico, 1 checkout(s), cada um 2x`.
