import {createRequire} from 'module';const require=createRequire(import.meta.url);
import fs from 'fs';import {spawnSync} from 'child_process';import {fromJSON} from 'seroval';import {randomUUID} from 'crypto';
const {chromium}=require('playwright');
export const S='/tmp/claude-0/s/942373785746/scratchpad/aulas',P='/home/user/Teste1/produtos/costura/sistema';
const O='https://usecostura.lovable.app',UID='00000000-0000-4000-8000-000000000001';
const J=f=>JSON.parse(fs.readFileSync(f));
const fich=J(P+'/acervo/fichas.json'),gan=J(P+'/acervo/ganchos.json'),rot=J(P+'/acervo/roteiros.json'),con=J(P+'/lovable/conteudo.json');
const srv=fs.readFileSync(S+'/livres.json','utf8');const livres=JSON.parse(srv);
const GE={fala:[90,1,'rosto perto, câmera parada na altura dos olhos','fala direta, como para uma amiga','legenda branca','nenhuma ou bem baixa'],'texto na tela':[10,1,'você fazendo algo simples, câmera parada','sem fala','o texto inteiro, do começo ao fim','uma música que combine com a emoção'],'narração':[60,20,'mãos e processo em cortes curtos','voz gravada por cima','título curto no começo','instrumental leve'],montagem:[30,12,'cortes de 1 a 2 segundos','sem fala','poucas palavras no começo e no fim','música com batida marcada'],'tela dividida':[90,6,'imagem em cima, você embaixo','fala firme','gancho em uma faixa no meio','fundo discreto'],lista:[60,6,'um plano por item, objeto na mão','fala ou narração, um item por vez','número de cada item','leve'],esquete:[25,4,'câmera parada, você em dois papéis ou reagindo','diálogo curto','quem é quem, no alto','áudio em alta ou nenhum'],'série':[60,8,'o mesmo cenário e o mesmo começo em todas as partes','fala ou narração','nome da série e número da parte','a mesma em todas']};
const ger=f=>{const g=GE[f]??GE.fala;return{duracao_s:g[0],cenas:g[1],imagem:g[2],voz:g[3],texto_na_tela:g[4],musica:g[5],cta:'um só, ou nenhum'}};
const acervo={fichas:fich.map(f=>({...f,producao:f.producao??ger(f.formato),geral:!f.producao,views:f.referencia?.views??'',url:f.referencia?.url??''})),livres,ganchos:gan,roteiros:rot,conteudo:con};
const modelos=Object.fromEntries([...acervo.fichas,...livres].map(f=>[f.id,{id:f.id,nome:f.nome,formato:f.formato,sem_rosto:f.mostra_o_rosto==='não',mais_de_1_milhao:f.mais_de_1_milhao}]));
const dias=n=>new Date(Date.now()-n*864e5).toISOString();
export const vid=(o)=>({id:randomUUID(),user_id:UID,modelo_id:'LIVRE',assunto:null,tema:null,textos:['','','',''],cenas:[],legenda:null,checagem:[],etapa:'escrevendo',postado_em:null,metricas:{},cruzamento:null,remendo:false,pausa_em:null,apagado:false,criado_em:dias(1),...o});
export const pr=(tipo,item,dados={})=>({id:randomUUID(),user_id:UID,tipo,item:String(item),dados,criado_em:dias(2)});
const AS=['livros','cerâmica','cozinha','plantas'];
const PT=[['F51','livros','A página que eu marquei com farinha',62,41,23],['F97','cerâmica','A xícara torta que eu não joguei fora',58,18,9],['F96','cozinha','A receita que a minha avó nunca escreveu',53,57,61],['F79','plantas','O manjericão que voltou',49,12,6],['F91','livros','Três livros que eu larguei no meio',44,33,17],['F87','cerâmica','Meu primeiro vaso, dois anos depois',40,26,21],['F80','cozinha','Pão em silêncio',25,49,38],['F78','livros','O livro que eu empresto e não volta',21,22,14],['F92','cerâmica','Por que eu comecei pela xícara',17,15,8],['F81','cozinha','A caneca certa para cada sopa',13,64,52],['F49','livros','Leio o final primeiro',9,38,29],['F70','cerâmica','O que o forno fez com a minha pressa',6],['F82','cozinha','Domingo de bolo e argila',4]];
export function estado(o={}){return{perfil:{user_id:UID,nome:'Lia',arroba:'lia.faz.coisas',avatar:{c:1,p:3,h:1,t:1,o:1},interesses:[{nome:'livros',t:1},{nome:'cerâmica',t:0},{nome:'cozinha',t:2},{nome:'plantas',t:3}],verbo:'conto',objeto:'o que é feito à mão',frase:{a:'conto o que é feito à mão',b:''},medo:'vista',preferencias:{},entrada_concluida:true},
 videos:PT.map(([m,a,t,d,s,c],i)=>vid({modelo_id:m,assunto:a,tema:t,etapa:'postado',postado_em:dias(d),metricas:s?{s,c,n:Math.round(c/4)}:{},remendo:i===6,checagem:[0,1,2,3,4],textos:[t,'','','']})),
 progresso:[0,1,2].map(i=>pr('passo','vista:'+i)).concat([...Array(9).keys()].map(i=>pr('missao',i))),caderno:null,formacoes:[],...o}}
