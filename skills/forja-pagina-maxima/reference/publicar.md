# Fase 10: Publicar e verificar

## A arquitetura: um subdomínio, muitas páginas

Cada página vira uma pasta, e a pasta é a URL.

```
lp.<dominio>/<slug-da-oferta>/
lp.<dominio>/<outra-oferta>/
```

**Por que não um subdomínio por página:** cada um cobra pedágio próprio, com DNS, certificado, configuração de segurança e domínio novo para cadastrar no rastreamento. Em seis meses são seis lugares para lembrar de corrigir. Com um subdomínio só, a configuração acontece uma vez e a décima página custa o mesmo que a segunda.

O ganho de rastreamento também é real: todas as páginas sob o mesmo domínio permitem um container só, e o cookie atravessa as páginas sem o navegador tratar cada uma como site diferente.

## Estrutura no servidor

```
/home/<usuario>/paginas/lp/       <- raiz do subdomínio, FORA do public_html
    .htaccess       regras que descem para todas as páginas
    robots.txt      Disallow: /
    index.html      página neutra, evita 403 na raiz
    <slug>/
        index.html
        img/
```

**As regras ficam na raiz.** O servidor aplica o `.htaccess` de uma pasta a tudo abaixo dela, então HTTPS, cache, compressão e cabeçalhos descem sozinhos para cada página nova. Não existe `.htaccess` dentro das pastas das páginas.

Base pronta em [templates/](../templates/): `htaccess-raiz`, `robots.txt`, `index-neutro.html`. Empacote os três num zip separado, que sobe uma vez só.

## Fora do public_html, sempre

Se a raiz do documento cair dentro do `public_html`, dois problemas aparecem juntos:

1. **A página ganha duas URLs.** O mesmo conteúdo responde em `lp.<dominio>/<slug>/` e em `<dominio>/lp/<slug>/`. Duas URLs para a mesma oferta dividem os dados da campanha.
2. **O CMS do site principal atrapalha.** O `.htaccess` do WordPress manda tudo que não é arquivo existente para o `index.php`. Um plugin de redirecionamento ou uma mudança de permalink e a página começa a dar 404 sem motivo aparente.

**Teste que prova que ficou certo:** `<dominio>/lp/<slug>/` tem que responder 404.

## Ordem dos passos (a ordem importa)

1. **Criar o subdomínio** no cPanel, desmarcando "compartilhar raiz de documentos" e apontando para a pasta fora do `public_html`. O campo da raiz começa a partir da home: escreva `paginas/lp`, sem `/home/<usuario>/` na frente.
2. **AutoSSL agora, com a pasta ainda vazia.** A autoridade certificadora valida buscando um arquivo temporário por HTTP, e a pasta vazia não tem nada que atrapalhe. Se você subir os arquivos antes, o `.htaccess` passa a forçar HTTPS e a página fica com aviso de segurança até a emissão sair.
3. **Subir a base** do subdomínio e extrair. Uma vez só.
4. **Subir a página** e extrair. O zip cria a pasta sozinho.
5. **Apagar os zips** do servidor.

Ligue "mostrar arquivos ocultos" no gerenciador antes do passo 3, senão o `.htaccess` sobe e fica invisível.

## Se o cPanel já criou arquivos na pasta

Subdomínio novo costuma nascer com `.htaccess`, `.user.ini`, `php.ini` e `cgi-bin`. Renomeie o `.htaccess` do painel antes de extrair o seu, para preservar a configuração de PHP. Os outros ficam onde estão: o servidor já os bloqueia por URL.

## Decisões embutidas nos templates

**Subdomínio inteiro com `noindex`.** Aqui rodam variações de oferta e preços de teste. Preço de teste indexado vira resultado público fora do contexto do funil e sobrevive ao fim da promoção; LPs quase iguais só somam páginas rasas ao domínio; duas versões da mesma oferta competem entre si. Tráfego pago roda igual com `noindex`.

**CSP escrita e comentada.** CSP ativa bloqueia em silêncio qualquer domínio fora da lista. Numa página de tráfego pago, o dia em que entrar um pixel novo ele para de disparar sem erro visível e a campanha roda às cegas. Ligue só quando a lista de ferramentas estiver estável.

**Exceção de `/.well-known/` no redirecionamento para HTTPS.** É onde a renovação do certificado deixa o arquivo de validação, e ela acontece por HTTP. Sem a exceção, a renovação passa a depender do certificado antigo ainda estar válido, e no dia em que não estiver ela falha calada.

## Verificação

```bash
~/.claude/skills/forja-pagina-maxima/scripts/verificar.sh https://lp.<dominio>/<slug>/
node ~/.claude/skills/forja-pagina-maxima/scripts/verificar.mjs https://lp.<dominio>/<slug>/
```

O primeiro checa resposta, cabeçalhos, tipo das imagens, redirecionamento e exposição de arquivo. O segundo abre a página de verdade em três telas e conta imagem quebrada, rastreamento ativo, botões, preço e rolagem lateral.

**Role a página antes de contar imagem quebrada.** Sem rolar, as `lazy` nem foram pedidas e o número vem falso.

## Rastreamento

O código do container entra no `<head>` logo depois do `charset` e do `viewport`, e o `noscript` é a primeira linha do `<body>`.

Se o rastreamento for server-side em domínio próprio, aponte o `preconnect` para esse domínio, e não para o do fornecedor. Confira no fim quais tags realmente dispararam: container carregado não significa tag disparada.
