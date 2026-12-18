# Fase 5: Imagens e bundle

Três categorias, três regras diferentes. Confundir as categorias é o erro que transforma uma página honesta numa página falsa.

## Categoria 1: a pessoa real (expert, aluno, cliente)

**Nunca gere por IA. Nunca.**

Foto de pessoa real só vem de foto real. O que se pode fazer é upscale, recorte e conversão. Se a única foto disponível é ruim, use ela pequena, ou não use.

Fontes: site oficial, redes, material de imprensa, arquivo que o expert mandar. Peça direto antes de improvisar.

## Categoria 2: prova social (print de depoimento, captura de resultado)

**Nunca processe por IA, nem para melhorar a resolução.**

Upscale por IA reconstrói pixel, e reconstruir pixel de texto **altera letra**. Alterar letra num depoimento é mudar o que a pessoa disse, ou seja, falsificar prova. O ganho de nitidez não paga o risco.

O que é permitido: recortar (inclusive para remover o nome e o telefone de quem escreveu, por privacidade) e converter para WebP.

Print ilegível não vira legível: vira print que fica de fora.

## Categoria 3: imagem de conceito (cena, ambiente, situação)

Aqui a IA pode trabalhar, com direção. Sem direção, ela devolve banco de imagens, e banco de imagens numa página de tráfego frio entrega que a página é industrial.

Direção que funciona:

- **Nomeie o filme.** Película específica para noite, outra para dia. O nome puxa uma paleta e um grão coerentes.
- **Só luz disponível.** Nada de luz de estúdio, rebatedor ou preenchimento.
- **Enquadramento de mão, fora de centro.** Simetria perfeita é assinatura de IA.
- **Grão visível.**
- **Ninguém posando.** A pessoa está no meio de um gesto, não olhando para a câmera.
- **Bagunça real.** Roupa no chão, caneca usada, cabo torto. Cenário arrumado demais é cenário falso.

Peça o que a cena mostra, não o que ela significa. "Mãe cansada e esperançosa" devolve clichê; "mulher sentada no chão do corredor às 3h, luz do quarto pela fresta da porta" devolve imagem.

## O bundle de entregáveis

O bloco 6 precisa de uma imagem que faça o conjunto parecer muito.

**Monte em HTML responsivo, nunca como imagem chapada.**

Imagem única de bundle é bonita no desktop e inútil no celular: os elementos encolhem juntos, o texto dos módulos fica ilegível, e o celular é a maioria do tráfego. Em HTML, os cards se reorganizam em grade e continuam legíveis em 360px.

Padrão que funciona: grade de módulos que passa de 3 para 2 colunas, grade de bônus que passa de 4 para 2, e um elemento central maior (o formato do produto) ancorando o conjunto.

Se o expert tem foto boa, coloque um cartão pequeno com o rosto dele dentro do bundle: transforma pilha de arquivo em pessoa que acompanha.

## Formato e peso

Tudo em WebP. A página inteira deveria caber em torno de 1 MB de imagem somada.

Confira que toda imagem tem `loading="lazy"` fora da primeira dobra e dimensões declaradas. Sem dimensão, o layout pula durante o carregamento.

**Cuidado ao medir:** contar imagens quebradas sem rolar a página devolve falso positivo, porque as `lazy` ainda nem foram pedidas. Role até o fim antes de contar.

## Gate

`imagens=integras` significa: nenhuma pessoa real gerada por IA, nenhum print processado por IA, e toda imagem citada no HTML existe no disco.