const IDS='d4c182aa 0f8b1d47 4ba959b5 3be357d6 ce74ea94 28b9a43a 19779f8d bd10b203 9bbca823 bd7f8298 d488d03e 09148a6c 9a87a735 ddd74a3f'.split(' ');
const NO='contexto entrada perfil salvarPerfil salvarMetricas acervo trabalho salvarVideo excluirVideo salvarProgresso excluirProgresso caderno salvarCaderno formacoes'.split(' ');
function responder(st,nome,d){const k=JSON.parse;switch(nome){
 case'contexto':return{acesso:true,perfil:st.perfil,email:'lia@exemplo.com',vencido:false};
 case'perfil':return{perfil:st.perfil,videos:st.videos.filter(v=>v.etapa==='postado').sort((a,b)=>a.postado_em<b.postado_em?-1:1),progresso:st.progresso,caderno:st.caderno,pontos:con.pontos,modelos,total_checagem:con.check.length,apagar:con.apagar,admin:false};
 case'acervo':return acervo;case'trabalho':return{perfil:st.perfil,videos:[...st.videos].sort((a,b)=>a.criado_em<b.criado_em?1:-1),progresso:st.progresso,expira_em:dias(-330)};
 case'caderno':return st.caderno;case'formacoes':return st.formacoes;
 case'salvarPerfil':Object.assign(st.perfil,d);return{ok:true};
 case'salvarMetricas':st.videos.find(v=>v.id===d.id).metricas=d.metricas;return{ok:true};
 case'salvarVideo':{let v=d.id&&st.videos.find(x=>x.id===d.id);if(v)Object.assign(v,d);else{v=vid({...d,criado_em:new Date().toISOString()});st.videos.push(v)}return v}
 case'excluirVideo':st.videos=st.videos.filter(v=>v.id!==d.id);return{ok:true};
 case'salvarProgresso':st.progresso=st.progresso.filter(p=>!(p.tipo===d.tipo&&p.item===d.item)).concat(pr(d.tipo,d.item,d.dados));return{ok:true};
 case'excluirProgresso':st.progresso=st.progresso.filter(p=>!(p.tipo===d.tipo&&p.item===d.item));return{ok:true};
 case'salvarCaderno':st.caderno=d.dados;return{ok:true}}throw Error('sem '+nome)}
