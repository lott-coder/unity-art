from PIL import Image,ImageDraw
from pathlib import Path
import sys
root=Path('Build/Renders')
ls=sorted(x for x in root.glob('*.png') if any(k in x.name for k in sys.argv[1:]))
out=Image.new("RGB",(1200,218*((len(ls)+3)//4)),(22,30,54))
d=ImageDraw.Draw(out)
for i,p in enumerate(ls):
    x,y=i%4*300,i//4*218
    out.paste(Image.open(p).resize((300,200),Image.Resampling.LANCZOS),(x,y))
    d.text((x+8,y+200),p.stem)
out.save('Build/check.jpg',quality=96)
for x in root.glob('*_End.png'):
    if len(Image.open(x).getcolors(10) or [])!=1:print(x.name,'end not blank')
