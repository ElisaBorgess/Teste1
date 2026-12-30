import onnxruntime as o,numpy as np,sys
from PIL import Image
s=o.InferenceSession('isnet-general-use.onnx')
for k in sys.argv[1:]:
    im=Image.open(f'hi/{k}.jpg').convert('RGB'); im.thumbnail((1920,1920))
    a=np.asarray(im.resize((1024,1024),Image.LANCZOS)).astype('f4'); a=a/a.max()-.5
    m=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0][0,0]; m=(m-m.min())/(m.max()-m.min())
    m=np.clip((m-.15)/.7,0,1)
    M=Image.fromarray((m*255).astype('u1')).resize(im.size,Image.LANCZOS); r=im.convert('RGBA'); r.putalpha(M); r=r.crop(M.point(lambda v:255*(v>40)).getbbox()); r.save(f'hi/{k}_cut.png'); print(k,r.size)
    from PIL import ImageDraw,ImageFilter,ImageChops
    al=r.getchannel('A'); w=al.point(lambda v:255*(v>90)).filter(ImageFilter.MinFilter(9)); s0=w.resize((w.width//4,w.height//4),0)
    best=None
    for cx,cy in((.5,.5),(.45,.6),(.55,.4),(.5,.75),(.3,.5)):
        p=(int(s0.width*cx),int(s0.height*cy))
        if s0.getpixel(p)!=255: continue
        f=s0.copy(); ImageDraw.floodfill(f,p,128); c=f.point(lambda v:255*(v==128)); a=c.histogram()[255]
        if not best or a>best[0]: best=(a,c)
    if best and '-main' in k+'-main':
        keep=best[1].filter(ImageFilter.MaxFilter(9)).resize(al.size,Image.BILINEAR); r.putalpha(ImageChops.multiply(al,keep)); r=r.crop(r.getchannel('A').point(lambda v:255*(v>40)).getbbox()); r.save(f'hi/{k}_cut.png'); print(' principal',r.size)
