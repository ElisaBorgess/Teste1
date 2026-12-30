import sys,glob
from PIL import Image
n=sys.argv[1]; F=sorted(glob.glob(f'out/{n}-*.png')); S=Image.new('RGB',(5*396,2*496),'#888')
for i,f in enumerate(F): S.paste(Image.open(f).convert('RGB').resize((390,488),Image.LANCZOS),(i%5*396,i//5*496))
S.save(f'v{n}.jpg',quality=85)
