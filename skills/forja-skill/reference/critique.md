# Critique da skill gerada

Avalia a skill, não o copy: ela segue o blueprint e vai produzir peças limpas e variadas nos escritores reais? Roda depois do `verificar_skill.py`; o que o script mede não entra aqui. Cada nota de 0 a 4 vem com o trecho da skill que a justifica.

| # | Heurística | 0 | 4 |
|---|---|---|---|
| 1 | Cartão do escritor | o ESCRITOR.md repete o roteador ou dá frases para copiar | basta sozinho e descreve o tipo do que se quer |
| 2 | Description | resume o fluxo | só gatilhos, PT e EN |
| 3 | Etapas sob medida | genéricas | batem com o tipo de peça do brief |
| 4 | Estrutura variável | molde fixo para todas as peças | a estrutura vem de doador ou forma escolhida por peça |
| 5 | Recursos como cardápio | lista obrigatória | recursos por formato, sorteáveis em lote |
| 6 | Fatos | exige prova ou urgência sem dado | dado do dossiê ou marcador |
| 7 | Modo lote | só sabe conversar | roda sem perguntar e mede repetição |
| 8 | Linguagem | ênfase e ameaça | frases declarativas com motivo |

Ação: abaixo de 20 de 32, refazer as partes fracas antes do teste; de 20 a 26, consertar até 3 pontos; acima, seguir para o teste.

Red flags, uma linha cada:
- **Brief esparso:** a skill despeja copy genérica ou pede o que falta?
- **Lote de 12 peças:** algo na skill faria todas saírem com a mesma abertura, o mesmo recurso ou a mesma CTA?
- **Escritor externo:** o DeepSeek, lendo só o ESCRITOR.md, sabe o destino, os fatos que pode usar e o que é proibido?

Saída: `CRITIQUE_SKILL X/32 · correções: [até 3, com o trecho]`.
