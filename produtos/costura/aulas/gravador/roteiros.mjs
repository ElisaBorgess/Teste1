import fs from'fs';import{aulas}from'./aulas.mjs';
const X={a1:['Quem está por trás da Costura, o combinado para o seu primeiro vídeo e como deixar o perfil com a sua cara.\n\nFaça agora: troque o nome, monte a sua personagem e volte para a próxima aula.','Abrir o Perfil'],
a2:['Para o dia em que você quer postar e não sai nada. Conte como está o seu dia, puxe o fio e escolha uma das três ideias.\n\nFaça agora: puxe o fio uma vez e escolha a ideia menos assustadora.','Ir para Hoje'],
a3:['Uma ideia passando pelas quatro etapas: escrever, gravar, legenda e postar. No fim, ela vira um retalho da sua colcha.\n\nFaça agora: termine a etapa Escrever do vídeo que você escolheu. Só ela.','Abrir Criar'],
a4:['As seis prateleiras da Costura, para quando você quiser escolher com calma: modelos, temas, primeiras frases, exemplos, como gravar e legendas.\n\nFaça agora: guarde três primeiras frases que parecem a sua fala.','Abrir Ideias'],
a5:['O caminho de 30 dias, a página para começar sem contar para ninguém e as leituras de um minuto.\n\nFaça agora: abra o primeiro dia e costure o botão quando terminar.','Seguir os 30 dias'],
a6:['Oito etapas curtas que vão da lista do que você já começou até a sua bio pronta.\n\nFaça agora: preencha só a primeira etapa, com pelo menos cinco coisas que você já começou.','Abrir o Caderno'],
a7:['O que anotar depois de postar, como ler as pistas e o que fazer quando der vontade de apagar.\n\nFaça agora: escolha um vídeo de pelo menos três dias e anote os três números.','Abrir o Perfil']};
const mm=s=>`${s/60|0}:${String(Math.floor(s%60)).padStart(2,'0')}`;const out=[];let tot=0;
for(const a of aulas){const d=JSON.parse(fs.readFileSync(a.id+'.json'));const cam=(a.camera||[]).reduce((n,c)=>n+c[1].split(/\s+/).length,0)/2.35;tot+=d.fim+cam;
 let m='';if(a.camera){m+=`### Você na câmera, uns ${Math.round(cam/10)*10} segundos\n\n`+a.camera.map(c=>`**${c[0]}**\n\n${c[1]}`).join('\n\n')+`\n\n### Com o vídeo da tela\n\n`}
 let b;for(const l of d.log){if(l.b!==b){b=l.b;m+=`**${mm(l.t)} ${b}**\n\n`}m+=l.fala+'\n\n'}
 m+=`### Texto para colar embaixo do vídeo\n\n${X[a.id][0]}\n\nBotão da aula: ${X[a.id][1]}`;
 out.push({n:out.length+1,titulo:a.titulo,arq:a.arquivo+'.mp4',dur:mm(d.fim),total:mm(d.fim+cam),m})}
const intro=`O tempo de cada bloco é o mesmo do vídeo da tela: comece a falar o bloco quando aquele momento chegar. Se a sua fala for mais longa, congele a imagem na edição.`;
fs.writeFileSync('roteiros.json',JSON.stringify({intro,out,tot:mm(tot)}));
fs.writeFileSync(process.argv[2],`# Aulas iniciais da Costura\n\nFormação "Comece por aqui". Sete aulas, ${mm(tot)} no total.\n\n${intro}\n\n`+out.map(o=>`## Aula ${o.n}. ${o.titulo}\n\nVídeo da tela: \`${o.arq}\` (${o.dur})\n\n${o.m}`).join('\n\n')+'\n');console.log(out.map(o=>o.titulo+' '+o.dur+' '+o.total).join('\n'),mm(tot));
