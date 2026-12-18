# Fase 4: Direção de design

Só entra depois do craft. Design que nasce antes da copy passa a mandar na copy, e a estrutura de 14 blocos deixa de ser contrato.

Quando a copy já vem pronta do usuário, esta fase continua igual, com as três ferramentas e o piso 8. O que muda é a fase 1 e o que trava a auditoria ([so-design.md](so-design.md)).

O princípio do método continua valendo: estética serve à conversão. A skill não troca isso por beleza. Ela impede que a página tenha **cara de template**, que é um problema diferente de ser feia.

## As três ferramentas, e o papel de cada uma

| Ferramenta | Papel |
|---|---|
| skill **frontend-design** | gosto e ponto de vista; os defaults de IA a evitar |
| skill **ui-ux-pro-max** | dados: paletas, pares de fonte, regras de UX |
| **checklist dos $10k** ([checklist-10k.md](checklist-10k.md)) | o piso: oito eixos, nota por seção, refaz abaixo de 8 |

Nenhuma substitui a outra. Rode as três.

## Tokens novos a cada oferta

**Não reaproveite a paleta da página anterior.** Páginas que saem do mesmo molde ficam reconhecíveis como do mesmo molde, e isso é exatamente o que denuncia produção industrial para quem já viu a anterior.

O que se reaproveita é o método de montar o sistema, não o sistema:

1. **Fixe o assunto.** Que sensação física a oferta resolve? Ela vira a cor dominante.
2. **Três cores com papel declarado.** Uma carrega o problema, uma carrega a solução (costuma ser o nome do mecanismo), uma é só ação e aparece nos dois botões e em mais nada.
3. **Três papéis tipográficos, não três fontes bonitas.** Uma de display com personalidade, uma de corpo escolhida por legibilidade, uma monoespaçada só para número e dado. Número em fonte de corpo some.
4. **Uma assinatura visual** que se repete e que a página anterior não tinha.

## Os três defaults de IA a evitar

Se a página cair em um destes, refaça o sistema de tokens:

- creme com serifada e terracota
- quase-preto com verde ácido
- jornalão com fio de cabelo e muito branco

## Padrões condicionais, ligados pelo CONFIG

Desenhe só o que a fase 1 ligou. Nenhum destes é default.

### Par de cards de plano

Grid de dois no desktop, empilhado no mobile com o premium **abaixo** do essencial, porque quem rola até o fim do card barato chega no caro com o preço do barato ainda na memória.

A hierarquia se faz por três coisas, e nenhuma delas é tamanho:

| Elemento | Essencial | Premium |
|---|---|---|
| borda | neutra | na cor de ação |
| selo | nenhum | "mais escolhido" ou equivalente verdadeiro |
| botão | fantasma, contorno | sólido, preenchido |

Cards do mesmo tamanho. Aumentar o premium desequilibra a comparação e a pessoa desconfia do arranjo.

A diferença entre os planos precisa ser legível em três segundos. Se o leitor tem que comparar duas listas item a item, o premium abre com uma linha do tipo "tudo do essencial, mais" e lista só o que é dele.

### Barra fixa de mobile

- Só no mobile, ancorada no rodapé da viewport.
- Carrega o preço de entrada no texto.
- Aponta para a âncora da oferta, nunca para o checkout.
- Some quando o bloco de oferta entra em tela.
- O `body` reserva o espaço dela em `padding-bottom`, para não cobrir o rodapé.

### Botão na dobra

Mesmo tratamento visual do botão do bloco 9, com o microcopy do preço de entrada logo abaixo. Sem o microcopy, ele vira suspense.

### Bloco de mitos

Três cards de largura igual, selo do mito em cor de alerta que **não** seja a cor de ação, e a refutação em peso menor. A cor de ação continua aparecendo só nos botões.

### Garantia como bloco

Selo com o prazo, fundo que contrasta com o bloco 9 logo acima, e nenhum botão dentro. O bloco existe para baixar a guarda, e botão ali compete com o card de preço.

## Medição antes de fechar a fase

- contraste AA em todo texto sobre cor
- zero alvo clicável abaixo de 44px
- zero token órfão (cor declarada que nenhum elemento usa)
- nota do checklist dos $10k por seção, nos oito eixos, refazendo o que ficar abaixo de 8 ([checklist-10k.md](checklist-10k.md))
- sob escada: os dois cards com a mesma altura de card em 360px, sem um deles cortando texto
- com barra fixa: o rodapé visível por inteiro com a barra na tela

Registre a nota de cada seção: a fase 7 confere de novo, na página final, e seção abaixo de 8 reprova a auditoria ([audit.md](audit.md)).

## Arco visual

A página tem 14 blocos e uma temperatura só é erro. Leve o visual do problema até a solução: os primeiros blocos carregam a cor do problema, os últimos carregam a da solução. O leitor sente que avançou mesmo antes de ler.
