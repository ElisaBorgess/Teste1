# Junta base.html, imagens e fontes em um arquivo só: pagina-prototipo.html
import base64,json,math,re
from pathlib import Path
D=Path(__file__).parent
b=lambda p:base64.b64encode(p.read_bytes()).decode()
h=(D/'base.html').read_text()
p=(D.parent/'sistema/prototipo/base.html').read_text()
corte=lambda a,z:p[p.index(a):p.index(z)]
lib=corte('const T=[','document.getElementById')+corte('function bloco','const remendo')+corte('const quad=','const amostra')
usadas=['hoje','ideias','escrever','gravar','perfil','modelos','dias','nav-Hoje','nav-Criar','nav-Perfil','nav-Ideias','nav-Aprender']
img={k:'data:image/webp;base64,'+b(D/f'img/{k}.webp') for k in usadas}
f=f"@font-face{{font-family:Anton;src:url(data:font/woff2;base64,{b(D/'fontes/anton.woff2')})}}@font-face{{font-family:Inter;font-weight:100 900;src:url(data:font/woff2;base64,{b(D/'fontes/inter.woff2')})}}"
selo='M'+'L'.join(f'{60+r*math.cos(a):.1f} {60+r*math.sin(a):.1f}' for k in range(48) for r,a in [(59 if k%2 else 53,k*math.pi/24)])+'Z'
for k,v in {'%%FONTES%%':f,'%%IMG%%':json.dumps(img),'%%LIB%%':lib,'%%elisa%%':'data:image/webp;base64,'+b(D/'img/elisa.webp'),'%%SELO%%':selo}.items(): h=h.replace(k,v)
(D/'pagina-prototipo.html').write_text(h);print(len(h)//1024,'KB')
