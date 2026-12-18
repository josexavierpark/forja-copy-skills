# Triagem: rota de entrada e nível de mecanismo

Primeira etapa do modo forjar. Uma tela só. Infere o que der do que o usuário já disse e pergunta no máximo 3 coisas. Se duas fontes se contradizem (prazo, preço, nome), vale a mais recente do expert; sem como saber, o conflito vira uma das 3 perguntas. Sai com a rota, o nível de mecanismo, o molde da solução e a lista do que fica condicional. O usuário confirma antes da coleta.

## 1. As coordenadas

| Coordenada | Opções |
|---|---|
| Produto e promessa | uma frase |
| Tipo de produto | nutra / método ou curso / desafio / app ou ferramenta / serviço / oportunidade de renda |
| Material disponível | aulas, página, VSL própria, entrevista, nada |
| Expert | existe e assina embaixo? |
| Oferta de referência | código do swipe, URL ou nenhuma |
| Peça de destino | VSL longa fria / mini-VSL pós-quiz / página low ticket / carta / quiz |
| Ticket | low (até R$ 197) / médio (até R$ 997) / high (acima) |

## 2. A rota de entrada

| Rota | Quando | De onde vem a substância |
|---|---|---|
| **A · Material** | existe aula, página, VSL ou transcrição do expert | do material; o swipe dá o mapa de mercado e o molde |
| **B · Semeada pelo swipe** | não há material, mas há produto ou ideia | da entrevista curta (7 perguntas, em coleta.md) e da pesquisa; o swipe dá mercado e forma |
| **C · Concorrente âncora** | há uma oferta de referência para superar | do expert, com a âncora dissecada como mapa; se a âncora não estiver no swipe, catalogue antes com a swipe-vsl |
| **D · Conversa** | o usuário quer ir campo a campo | o modo antigo (`/forja-oferta conversa`) |

## 3. O nível de mecanismo

Começa em **N1**. Cada "sim" abaixo sobe um nível, até N3. O teto vem por último e vence a soma.

| Nível | O que entra |
|---|---|
| **N1 · Par acreditável** | Ação Acreditável e Solução Acreditável com os 3 testes; uma frase de por que o que o público tentou falhou; 5 a 8 pontos lógicos (a gradualização do 03); prova calibrada. Sem mecanismo nomeado |
| **N2 · Mecanismo enxuto** | N1 + crenças falsas e tentativas frustradas (camadas 4 e 5 do 06) + bloqueio em uma frase; metáfora opcional; a solução como método em passos que espelham as causas |
| **N3 · Completo** | as 5 camadas do 06 com os amplificadores e as 3 camadas do 07; nova oportunidade expandida em mercado saturado |

Sobe um nível para cada "sim":
1. O público já tentou três ou mais soluções e desconfia de promessa (falsas soluções do 02, ou o swipe mostra várias ofertas iguais no subnicho)?
2. O mercado está sofisticado: 5 ou mais concorrentes rodando a mesma promessa com mecanismo nomeado (busca no swipe de anúncios com `--min-dias 10` e as VSLs do subnicho)?
3. A peça é VSL longa para tráfego frio? (Conta: VSL de 8 minutos ou mais vista direto do anúncio. Não conta: mini-VSL depois do quiz, que já fez o diagnóstico.)
4. A promessa não se sustenta sem um porquê?

Fica em N1 quando o público já conhece o problema e só compara saídas (renda, oportunidade, habilidade) ou quando o quiz antes da peça já fez o diagnóstico.

**Teto (vence a soma):** sem mecanismo natural do expert ou do produto (00A, frente 5), não passa de N2. E mesmo com ele, só sobe para N3 se a raiz histórica e a sexy cause puderem vir do material ou da pesquisa; se teriam de ser inventadas, fica em N2. A lacuna vai para PENDÊNCIAS como prova a buscar.

## 4. O molde da solução (07) pelo tipo de produto

| Tipo | Molde |
|---|---|
| Nutra | ingrediente protagonista, superestrutura de autoridade, nutrientes ativos (o 07 como está) |
| Método, curso, desafio | peça protagonista (a técnica ou a etapa que destrava), etapas (2 a 4) que espelham as causas, prova demonstrativa; superestrutura = a história do expert |
| App ou ferramenta | a função que executa a Ação Acreditável, o que ela faz no lugar da pessoa, prova de uso |
| Oportunidade de renda | critérios da oportunidade superior contra as alternativas (03, caminho 2), desqualificação das outras, prova de resultado |

## 5. O que fica condicional

| Peça | Roda quando |
|---|---|
| 04 Pergunta paradoxal | há um grupo contraexemplo real ou a lead vai ser de paradoxo |
| Inimigo comum | o nicho pede vilão; em nicho sensível ou dor física, intensidade zero é permitida |
| 08 Nome chiclete | N2 ou N3 e o mecanismo vai para os anúncios; o teste seco vai para PENDÊNCIAS |
| 10 Big Offer completa | ticket médio ou alto; em low ticket, a oferta é produto + 1 a 3 bônus + garantia simples (7 a 30 dias, sem garantia dupla nem estendida), ou a escada de dois planos |
| 12 e 13 | a saída é carta ou página; para VSL e mini-VSL, a saída é o ONE-PAGER |
| Histórias (background, emotional, discovery) | o porta-voz viveu o problema ou há caso real; em mini-VSL pós-quiz, só a que couber |

## 6. Saída da triagem

```
Rota: A | B | C
Nível de mecanismo: N1 | N2 | N3 (motivos: ...)
Molde da solução: nutra | método | app | oportunidade
Peça de destino: ...
Condicionais ligados: ...
Perguntas em aberto: (no máximo 3)
```

Grave em `00-STATUS.md` como a primeira decisão, com a data.
