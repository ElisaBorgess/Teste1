# Costura: regras permanentes
Sistema em português do Brasil para mulheres com muitos interesses que querem começar a criar conteúdo. Ela descobre a linha que une os assuntos, escolhe um modelo de vídeo, faz e posta.

## Referência
O arquivo referencia-prototipo.html é a fonte da verdade para textos, comportamento e visual. Portar para componentes, sem inventar telas, textos ou funções. Os SVGs dos blocos de tecido (T, bloco, quad, pesponto, remendo, colchaSvg) e personagens.js devem ser usados como estão.

## Visual
- Fundo creme #EEEAE0, tinta #151515, painel #E3DCCD, texto secundário #625C52, fio vermelho #D7372B (hover #B3271D). Só tema claro.
- Títulos em Anton maiúsculas, texto em Inter. Fontes empacotadas no projeto.
- Tecidos estampados carregam a cor. Linhas tracejadas vermelhas são costura e indicam progresso ou seleção.
- Cantos: botões 8px, cartões 12px. Sem sombra, sem gradiente, sem emoji, sem ícone decorativo novo.
- Celular primeiro (375px). Nenhuma rolagem lateral da página. Alvos de toque de 44px ou mais. No computador, menu lateral preto.
- Respeitar prefers-reduced-motion. Foco sempre visível. Rótulo em todo campo.

## Texto
- Direto, caloroso, na segunda pessoa. Sem travessão (nem — nem –).
- Proibido: versão, mindset, hack, destravar, energia, vibe, jornada, manifestar, gatilho, alta performance, e qualquer tema espiritual.
- O botão diz o que faz. O erro diz como resolver. Tela vazia explica e oferece o primeiro passo.

## Dados e segurança
- Segurança por linha em toda tabela com dado pessoal: cada pessoa lê e altera só o que é dela.
- Papéis em tabela separada (user_roles), verificados no servidor por função security definer. Nunca guardar papel em perfis.
- O acervo (fichas, ganchos, roteiros, conteudo) fica só no servidor e é entregue por função de servidor que confere login e acesso ativo. Nunca no pacote do navegador.
- Salvar sozinho enquanto ela escreve, com aviso discreto se falhar. Nunca perder texto.
- Nenhum recurso de IA pago pelo projeto. O texto é copiado para o ChatGPT dela.

## Papel de cada parte do modelo (campo papeis, 4 letras: começo, meio, virada, final)
f = ela fala ou narra; t = texto escrito na tela; c = imagem para gravar; l = vai na legenda; n = dica; p = depois de postar.
A tela Criar só pede para escrever o que é f ou t. Modelo sem f e sem t não tem etapa Escrever.