const ms=t=>new Promise(r=>setTimeout(r,t));
const W=1920,H=1080,CW=1200,CH=675,E_=W/CW;
const host=rota=>`<!doctype html><meta charset=utf8><style>*{margin:0}body{width:${W}px;height:${H}px;overflow:hidden;background:#F4EFE4}iframe{border:0;width:${CW}px;height:${CH}px;transform:scale(${E_});transform-origin:0 0}
#c{position:fixed;left:0;top:0;width:44px;height:44px;pointer-events:none;z-index:9;will-change:transform;filter:drop-shadow(0 3px 4px #0005)}#a{position:fixed;left:-38px;top:-38px;width:76px;height:76px;border-radius:50%;background:#D7372B55;border:4px solid #D7372B;box-sizing:border-box;opacity:0;pointer-events:none;z-index:8}</style><iframe id=f src="${rota}"></iframe><i id=a></i><svg id=c viewBox="0 0 24 24"><path d="M4 2v17l4.6-4.1 3 6.6 3.1-1.4-3-6.5H18z" fill="#151515" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>
<script>const c=document.getElementById('c'),a=document.getElementById('a');let px=1500,py=900;const pos=(x,y)=>{px=x;py=y;c.style.transform='translate('+(x-7)+'px,'+(y-4)+'px)'};pos(px,py);
window.irPara=(x,y,d)=>new Promise(r=>{const x0=px,y0=py,t0=performance.now(),q=()=>{let p=Math.min(1,(performance.now()-t0)/d);const e=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;pos(x0+(x-x0)*e,y0+(y-y0)*e-Math.sin(p*Math.PI)*Math.min(40,Math.abs(x-x0)*.05));p<1?requestAnimationFrame(q):r()};q()});
window.onda=()=>a.animate([{opacity:1,transform:'translate('+px+'px,'+py+'px) scale(.35)'},{opacity:0,transform:'translate('+px+'px,'+py+'px) scale(1.15)'}],{duration:520,easing:'ease-out'});
</script>`;
export async function gravar(aula,{so}={}){
 const st=aula.estado();const br=await chromium.launch({args:['--force-color-profile=srgb']});
 const cx=await br.newContext({viewport:{width:W,height:H},locale:'pt-BR',timezoneId:'America/Sao_Paulo',permissions:['clipboard-read','clipboard-write']});
 const agora=Math.floor(Date.now()/1e3),b=o=>Buffer.from(JSON.stringify(o)).toString('base64url');
 const ses={access_token:`${b({alg:'HS256',typ:'JWT'})}.${b({sub:UID,exp:agora+9e4,email:'lia@exemplo.com',role:'authenticated'})}.x`,refresh_token:'x',token_type:'bearer',expires_in:9e4,expires_at:agora+9e4,user:{id:UID,email:'lia@exemplo.com',aud:'authenticated',app_metadata:{},user_metadata:{},created_at:dias(60)}};
 await cx.addInitScript(([s,sem])=>{localStorage.setItem('sb-c--353fca99-1fed-4c0d-be08-9a4c42b8aee3-prod-auth-token',s);let x=sem;Math.random=()=>{x=(x*16807)%2147483647;return x/2147483647};
  window.rola=(y,d)=>new Promise(r=>{const a=scrollY,m=Math.max(0,Math.min(y,document.documentElement.scrollHeight-innerHeight)),t=performance.now(),q=()=>{const p=Math.min(1,(performance.now()-t)/d),e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;scrollTo({top:a+(m-a)*e,behavior:'instant'});p<1?requestAnimationFrame(q):r()};q()});
  document.addEventListener('DOMContentLoaded',()=>{const e=document.createElement('style');e.textContent='::-webkit-scrollbar{display:none}';document.head.append(e)})},[JSON.stringify(ses),aula.semente??7]);
 const faltas=[];
 await cx.route(u=>/lovable\.cloud|supabase/.test(u.hostname),r=>{faltas.push('bloqueado '+r.request().url().slice(0,90));r.abort()});
 await cx.route(O+'/__aula',r=>r.fulfill({contentType:'text/html',body:host(aula.rota)}));
 await cx.route(O+'/_serverFn/**',async r=>{const q=r.request(),id=q.url().split('/_serverFn/')[1].slice(0,8),nome=NO[IDS.indexOf(id)];let d;try{const pb=q.postData();if(pb)d=fromJSON(JSON.parse(pb)).data;const res=structuredClone(responder(st,nome,d));await ms(120);r.fulfill({contentType:'application/json',body:JSON.stringify({result:res,context:{}})})}catch(e){faltas.push(nome+' '+id+' '+e.message);r.abort()}});
 const pg=await cx.newPage();pg.on('console',m=>{if(m.type()==='error')faltas.push('console '+m.text().slice(0,500))});pg.on('pageerror',e=>faltas.push('erro '+e.message.slice(0,200)));
 await pg.goto(O+'/__aula');const f=await (await pg.$('#f')).contentFrame();await f.waitForSelector('main',{timeout:3e4});await f.evaluate(()=>document.fonts.ready);await ms(1500);
 const d=`${S}/q/${aula.id}`;fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d,{recursive:true});
 const cdp=await cx.newCDPSession(pg);const q=[];cdp.on('Page.screencastFrame',e=>{const n=String(q.length).padStart(6,'0')+'.jpg';q.push([e.metadata.timestamp,n]);fs.writeFile(d+'/'+n,Buffer.from(e.data,'base64'),()=>{});cdp.send('Page.screencastFrameAck',{sessionId:e.sessionId}).catch(()=>{})});
 const L=s=>typeof s==='string'?f.locator(s).first():s;
 const c={f,pg,ms,st,
  async ve(s,{margem=90,d=900}={}){const r=await L(s).evaluate((e,m)=>{const b=e.getBoundingClientRect();const D=e.closest('dialog');if(D){const r=D.getBoundingClientRect();if(b.bottom>r.bottom-16||b.top<r.top+8){D.scrollBy({top:b.bottom>r.bottom-16?b.bottom-r.bottom+30:b.top-r.top-20,behavior:'smooth'});return 'd'}return null}return b.top<m?scrollY+b.top-m:b.bottom>innerHeight-40?scrollY+Math.min(b.top-m,b.bottom-innerHeight+m):null},margem);if(r==='d')await ms(650);else if(r!==null)await f.evaluate(([y,d])=>rola(y,d),[r,d])},
  async rola(y,d=1200){await f.evaluate(([y,d])=>rola(y,d),[y,d])},
  async topo(s,m=70,d=1100){const y=await L(s).evaluate((e,m)=>scrollY+e.getBoundingClientRect().top-m,m);await c.rola(y,d)},
  async vai(s,{x=.5,y=.5,d=750}={}){await L(s).waitFor({timeout:8000});await c.ve(s);const b=await L(s).evaluate(e=>{const r=e.getBoundingClientRect();return[r.left,r.top,r.width,r.height]});const X=(b[0]+b[2]*x)*E_,Y=(b[1]+b[3]*y)*E_;await pg.evaluate(([X,Y,d])=>irPara(X,Y,d),[X,Y,d]);await pg.mouse.move(X,Y);return[X,Y]},
  async clica(s,o){const p=await c.vai(s,o);await ms(180);await pg.evaluate(()=>{onda()});await pg.mouse.click(...p);await ms(250)},
  async puxa(s){const[X,Y]=await c.vai(s);await pg.mouse.down();for(let i=1;i<=28;i++){await pg.mouse.move(X,Y+i*6);await pg.evaluate(([x,y])=>irPara(x,y,1),[X,Y+i*6]);await ms(22)}await ms(250);await pg.mouse.up()},
  async digita(s,t,v=38){await c.clica(s);await pg.keyboard.type(t,{delay:v})},
  botao:(n,i=0)=>f.getByRole('button',{name:n,exact:true}).nth(i),aba:n=>f.getByRole('tab',{name:n,exact:true}).first(),menu:n=>f.locator('nav.nav a',{hasText:n}).first(),texto:t=>f.getByText(t).first()};
 await cdp.send('Page.startScreencast',{format:'jpeg',quality:92,maxWidth:W,maxHeight:H,everyNthFrame:1});
 const t0=Date.now(),log=[];let falhou;
 for(const bl of aula.tela){for(const[fala,ac,min=0]of bl.f){const t=Date.now();const dur=Math.max(min,fala.split(/\s+/).length/2.35+.45)*1e3*(so?0:1);log.push({b:bl.t,fala,t:(t-t0)/1e3});
   try{if(ac)await ac(c)}catch(e){falhou=`"${fala.slice(0,50)}": ${e.message.split('\n')[0]}`;break}
   const g=Date.now()-t;log.at(-1).acao=g/1e3;if(so)await pg.screenshot({path:`${S}/prova/${aula.id}-${String(log.length).padStart(2,'0')}.jpg`,type:'jpeg',quality:60});
   if(g<dur)await ms(dur-g)}if(falhou)break}
 await ms(so?0:1500);const fim=(Date.now()-t0)/1e3;await cdp.send('Page.stopScreencast');await ms(300);await br.close();
 fs.writeFileSync(`${S}/${aula.id}.json`,JSON.stringify({log,fim},null,1));
 if(!so&&!falhou){const base=q[0][0];let txt='';q.forEach(([t,n],i)=>{const e=i+1<q.length?q[i+1][0]:base+fim;txt+=`file '${d}/${n}'\nduration ${Math.max(.001,e-t).toFixed(4)}\n`});txt+=`file '${d}/${q.at(-1)[1]}'\n`;fs.writeFileSync(d+'/l.txt',txt);
  const r=spawnSync('ffmpeg',['-y','-v','error','-f','concat','-safe','0','-i',d+'/l.txt','-vf','fps=30,format=yuv420p','-t',fim.toFixed(2),'-c:v','libx264','-preset','medium','-crf','19','-movflags','+faststart',`${S}/out/${aula.arquivo}.mp4`]);if(r.status)console.log(String(r.stderr).slice(-400));fs.rmSync(d,{recursive:true})}
 const lentas=log.filter(l=>l.acao>l.fala.split(/\s+/).length/2.35+1.2).map(l=>`${l.fala.slice(0,40)} ${l.acao.toFixed(1)}s`);
 console.log(aula.id,'fim',fim.toFixed(0)+'s','quadros',q.length,(q.length/fim).toFixed(1)+'/s',falhou?'FALHOU '+falhou:'ok',[...new Set(faltas)].slice(0,5),so?'':'lentas: '+lentas.join(' | '));
}
