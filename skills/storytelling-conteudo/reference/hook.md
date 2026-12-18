# Gancho (modelado de um doador real)

No método, o título é o ângulo. A redação final sai agora, com corpo e final prontos, e copia a forma de um gancho que já parou a rolagem: um vídeo do swipe de orgânicos (código ORG). Gancho com a forma de um doador real venceu, nos testes do usuário, o gancho gerado por estrutura; cena, diálogo e pergunta concreta venceram apresentação pessoal.

## Procedimento

1. Releia o ângulo do Plano e o final da peça.
2. Busque doadores:
   ```
   python3 scripts/doador_org.py --nicho "<nicho mais próximo>" -n 8
   python3 scripts/doador_org.py --hook "Pergunta" -n 8      # ou Confissão, POV, Descoberta, Diálogo
   ```
   Nicho igual ajuda, mas a forma pesa mais que o assunto: um doador de outro nicho com a abertura certa serve. Fuja dos marcados `[fraco: apresentação pessoal]`.
3. Escolha 1 doador e anote no Plano: `Doador: ORG-###`.
4. Modele: mesma sintaxe, mesmo ritmo, mesmo tamanho e o mesmo jeito de abrir (cena, diálogo, pergunta, confissão, descoberta). Todo o conteúdo é da marca. O doador em inglês empresta a forma, não a frase traduzida.
5. Escreva o gancho final e 2 alternativas de doadores diferentes, para teste.
6. Confira: o corpo cumpre o que o gancho promete? Senão, mude o gancho, nunca o fato.
7. Ajuste o resto da abertura: no carrossel, o subtítulo com o convite para deslizar; no Reels, o texto da tela.

## Por formato

| Formato | Onde entra o gancho |
|---|---|
| Carrossel | Título da capa (slide 1). Texto de capa é curto: corte o doador para caber de longe |
| Legenda | Primeira linha, a que aparece na prévia do feed |
| Reels | Fala dos primeiros 3 segundos + texto na tela |
| Stories | Primeiro story, com a enquete ou a pergunta que abre a curiosidade |

## Integração opcional

| Formato | Skill | Para quê |
|---|---|---|
| Reels | `hooks-nativos` | Variações de gancho falado com texto na tela |
| Reels | `fala-simples` | Deixar o roteiro no registro falado |

O que vier delas passa pelo audit da skill antes de entrar na peça.

## Saída

```
GANCHO
Doador: ORG-### (hook original: "...")
Escolhido: [gancho]
Alternativas: [2, com o ORG de cada uma]
Promessa que o corpo cumpre: [uma linha]
```
