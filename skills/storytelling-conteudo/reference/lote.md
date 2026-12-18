# Lote pelos três escritores (forja-tripla)

Para mais de 3 peças de uma vez, o Claude dirige e três modelos escrevem: Claude Sonnet 5.5, DeepSeek Flash e GPT-5.6 Sol (esforço low). O fluxo, os scripts e os gotchas são os da `forja-tripla`; aqui fica só o que é desta skill.

## Dossiê seco

Fatos da marca e do público em tópicos, sem frase pronta: quem fala, para quem, dores e situações reais no vocabulário do público, frase de assinatura (se houver), o que nunca dizer. Fato de saúde ou ciência só se o usuário deu, e com a fonte.

A história pessoal e as credenciais de quem fala vão numa seção marcada "só quando o brief pedir". No teste de 20/11/2026, sem essa marca, a mesma frase da história da porta-voz entrou em 3 de 6 peças (gotcha da tripla: fato no dossiê vira cauda repetida).

## Um brief por peça

Cada brief cruza, sem repetir a combinação no lote:

| Eixo | De onde vem |
|---|---|
| Formato e tamanho | Carrossel de N slides, legenda, Reels ou stories |
| Sentimento e tipo | [sentimentos-e-tipos.md](sentimentos-e-tipos.md) |
| Mensagem e ângulo | O Plano da peça ([plano.md](plano.md)) |
| Estrutura | `python3 scripts/template.py T###` colado no brief: só a estrutura, nunca o exemplo do curso |
| Doador do gancho | `python3 scripts/doador_org.py ...`: o hook original e a tradução, um doador diferente por brief |
| Convite final | Um gesto por brief, em rodízio: salvar, mandar para alguém, comentar uma palavra, seguir para a continuação |

O template e o doador mudam de brief para brief: é isso que impede o lote de sair com a mesma abertura e o mesmo esqueleto.

## config.sh

```bash
SKILL=storytelling-conteudo
DOSSIE="/caminho/absoluto/DOSSIE-marca.md"
FORMATO_BASE="carrossel de Instagram com storytelling, texto slide a slide"
EXTRA="só fatos do dossiê; gancho modelado do doador do brief; nada de venda"
```

Os scripts da tripla mandam o `ESCRITOR.md` desta skill aos escritores externos. O Sonnet roda como subagente lendo o mesmo `ESCRITOR.md`, o dossiê e o brief.

## Depois de escrever

1. Scan do lote: `python3 ~/.claude/skills/forja-skill/dna/scan_forma.py <pasta>/{sonnet,deepseek,sol} --local ~/.claude/skills/storytelling-conteudo/forma.local.json --lote`.
2. Juízos do [audit.md](audit.md), peça por peça, com atenção ao gancho modelado e ao clone de exemplo.
3. Entregável: um .md com as peças agrupadas por formato, marcando escritor, template e doador de cada uma.
