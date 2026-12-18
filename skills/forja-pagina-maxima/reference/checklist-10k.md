# O checklist dos $10k

Oito eixos, nota de 1 a 10 em cada um, **piso 8**. Abaixo de 8, refaça antes de seguir.

Origem: o checklist de acabamento que separa a página feita por estúdio da página feita por template. Aqui ele está traduzido para página de vendas de low ticket, que tem uma diferença grande em relação a app: a página **vende hoje**, e acabamento que atrapalha a leitura da oferta reprova mesmo pontuando bem em beleza.

## Como pontuar

A unidade é a **seção**, não a página inteira. Uma página de 14 blocos costuma render de 6 a 9 seções visuais: dobra, prova, dor, benefícios, entregáveis, ancoragem e cards, autoridade, FAQ, rodapé.

Pontue na fase 4, com o HTML montado, e registre a nota de cada seção. A fase 7 pontua de novo na versão final, porque copy revisada e imagem trocada mexem no que foi medido ([audit.md](audit.md)).

Nota 8 é o piso, e não a meta. Nota 10 em um eixo nunca compensa 6 em outro: a média não vale, cada eixo passa sozinho.

## 1. Ponto de vista, não template

**Mede:** a seção poderia estar em qualquer outra oferta sem trocar nada além do texto?

**Piso 8:** existe pelo menos uma decisão visual que só faz sentido nesta oferta, e ela vem do assunto (a sensação física que a oferta resolve), não do catálogo.

**Reprova:** card genérico com ícone genérico; a mesma paleta da página anterior; um dos três defaults de IA descritos em [design.md](design.md).

## 2. Tipografia que funciona

**Mede:** os três papéis tipográficos, e se o número é legível.

**Piso 8:** display com personalidade, corpo escolhido por legibilidade em 360px, monoespaçada só para número e dado. Nada de Inter, Arial ou a fonte padrão do sistema como escolha principal.

**Reprova:** preço em fonte de corpo (some); título em corpo esticado; mais de três famílias; fonte carregada de CDN que o `.htaccess` da fase 10 bloqueia.

## 3. Cor contida

**Mede:** quantos papéis de cor a seção usa.

**Piso 8:** de três a cinco papéis, cada um com função declarada. A cor de ação aparece **só** nos botões, em lugar nenhum mais.

**Reprova:** cor de ação usada em selo, borda ou destaque de texto (ela deixa de sinalizar o clique); gradiente que existe por existir; mais de cinco cores vivas na mesma tela.

## 4. Hierarquia que respira

**Mede:** o que o olho pega primeiro, segundo e terceiro, e se essa ordem é a ordem que vende.

**Piso 8:** em três segundos a seção entrega a informação principal. Espaço em branco suficiente para separar blocos de assunto, e escala de tamanho que salta de verdade entre título, subtítulo e corpo.

**Reprova:** parede de texto sem respiro; tudo em negrito (nada em negrito); título e corpo com tamanho parecido demais; seção que só se entende lendo linha a linha.

## 5. Imagem com intenção

**Mede:** a imagem prova, mostra ou decora.

**Piso 8:** toda imagem cumpre um papel: mockup do que a pessoa recebe, print de prova real, ou documento do problema. Cada uma responde "por que esta imagem está aqui".

**Reprova:** banco de imagens sorridente; ilustração 3D genérica; pessoa real gerada por IA ou print de depoimento processado por IA, que já reprovam a auditoria por outro motivo ([imagens.md](imagens.md)); imagem grande que empurra o card de preço para fora da tela.

## 6. Movimento que sussurra

**Mede:** o que se mexe, e por quê.

**Piso 8:** a animação existe para guiar o olho, aparece uma vez e não repete. `prefers-reduced-motion` respeitado.

**Reprova:** contador regressivo falso; elemento pulsando em loop; entrada animada em todo bloco; qualquer movimento que segure a leitura do preço.

## 7. Mobile desenhado, não espremido

**Mede:** a seção em 360px de largura.

**Piso 8:** nenhum alvo clicável abaixo de 44px, nenhuma rolagem lateral, e a decisão de layout no mobile é própria, não a versão encolhida do desktop.

**Reprova:** tabela que estoura; dois cards lado a lado num celular; texto de 11px; barra fixa cobrindo o rodapé.

## 8. O invisível caro

**Mede:** o que ninguém elogia e todo mundo sente.

**Piso 8:** contraste AA em todo texto sobre cor, HTML semântico, `:focus-visible` visível, `alt` em toda imagem, zoom liberado, zero erro no console, imagem em WebP com `loading="lazy"` fora da primeira dobra.

**Reprova:** `user-scalable=no`; texto claro sobre fundo claro no selo; erro de console; página acima de 1 MB de imagem; token de cor declarado que nenhum elemento usa.

## Registro

Uma linha por seção, e as notas entram nos metadados da entrega:

```
SECAO           1  2  3  4  5  6  7  8   menor
dobra           9  8  9  9  8  10 9  8   8
prova           8  9  9  8  9  10 8  8   8
...
```

A coluna "menor" é a que decide. Qualquer seção com menor abaixo de 8 volta para a fase 4, e a fase 7 não passa enquanto ela não subir.
