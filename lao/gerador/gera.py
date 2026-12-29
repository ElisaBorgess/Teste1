import os,re,sys,base64,html,numpy as np
from PIL import Image,ImageFilter,ImageOps
B=os.getcwd(); os.makedirs('html',exist_ok=True); os.makedirs('out',exist_ok=True)
svg=open('/home/user/Teste1/lao/logo-lao-agents.svg').read()
svg=re.sub(r'width="1080"','',svg,count=1); svg=re.sub(r'height="1350"','',svg,count=1); svg=svg.replace('viewBox="0 0 810 1012.49997"','viewBox="81 464 622 124"')
open('html/logo_w.svg','w').write(svg); open('html/logo_k.svg','w').write(svg.replace('#ffffff','#111111'))
def img(k): 
    for p in(f'hi/{k}.png',f'hi/{k}.jpg',f't/{k}.jpg'):
        if os.path.exists(p): return f'file://{B}/{p}'
    if k=='rings': return f'file://{B}/ov/2c_rings_2.jpg'
    raise SystemExit('sem '+k)
def ico(n): return re.sub(r'(?s)<!--.*?-->','',open(f'luc/package/icons/{n}.svg').read())
CSS='''*{margin:0;box-sizing:border-box}
@font-face{font-family:D;src:url(file:///usr/share/fonts/opentype/inter/InterDisplay-Regular.otf)}
@font-face{font-family:D;font-weight:500;src:url(file:///usr/share/fonts/opentype/inter/InterDisplay-Medium.otf)}
@font-face{font-family:D;font-weight:700;src:url(file:///usr/share/fonts/opentype/inter/InterDisplay-Bold.otf)}
@font-face{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}
@font-face{font-family:I;font-weight:600;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}
body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;color:#111;font-family:D}
.a{position:absolute}.f{position:absolute;left:0;width:1080px;object-fit:cover}
.t{position:absolute;left:60px;width:964px;font-size:39px;line-height:54px;letter-spacing:-.017em}.t p+p{margin-top:26px}
.fo{font:22px/28px D;letter-spacing:-.005em;color:#555}.t .fo{margin-top:33px}
.lg{position:absolute;left:804px;width:217px}
b{font-weight:700}.ar{white-space:nowrap}
.h{position:absolute;left:40px;width:1000px;text-align:center;color:#fff;font-weight:700;letter-spacing:-.04em;line-height:1;text-wrap:balance}
.s{position:absolute;left:60px;width:960px;text-align:center;color:#fff;font:33px/38px I;text-wrap:balance}
.k{position:absolute;left:60px;width:960px;background:#fbf6f3;border:2px solid #efdfd9;border-left:10px solid #d9714c;border-radius:26px;display:flex;align-items:center;gap:32px;padding:0 34px 0 34px;font-size:38px;line-height:48px;letter-spacing:-.017em}
.c{flex:none;border-radius:50%;background:#fff;border:2px solid #efdfd9;display:flex;align-items:center;justify-content:center;color:#d9714c}.c svg{width:50%;height:50%}'''
def fim(x):
    x=x.replace('R$ ','R$&nbsp;').replace('R$&nbsp;5 mil','R$&nbsp;5&nbsp;mil')
    # seta nunca sozinha na linha
    x=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',x)
    return re.sub(r'(\S+) →$',r'<span class="ar">\1 →</span>',re.sub(r'(\S+)</b> →$',r'<span class="ar">\1</span></b> →',x)) if '</b> →' not in x else re.sub(r'(\S+)</b> →$',r'\1&nbsp;→</b>',x)
N=0
def page(n,body): open(f'html/{n}.html','w').write(f'<meta charset=utf-8><style>{CSS}</style><body>{body}')
def lg(top): return f'<img class=lg src=logo_k.svg style="top:{top}px">'
def miolo(n,ps,foto,modo,h,pos='50% 50%',fonte=None,raw=None):
    f=raw or f'<img src="{img(foto)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}">'
    tx=''.join(f'<p>{fim(p)}</p>' for p in ps); fo=f'<div class=fo>Fonte: {fonte}</div>' if fonte else ''
    if modo=='cima': b=f'<div class=a style="top:0;left:0;width:1080px;height:{h}px;overflow:hidden">{f}</div><div class=t style="top:{h+56}px">{tx}</div>'+(f'<div class="a fo" style="left:60px;top:1271px">Fonte: {fonte}</div>' if fonte else '')+lg(1262)
    else: b=lg(50)+f'<div class=t style="top:140px">{tx}{fo}</div><div class=a style="bottom:0;left:0;width:1080px;height:{h}px;overflow:hidden">{f}</div>'
    page(n,b)
def lista(n,tit,itens,rod='',extra='',top=250,bot=1130,gap=16,fs=38):
    H=(bot-top-gap*(len(itens)-1))/len(itens); c=min(92,H-26); b=lg(50)+f'<div class=a style="left:60px;top:157px;width:960px;font:500 42px/52px D;letter-spacing:-.005em">{tit}</div>'+extra
    for i,(ic,t) in enumerate(itens): b+=f'<div class=k style="top:{top+i*(H+gap)}px;height:{H}px;font-size:{fs}px"><div class=c style="width:{c}px;height:{c}px">{ico(ic)}</div><div>{fim(t)}</div></div>'
    page(n,b+f'<div class=t style="top:{bot+48}px;">{fim(rod)}</div>')
def capa(n,fundo,h,sz,sub,over=''):
    b=f'''<div class=a style="inset:0;background:#0b0b0b"></div>{fundo}<div class=a style="left:0;top:380px;width:1080px;height:970px;background:linear-gradient(#0000,#000b 32%,#000 60%)"></div>{over}
<div class=a style="left:0;width:1080px;bottom:360px"><div class=h style="position:static;margin:auto;font-size:{sz}px">{h}</div></div><div class=s style="top:1034px">{sub}</div><img class=a src=logo_w.svg style="left:421px;width:240px;top:1194px">'''
    page(n,b)
def circ(k,x,y,d,pos='50% 50%'): return f'<img class=a src="{img(k)}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;object-fit:cover;object-position:{pos}">'
def sil(k,box,out,flip=False,th=None):
    p=f'hi/{k}.png' if os.path.exists(f'hi/{k}.png') else (f'hi/{k}.jpg' if os.path.exists(f'hi/{k}.jpg') else f't/{k}.jpg')
    im=Image.open(p); al=im.getchannel('A') if im.mode=='RGBA' else None; g=ImageOps.autocontrast(im.convert('L')).filter(ImageFilter.GaussianBlur(4)); a=np.asarray(g).astype(int)
    vals=a[np.asarray(al)>128] if al else a; t=th or np.percentile(vals,62); m=(a<t)
    if al: m&=np.asarray(al)>128
    r=Image.fromarray((m*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.2)); o=Image.new('RGBA',im.size,(251,238,234,0)); o.putalpha(r); o.save(f'html/{out}')
def cta(n,p1,p2,silh,st):
    page(n,f'''<img class=a src={silh} style="{st}"><div class=t style="top:320px;font-size:44px;line-height:62.5px;letter-spacing:-.01em"><p>{p1}</p><p><b>{p2}</b></p></div><img class=a src=logo_k.svg style="left:42px;top:1176px;width:240px"><div class=a style="left:358px;top:1151px;width:680px;font:24px/34px I">Ecossistema de implementação e educação em<br>inteligência artificial aplicada ao Direito, construído para<br>advogados que precisam de método, validação e critério.</div>''')
exec(open('slides.py').read())
