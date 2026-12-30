const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const only=process.argv.slice(2);
const L=fs.readdirSync('html').filter(f=>f.endsWith('.html')&&(!only.length||only.some(o=>f.startsWith(o))));
const c=await b.newContext({viewport:{width:1080,height:1350}});
await Promise.all([0,1,2,3].map(async w=>{const p=await c.newPage();for(let i=w;i<L.length;i+=4){await p.goto('file://'+process.cwd()+'/html/'+L[i]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'out/'+L[i].replace('html','png')})}}));await b.close()})()
