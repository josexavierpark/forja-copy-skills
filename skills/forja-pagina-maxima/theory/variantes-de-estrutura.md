# Variantes de estrutura

**Tudo neste arquivo é opcional.** A ordem dos 14 blocos continua sendo contrato, e nenhuma variante daqui remove, reordena ou funde bloco. Cada uma troca o **formato interno** de um bloco, ou acrescenta um elemento de navegação.

A skill pergunta cada variante na fase 1 e registra a resposta no bloco `CONFIG`. Quando usuário não escolhe, vale a coluna "padrão do método".

| Variante | Padrão do método | Alternativa |
|---|---|---|
| Bloco 3 | 5 ruminações de dor | 3 mitos com refutação |
| Garantia | dentro do FAQ (bloco 13) | bloco próprio logo após o 9 |
| Botão na dobra | não existe | âncora interna para a oferta |
| Barra fixa de mobile | não existe | âncora interna com o preço de entrada |
| Depoimento sem print | bloco 2 removido | card com nome e horário |

---

## 1. Bloco 3 como mitos

**Ofereça quando** a persona não age por causa de uma crença errada, e não por causa de uma dor mal resolvida. Acontece em saúde, finanças e qualquer nicho onde existe um "eu não posso fazer isso" instalado.

**Formato:** 3 cards. Cada um tem o mito em selo, a crença escrita como a persona a repete, e a refutação em duas linhas abaixo.

**A regra que não muda:** o mito continua sendo escrito no vocabulário dela, em primeira pessoa quando couber. "Quem tem hérnia não pode pegar em peso" é o que ela ouviu e repetiu. "Pacientes com hérnia discal apresentam restrição a cargas axiais" é texto de marca.

**O que se perde:** as 5 ruminações. O bloco de mitos identifica pela crença, não pela dor, e a identificação é mais fria. Quando a oferta tem dor forte e crença fraca, mantenha o padrão.

**Não misture os dois.** Ou o bloco 3 é dor, ou é mito. Os dois juntos viram lista longa e a pessoa para de ler.

## 2. Garantia como bloco próprio

**Ofereça quando** a garantia é o argumento mais forte da oferta, ou quando o preço causa hesitação visível no teste de leitura.

**Onde entra:** logo depois do bloco 9, antes do 10. A garantia responde à objeção no ponto exato em que ela nasce, que é o segundo seguinte a ver o preço.

**Formato:** selo com o prazo, uma frase de reembolso sem jargão, sem botão.

**O que muda no FAQ:** a pergunta de garantia sai do bloco 13, para não repetir. As outras quatro ficam.

## 3. Botão na dobra, e a distinção que o torna possível

A regra do método diz que não existe link de checkout antes do bloco 9. Ela continua inteira.

O que esta variante abre é a distinção entre **âncora interna** e **checkout**:

- **Âncora interna** aponta para o bloco de oferta dentro da própria página. Não abre checkout, não sai do site, não pula construção nenhuma. Só encurta o caminho de quem já se decidiu.
- **Checkout** abre o pagamento, e continua proibido antes do bloco 9.

**Formato:** botão na dobra com CTA em primeira pessoa, e logo abaixo o microcopy com o preço de entrada: *"Acesso vitalício a partir de R$ 27"*.

Esse microcopy é obrigatório quando a variante está ligada. O botão promete que existe preço; a linha abaixo diz qual é. Botão de dobra sem o preço vira suspense, e suspense em tráfego frio custa scroll.

## 4. Barra fixa de mobile

**Ofereça quando** a página passa de 6.000 px no mobile, ou quando usuário quer um ponto de retorno permanente à oferta.

**Formato:** barra no rodapé da viewport, só no mobile, com o texto *"Ver planos a partir de R$ 27"* ou *"Ver o valor"*, apontando para a âncora da oferta.

**As três regras:**

1. Nunca carrega link de checkout. Sempre âncora interna.
2. Some quando o bloco de oferta entra em tela, para não competir com o card.
3. Não empurra o rodapé. Reserve o espaço dela no `padding-bottom` do `body`.

**O que ela substitui:** boa parte do trabalho do bloco 12. O bloco 12 continua existindo, porque quem lê no desktop não tem a barra.

## 5. Depoimento com horário

**Ofereça quando** o usuário tem o texto do depoimento e não tem o print, e a regra de nunca inventar prova continua valendo integralmente.

**Formato:** card com estrelas, o texto do depoimento na íntegra, nome e horário no rodapé do card.

**O que o horário faz:** dá textura de mensagem recebida sem falsificar uma captura de tela. É honesto porque não afirma ser um print. É útil porque a página deixa de parecer que escreveu os próprios depoimentos.

**O que continua proibido:**

- Inventar o depoimento. O texto tem que ser real, palavra por palavra.
- Inventar o nome. Nome real, ou primeiro nome e inicial, ou o nome que a pessoa autorizou.
- Gerar foto da pessoa por IA.
- Processar um print real por IA para "melhorar" a letra.

**Se não existe depoimento real, o bloco 2 sai.** Esta variante resolve a falta do print, não a falta da prova.
