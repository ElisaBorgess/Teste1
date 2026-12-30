def tinta(k,out):
    g=ImageOps.fit(Image.open(f'hi/{k}.jpg').convert('L'),(1080,1350),Image.LANCZOS,centering=(.78,.5)); ImageOps.colorize(ImageOps.autocontrast(g),'#fae8e2','#ffffff').save(f'html/{out}')
capa('3-1',f'<img class=a src="{img("3stj51")}" style="left:0;top:0;width:1080px;height:830px;object-fit:cover;object-position:70% 50%;-webkit-mask-image:linear-gradient(#000 65%,#0000)">','O precedente era real, do próprio STJ. Insistir nele rendeu multa',88,'O problema estava no trecho que dizia quando ele não valia →')
def bg(k,h,pos,br): return f'<img class=a src="{img(k)}" style="left:0;top:0;width:1080px;height:{h}px;object-fit:cover;object-position:{pos};filter:brightness({br});-webkit-mask-image:linear-gradient(#000 62%,#0000)">'
SH='filter:drop-shadow(0 18px 40px #000a)'
capa('1-1',bg('1tjmt',720,'50% 40%',.6)+f'<img class=a src="{img("c1amb_3_cut")}" style="left:235px;top:110px;width:610px;{SH}">','A Justiça mandou transferir o paciente em 48h. O&nbsp;Estado não cumpriu',84,'O prazo acabou no 1º dia do recesso, e ele precisava de cirurgia →')
capa('2-1',bg('2rcj4',800,'50% 30%',.62)+f'<img class=a src="{img("rings_cut")}" style="left:190px;top:300px;width:700px;{SH}">','Um escritório divorciou o casal errado. E&nbsp;o&nbsp;juiz não desfez',90,'Tudo começou com alguém abrindo o arquivo de outro cliente →')
if os.path.exists('hi/4vh84_cut.png'):
    capa('4-1',bg('4vh84',960,'50% 0%',.95),'O Van Halen proibiu M&amp;M\'s marrons em contrato',98,'Segundo o vocalista, era para descobrir quem não lia. E a sua IA, lê o seu padrão? →',f'<img class=a src="{img("4mm_brown_cut")}" style="left:365px;top:365px;width:350px;filter:brightness(1.35) saturate(1.5) drop-shadow(0 14px 26px #000c)">')
sil('c1amb_3_cut',0,'s1.png'); sil('rings_cut',0,'s2.png'); tinta('3stj51','s3.png')
cta('1-9',*CT[1],'s1.png','left:60px;top:300px;width:960px'); cta('2-9',*CT[2],'s2.png','left:-40px;top:380px;width:1160px')
cta('3-9',*CT[3],'s3.png','left:0;top:0;width:1080px')
if os.path.exists('hi/4vh84_cut.png'): sil('vh3',0,'s4.png'); cta('4-9',*CT[4],'s4.png','left:130px;top:40px;width:850px')

MT={1:'Um agente de IA pode montar a linha do tempo do caso, com você conferindo cada linha antes de protocolar.',2:'Um agente de IA pode ajudar a manter os arquivos no padrão, com alguém da equipe conferindo.',3:'Um agente de IA pode testar cada julgado contra o seu caso, com você lendo o inteiro teor e assinando.',4:'Um agente de IA pode redigir a minuta no padrão da casa, com você revisando antes de sair.'}
ST={1:'left:60px;top:300px;width:960px',2:'left:-40px;top:380px;width:1160px',3:'left:0;top:0;width:1080px',4:'left:130px;top:40px;width:850px'}
for i in MT: cta(f'{i}-9m',MT[i],'Comenta MÉTODO para falar com a LAO e implementar um agente no seu escritório.',f's{i}.png',ST[i])
