# Guia de construção da Costura

Estudo feito em 30/12/2026 nas fontes oficiais. Ler antes de cada etapa da construção. Limites e preços mudam: conferir de novo antes de vender.

## 1. Lovable
- Um saldo só paga construção e funcionamento (banco, rede, código). Hospedar é grátis. Há 20 créditos por mês só para o banco e servidor, oferta temporária segundo a própria página.
- Modo plano custa 1 crédito por mensagem, mais pesquisa se houver. Modo construção cobra pela complexidade. Aviso automático quando uma mensagem passa de 20 créditos.
- Créditos mensais do plano valem 2 meses, os avulsos 12 meses, os de bônus dependem da oferta. A data de cada lote aparece em Plans & credit usage.
- Domínio próprio e retirada do selo do Lovable: só em plano pago.
- A região do banco não muda depois de criada. Escolher Americas.
- Instruções do projeto: até 10.000 caracteres. Guardar ali visual, vocabulário e regras.
- Construir por partes, com texto real. Definir o visual antes. Um bloco, revisar, seguir.

## 2. Entrada e dados
- Código por e-mail já vem ligado por padrão (6 a 8 dígitos). Configurar envio por domínio próprio antes do lançamento: o remetente compartilhado tem limite rígido e cai mais em spam.
- Toda tabela com dado de compradora: segurança por linha ligada, regras separadas para ler, criar, editar e apagar, sempre comparando com a pessoa logada. Índice na coluna do dono.
- A tela nunca decide segurança. Quem tem acesso pago é conferido no servidor.
- Testar com duas contas: uma não lê, não edita e não apaga nada da outra.

## 3. Kiwify
- Eventos: `order_approved` libera, `order_refunded` e `chargeback` bloqueiam.
- Conferir a assinatura (HMAC-SHA1 do corpo cru com o token do webhook) antes de confiar. Token longo e aleatório, guardado como segredo.
- O mesmo aviso pode chegar repetido: gravar `order_id` + evento e ignorar repetição.
- Responder 2xx em até 40 segundos. Se falhar, a Kiwify tenta de novo algumas vezes.
- Manter liberação manual por e-mail como plano B.

## 4. Conector no Claude e no ChatGPT
- O Lovable gera e hospeda o conector (More, AI, Agent integrations), em todos os planos, com o app publicado. Não cobra taxa por chamada; o uso do banco conta.
- Escolher acesso com login. Os bloqueios das telas não valem ali: cada ação confere no servidor se o acesso está ativo.
- Não existe limite de chamadas embutido. Criar o nosso, e devolver poucos resultados por vez para proteger o acervo.
- Ações iniciais: ler o caderno, buscar estruturas, buscar ganchos, salvar roteiro, salvar ideia. Nenhuma que apague. Salvar duas vezes não pode duplicar.
- Usar o plano do ChatGPT da pessoa dentro do nosso site segue restrito a parceiros comerciais selecionados.

## 5. Experiência
- Evitar tutorial de abertura. Pedir só o que personaliza de verdade e ensinar na hora do uso (NN/g).
- Tela vazia diz o que é aquilo e oferece o primeiro passo (NN/g).
- Mostrar o essencial e guardar o resto a um toque. No máximo dois níveis (NN/g).
- Botão diz o que faz e mantém o nome no aviso seguinte. Erro diz como resolver.
- Apagar pede confirmação ou permite desfazer. Arrastar sempre com alternativa por toque.
- Rótulo em todo campo, foco visível, respeito a quem reduz movimento, filtros na URL, textos longos sem quebrar a tela.

## 6. Visual
- Ousadia em um lugar só: a colcha. O resto quieto.
- Revisar no protótipo os vícios de página gerada por IA: creme com vermelho, rótulos em maiúsculas, cartões todos iguais, setas em botão. O creme foi aprovado pela Elisa e fica; os tecidos precisam carregar a identidade.

## 7. Falta estudar
- LGPD aplicada ao caso, usabilidade com compradoras reais, página de vendas.
- Custo mensal do banco com uso real: só dá para medir com o app no ar.

## Fontes
docs.lovable.dev (credits-and-usage, cloud, email-auth, agent-integrations, security-best-practices, prompting-one, knowledge), docs.kiwify.com.br (receber e validar webhooks), help.openai.com e developers.openai.com (Sign in with ChatGPT), nngroup.com (onboarding, empty states, progressive disclosure), Supabase (row level security, MCP authentication), Anthropic frontend-design, Vercel web interface guidelines.
