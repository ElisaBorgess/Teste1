# Costura no Lovable: registro
Projeto: https://lovable.dev/projects/3109c5df-8461-4dd8-936d-5d6fe3f0dbbf (não publicado)

- 30/12 Parte 1 (12,1 créditos): login por código, tabelas com segurança por linha, entrada com nome e personagem, perfil com colcha.
- 30/12 Parte 2 (20 créditos até a pausa): Hoje, Criar e Ideias. Testes de F96, F10, F04 e 375px passaram, segundo o Lovable. Pausa automática por gasto de 20 créditos, só liberada no editor.
- 30/12 Parte 2 concluída. Conta de teste e dados apagados (conferido no banco). Não testado: chegada real do código por e-mail e recuperação do texto após queda de conexão.
- 31/12 Parte 3 concluída (26,5 créditos): Aprender (Formações, 30 dias, Caderno, Começar escondido, Leituras) e /gerenciar só para admin. 18 testes passaram, segundo o Lovable, inclusive queda de internet. Banco conferido: sem conta, papel ou dado de teste; 3 formações e 9 aulas em rascunho.
- 31/12 Consertos de login (5,9 + 7,5 créditos): link em vez de código, com /entrar/confirmar; erro "claro is not a function" ao desenhar a grade de personagens (o parâmetro claro é uma função, não booleano); gravações da entrada em ordem. Entrada completa testada com conta nova em 375px e 1280px.
- A prévia é privada (401 fora do Lovable): não abre no navegador interno do iPhone.
- Total: 77,3 créditos.
- Para ter código no lugar do link: domínio próprio de e-mail.
- Não testado: reprodução real de YouTube, Vimeo e Panda.
- 31/12 Elisa entrou, fez a entrada e abriu a área de cadastro. Papel admin em duas contas, a pedido.
- Próximo: revisão das telas pela Elisa, ajustes em um pedido só, depois Kiwify e bloqueio de quem não comprou.
- Antes de publicar: config.modo_teste = false, webhook da Kiwify.
- 31/12 Parte Kiwify, Acessos e privacidade pronta (16,2 créditos, total perto de 93,5). 21 testes passaram, segundo o Lovable. Falta o segredo KIWIFY_WEBHOOK_TOKEN, responsável e contato.
- 31/12 Pedida a última parte: acesso de 1 ano e página de vendas em "/" (texto em pagina-de-vendas.md).
- Imagem do produto para a Kiwify: produtos/costura/imagens/costura-produto-quadrada.png.
- 31/12 Acesso de 1 ano e página de vendas prontos (12,5 créditos, total perto de 106).
- 31/12 PUBLICADO em https://usecostura.lovable.app, com autorização da Elisa. modo_teste = false (só entram admins e e-mails liberados). link_compra vazio: "As vendas abrem em breve". Testado de fora: páginas abrem, demonstração funciona, sem rolagem lateral em 390px, sem login vai para /entrar.
- Endereço do aviso da Kiwify: https://usecostura.lovable.app/api/public/kiwify (responde 503 até o segredo KIWIFY_WEBHOOK_TOKEN existir).
- Pedidos ajustes finais: altura de linha dos títulos, ilustrações em "Como funciona", compra de quem estava bloqueada à mão.
- 31/12 Ajustes finais prontos (5,9 créditos, total perto de 112) e republicados. 23 testes passaram, segundo o Lovable. Na Kiwify o token do webhook já vem pronto (campo cinza): copiar para o segredo KIWIFY_WEBHOOK_TOKEN no Lovable.
- 31/12 Kiwify ligada: token reconhecido (sem assinatura responde 401) e aviso de teste de compra aprovada liberou 1 ano. Registro de teste apagado. Contato e responsável preenchidos na privacidade.
- Checkout: https://pay.kiwify.com.br/IDTDQQ2 . Em 31/12 mostrava "You need to complete your registration before you can start selling": falta a Elisa completar o cadastro na Kiwify. link_compra segue vazio até lá.
- 01/01 Conta da Kiwify trocada pela do CPF da Elisa. Checkout valendo: https://pay.kiwify.com.br/rNVuUcS (o IDTDQQ2 foi abandonado). Token novo, republicado, aviso de teste liberou 1 ano, registro de teste apagado.
- 01/01 VENDAS ABERTAS: link_compra preenchido. Ainda não houve compra real nem teste de reembolso vindo da Kiwify.

## 01/01/2027: página de vendas em site separado
- Pedido da Elisa: vendas e sistema em endereços diferentes, para ninguém cair no lugar errado.
- Vendas: https://acostura.lovable.app (projeto "Costura Vendas", 71d033ca-6c3c-4e0b-a6b7-9bb16492057e). É um HTML pronto, sem banco e sem login. Fonte em `produtos/costura/pagina/base.html`; gerar o pacote com `empacotar.py SITE TEXTO_CONTATO PASTA_TESTE`.
- Sistema: https://usecostura.lovable.app, só login e sistema. "/" leva ao login, "/conhecer" leva ao site de vendas.
- O link de compra da página nova está escrito no HTML (pay.kiwify.com.br/rNVuUcS). Se mudar na Kiwify, mudar também em base.html.

## 01/01/2027: teste de usuária (Claude no Chrome)
- Confirmados no código e enviados para correção: Editar perfil não abre, Sugerir um começo apaga o texto, cards espremidos no quadro, falta "Novo vídeo", rolagem até as ideias, aviso ao avançar vazio, voltar etapa, renomear vídeo, ajuda do chat, texto em tela cheia, Aprender abrindo em aulas vazias, texto da vitrine, respiro, Ç, visualizações e Guardar vazio.
- /gerenciar: o servidor devolve "não encontrada" para quem não é admin (conferido no código, falta testar com conta de aluna).
- Não feito: juntar as abas Primeiras frases e Legendas dentro do Criar. É decisão da Elisa.
- Publicado em 01/01/2027, commit 57e5c77 (9,7 créditos). Os 25 testes do Lovable passaram. Falta conferir com login as telas internas.
- Compra real de teste em 01/01/2027: a Kiwify avisou a compra e o sistema liberou o acesso; 7 minutos depois veio o reembolso e o acesso foi bloqueado sozinho. Login por e-mail também funcionou. kiwify_produto_id preenchido com o código da Costura: outros produtos da conta são ignorados. Se o produto for recriado na Kiwify, trocar esse código em config.
