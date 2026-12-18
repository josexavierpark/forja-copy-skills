# Etapa 5: Authoring pass (regras de autoria de skill)

Regras da `writing-skills` adaptadas ao domínio de copy. Aplique este passo depois do scaffold, antes do test-harness. Corrige os vícios mais comuns de skill mal escrita.

## Regra 1: o campo `description` (a mais importante)

O `description` descreve SÓ condições de gatilho. Nunca resume o workflow.

Testes da Anthropic mostraram que quando a descrição resume o processo, o modelo segue a descrição em vez de ler a skill inteira. Uma descrição que dizia "code review between tasks" fez o modelo rodar UMA review quando a skill mandava DUAS.

```yaml
# RUIM (resume o processo, o modelo pula a skill)
description: Use para criar anúncios - faz intake, retrieval, craft, hook, critique

# BOM (só gatilhos)
description: "Use when the user wants to create cold-traffic ads. Triggers PT: criar anúncio, copy de anúncio frio. Triggers EN: cold traffic ad, organic ad."
```

Checklist do `description`:
- [ ] Começa com "Use when…" e lista gatilhos/sintomas
- [ ] Escrito em 3ª pessoa (entra no system prompt)
- [ ] Gatilhos em PT e EN
- [ ] NÃO resume as fases do workflow
- [ ] Dentro de 1024 caracteres no total do frontmatter

## Regra 2: orçamento de tokens

- SKILL.md gerado: alvo < 500 palavras de corpo (fora frontmatter). Verifique:

```bash
wc -w <path>/SKILL.md
```

- Detalhe pesado vai pra `reference/`, não pro SKILL.md.
- Cada referência de fase: foco numa fase só.
- A DNA não é copiada nem repetida: a skill aponta para a DNA central (ver [dna-central.md](dna-central.md)).

## Regra 3: divulgação progressiva

- SKILL.md é roteador curto: onde está cada coisa, os dois jeitos de rodar, a tabela do fluxo e a saída. Nada de detalhe de etapa.
- Uma referência por fase, carregada sob demanda.
- Referências de um nível só. Nunca SKILL → ref-A → ref-B aninhado.
- Nunca force-load com `@path`. Use links markdown ou nome da skill.

## Regra 4: nomenclatura

- Nome com letras, números e hífen. Sem parênteses, sem maiúscula, sem espaço.
- Nome diz o que faz, orientado a ação ou objeto claro. Evite "helper", "utils", "geral".
- Arquivos de fase: nome da fase (`intake.md`, `craft.md`, `critique.md`).

## Regra 5: estrutura mínima do SKILL.md gerado

Confira que o SKILL.md gerado tem, na ordem:

1. Frontmatter (name, description, user-invocable)
2. Identidade em 2 a 4 linhas
3. Onde está cada coisa (DNA central, forma.local.json, ESCRITOR.md, references, banco)
4. Dois jeitos de rodar (interativo e lote)
5. Tabela do fluxo
6. Formato de saída

E ao lado do SKILL.md: o `ESCRITOR.md` e o `forma.local.json`.

## Regra 6: a skill aplica a DNA nas próprias mensagens

A skill gerada deve respeitar a DNA não só no copy que produz, mas nas mensagens que manda pro usuário. Sem em-dash, sem "não é X é Y", sem clichê de IA, PT-BR acentuado. Adicione isso aos "princípios operacionais" da skill gerada.

## Regra 7: linguagem declarativa com motivo

Escreva cada regra como frase declarativa, com o motivo ao lado: "Sem travessão: o leitor brasileiro associa a texto de IA." Sem caixa alta, sem "regra suprema", "inviolável" ou ameaça. Motivo: os modelos atuais seguem instrução ao pé da letra; ênfase em excesso faz a regra ser aplicada com rigidez fora do lugar, e o motivo ajuda o modelo a acertar os casos que a lista não cobre.

## Regra 8: exemplos

- Nenhuma frase pronta do nicho da skill no SKILL.md nem no ESCRITOR.md: a regra descreve o tipo do que se quer. Exemplo que chega ao escritor vira clone no lote.
- Se ilustrar for indispensável, use outro nicho e marque "não copie".
- Todo exemplo marcado como BOM, GOOD ou Certo passa no scan central. O `verificar_skill.py` confere.

## Anti-padrões (rejeite no authoring pass)

- `description` que resume o workflow.
- SKILL.md inchado com detalhe de fase que devia estar em reference.
- Exemplo multi-idioma diluído. Um exemplo excelente bate cinco medianos.
- História narrativa de sessão ("na sessão de ontem encontramos…"). Padrão reutilizável, não causo.
- Referência aninhada em mais de um nível.
- DNA copiada para dentro da skill, ou regras da DNA repetidas no SKILL.md.
- Linha de preflight declarada no lugar de um script que verifica.

## Saída do authoring pass

```
AUTHORING_PASS:
  description: ok (só gatilhos, PT+EN, 3ª pessoa)
  tokens: <N> palavras no SKILL.md (alvo <500)
  naming: ok
  estrutura: 6 partes + ESCRITOR.md + forma.local.json
  linguagem: declarativa, sem ênfase em caixa alta
  exemplos: nenhuma frase do nicho; BOM passam no scan
  anti_padroes: nenhum encontrado
```
