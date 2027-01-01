import{gravar}from'./motor.mjs';import{aulas}from'./aulas.mjs';
const so=process.argv[2]==='so';for(const id of process.argv.slice(3)){const a=aulas.find(x=>x.id===id);a.rota=a.rota.replace('video=V','video=11111111-1111-4111-8111-111111111111');await gravar(a,{so})}
