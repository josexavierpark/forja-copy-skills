# Blueprint (a forma de toda skill de copy gerada)

Derivado da forja-ads refeita em 11/11/2026, depois de um bake-off com teste antes e depois. Aplique ao `SKILL_BRIEF`.

## Topologia

```
nome-da-skill/
├── SKILL.md            roteador curto (até 500 palavras)
├── ESCRITOR.md         cartão do escritor externo (até 70 linhas, sem links)
├── forma.local.json    opcionais da DNA central ligados para o formato + padrões só da skill
├── reference/          uma referência por etapa, carregada sob demanda
│   ├── intake.md       entrevista do modo interativo
│   ├── <etapas de escrita>.md
│   ├── audit.md        scan central + juízos
│   ├── critique.md
│   └── polish.md
├── scripts/            opcional: buscas, medidas próprias do formato
└── banco/ ou swipe/    opcional: matéria-prima própria, lida por script
```

Sem pasta `dna/`: a DNA é a central ([dna-central.md](dna-central.md)).

## O SKILL.md gerado

Do template [SKILL.template.md](../templates/SKILL.template.md), nesta ordem:

1. Frontmatter com `description` só de gatilhos.
2. Identidade em 2 a 4 linhas: que peça, para onde leva, o princípio.
3. Onde está cada coisa (DNA central, forma.local.json, ESCRITOR.md, references, banco).
4. Dois jeitos de rodar: interativo e lote.
5. Tabela do fluxo.
6. Formato de saída.

Fica de fora: linha de preflight declarada, regras repetidas da DNA, ênfase em caixa alta, pares de exemplo do nicho.

## O ESCRITOR.md gerado

Do template [ESCRITOR.template.md](../templates/ESCRITOR.template.md). É o que o DeepSeek, o GPT e o Sonnet em lote leem; precisa bastar sozinho. Descreve o tipo do que se quer (o gesto da CTA, a forma do assunto do e-mail, o tom da pergunta do quiz) sem dar frase pronta.

## As etapas por tipo de peça

| Peça | Etapas de escrita | Recursos que costumam servir |
|---|---|---|
| Anúncio cold | modo, doador do swipe, corpo, gancho por último, CTA de 5 partes | cena, mecanismo nomeado, objeção curta |
| E-mail | ângulo, assunto e primeira linha, corpo, CTA | frase por linha, cena, conector de conversa |
| Quiz | arco de perguntas, resultado, captura, ponte | pergunta concreta, rótulo de diagnóstico |
| Mini-VSL e VSL | lead por último, blocos na ordem do doador, oferta | história com nome, mecanismo, objeção |
| Página de vendas | blocos, prova, oferta, garantia | intertítulo narrativo, prova, ancoragem do dossiê |
| Gancho e lead | 5 a 10 variações de doadores diferentes, testes de gancho | contradição visível, número do dossiê |

A coluna de recursos é ponto de partida: o doador e o formato decidem, e em lote o diretor sorteia 2 ou 3 por brief (regra 3 da DNA central).

Regras transversais:
- A abertura se decide depois do corpo.
- A estrutura vem de um doador ou de uma forma escolhida, nunca de um molde fixo para todas as peças.
- Prova, número e prazo vêm do dossiê; sem dado, marcador.

## Etapas fixas

- **audit**: [audit.template.md](../templates/audit.template.md). Scan central por script com `--local` e os juízos.
- **critique**: [critique.template.md](../templates/critique.template.md). De 6 a 8 heurísticas de julgamento, cada nota com trecho citado.
- **polish**: lapidação de no máximo 10 microedições; termina rodando o scan de novo.

## Modo lote

Toda skill gerada roda em lote sem perguntar. Herda da DNA central: dossiê em tópico seco, teto de repetição (1 em cada 4 peças), scan `--lote --nomes` antes da revisão, e o registro em `vicios-observados.md` ao fechar.
