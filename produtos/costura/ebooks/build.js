const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const dir=__dirname, out=__dirname+'/saida';
const S='fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"';
const I={EYE:`<svg ${S}><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>`,
BOOK:`<svg ${S}><path d="M3 5h6a3 3 0 013 3v12a2 2 0 00-2-2H3z"/><path d="M21 5h-6a3 3 0 00-3 3v12a2 2 0 012-2h7z"/></svg>`,
NEEDLE:`<svg ${S}><path d="M5 19L19 5"/><ellipse cx="19.2" cy="4.8" rx="1.2" ry="1.9" transform="rotate(45 19.2 4.8)"/><path d="M18 6c-6 1-11 4-12 8s3 6 6 3"/></svg>`,
PERSON:`<svg ${S}><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/></svg>`,
MEGA:`<svg ${S}><path d="M3 10v4h4l6 4V6L7 10H3z"/><path d="M16.5 9a4 4 0 010 6"/><path d="M19 6.5a7.5 7.5 0 010 11"/></svg>`};
(async()=>{const b=await chromium.launch();
for(const name of ['livro','caderno']){
 let h=fs.readFileSync(path.join(dir,name+'.html'),'utf8');
 for(const k in I) h=h.split('{{'+k+'}}').join(I[k]);
 let n=0; h=h.replace(/<section class="page/g,m=>{n++;return m}); let c=0;
 h=h.replace(/<section class="page[^>]*>[\s\S]*?<\/section>/g,sec=>{c++;return sec.replace('{{N}}',String(c).padStart(2,'0'))});
 h=h.replace('href="estilo.css"','href="file://'+dir+'/estilo.css"');
 const f=path.join(out,name+'.built.html'); fs.writeFileSync(f,h);
 const p=await b.newPage({viewport:{width:794,height:1123}}); await p.goto('file://'+f,{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
 const ov=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((pg,i)=>{const fb=pg.querySelector('.foot');const lim=fb?fb.getBoundingClientRect().top-4:pg.getBoundingClientRect().bottom;let mx=0;pg.querySelectorAll('*').forEach(e=>{if(e.closest('.foot')||getComputedStyle(e).position==='absolute'||e.closest('[style*="position:absolute"]'))return;const r=e.getBoundingClientRect();if(r.bottom>mx)mx=r.bottom});return mx>lim?(i+1)+':+'+Math.round(mx-lim):null}).filter(Boolean));
 console.log(name,'pages',c,'overflow',JSON.stringify(ov), 'font', await p.evaluate(()=>document.fonts.check('12px Anton')));
 await p.pdf({path:path.join(out,name+'.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});
 await p.close();}
await b.close();})();
