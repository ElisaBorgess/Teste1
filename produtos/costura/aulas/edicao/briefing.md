# Edição das videoaulas da Costura

Pedido da Elisa: edição simples, bem tutorial. Demonstração na tela, rosto num canto, legenda pequena.

## Arquivos

Gravações: https://drive.google.com/drive/folders/1rBfCEaePSRrysvO3euXB1FGZGTlXqAle (abre pelo link, download direto testado).
Demos (1920x1080, 30 fps, sem som) e roteiros: `produtos/costura/aulas/`.
Falas limpas: `teleprompter/`. Minuto de cada fala dentro do demo: `edicao/tempos-dos-demos.json`.
Transcrição rápida das gravações, só para se orientar: `edicao/transcricao-rascunho.json` (modelo base, tem erros).

| Aula | Gravação | Id no Drive | Demo |
|---|---|---|---|
| 1, abertura na câmera (horizontal) | IMG_8854.MOV, IMG_8855.MOV, IMG_8856.MOV, nessa ordem | 1euAnYEIkwAoPX3LtebppWEWMeUtV7Jq_, 1Znyh3RBpPB5nzD-gXdIsWbQ4Jg6nkLsR, 1VQauVt89kdgmYUKXmwGLPB0lIjSwuuQ_ | nenhum, tela cheia nela |
| 1, tela | 748610AB...mp4 | 1hTwxIeBSUweMEcEiFs9kBz_QCODmwHtw | aula-1-perfil.mp4 |
| 2 | 41C9ABC5...mp4 | 1Anq7ofptg6gNFXe5mnOdEZCgRFfg75oM | aula-2-hoje.mp4 |
| 3 | E4BE982C...mp4 | 1BZxZkkmRVYTo78tapH6Hpu_4-GJDVfEW | aula-3-criar.mp4 |
| 4 | 87DEDEEE...mp4 | 1p4_FRX79-tgUAFqzD95d8HSMfU8ZZkJI | aula-4-ideias.mp4 |
| 5 | 77DE381A...mp4 | 1HVYzqYTFPk0OE2bI6jJudyUWtVcN1rlN | aula-5-aprender.mp4 |
| 6 | NÃO GRAVADA AINDA | | aula-6-caderno.mp4 |
| 7 | 2F2EB93B...mp4 | 1MN32Gw3M9JnzzTQeuZ4OyvGViYGXmwEb | aula-7-o-que-funcionou.mp4 |

## Formato

- Saída 1920x1080, 30 fps, H.264. Um arquivo por aula; a aula 1 junta a abertura e a tela.
- O demo ocupa a tela inteira.
- Rosto: sugestão é o canto inferior esquerdo, sobre a parte vazia do menu escuro (mais ou menos x 0 a 340, y 620 a 1080). Ali ele não cobre nenhum botão. Gravações verticais: recortar no rosto, cantos arredondados, sem distorcer. Se usar outro canto, conferir que não cobre o que está sendo clicado.
- Abertura da aula 1: ela em tela cheia, depois corte simples para a tela com o rosto no canto.
- Legenda pequena, embaixo, no máximo duas linhas, minúsculas e maiúsculas normais, com fundo discreto para ler sobre a tela clara. Fala inteira, não só palavras-chave. Sem o estilo amarelo em caixa alta dos reels, sem zoom alternado, sem whoosh, sem cartelas.
- Música: nenhuma.

## Sincronia

A fala dela manda. O ritmo difere do demo, então alinhar frase por frase com `tempos-dos-demos.json`: congelar um quadro parado ou acelerar de leve os trechos sem ação. Não cortar cliques nem digitação no meio. O que ela diz precisa estar aparecendo na hora.

## Repetições para cortar (tempos aproximados, confirmar com a transcrição por palavra)

Em geral fica a última tomada. Cortar também as pausas de leitura.
- IMG_8854: a fala começa perto de 9s.
- IMG_8855: "eu trabalho com marketing" foi dito duas vezes, entre 2s e 18s.
- 748610AB: "quando você voltar, entra um retalho com remendo" três vezes, entre 62s e 85s.
- 41C9ABC5: "depois, o que você prefere" (24s e 29s); "embaixo vem um exemplo" (72s e 78s).
- E4BE982C: "a Lia vai fa..." (25s); "antes de publicar" (91s e 99s); "aí você publica no Instagram" (108s e 113s).
- 87DEDEEE: "em primeiras frases" (47s e 50s); "se não for para agora" (56s a 64s); "e em legendas" (98s e 105s).
- 2F2EB93B: "você acha todos" (26s a 30s); "e é isso" (89s e 92s).

## Palavras que a transcrição erra

Costura, colcha (não coxa), retalho, remendo, carretel, a Lia (não ali), sortear, colchetes, arroba, ChatGPT, Claude, Hoje, Criar, Ideias, Aprender, Perfil, Caderno.
Nas legendas, sem travessão.
