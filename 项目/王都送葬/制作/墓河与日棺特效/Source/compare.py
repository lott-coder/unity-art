"""Contact proofs from unedited Unity captures, with optional grayscale and crop."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import sys
base=Path(sys.argv[1]);save=Path(sys.argv[2]);k=int(sys.argv[3]);cols=int(sys.argv[4]);mode=sys.argv[5]
items=sys.argv[6:];h=k*9//16
out=Image.new('RGB',(k*cols,(h+25)*((len(items)+cols-1)//cols)),'#101317');d=ImageDraw.Draw(out)
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',15)
for j,arg in enumerate(items):
    filename,_,title=arg.partition('=')
    p=base/filename
    if not p.suffix:p=p.with_suffix('.png')
    im=Image.open(p).convert('RGB')
    if 'crop' in mode:im=im.crop((512,342,1472,882))
    if 'gray' in mode:im=ImageOps.grayscale(im)
    x=j%cols*k;y=j//cols*(h+25)
    out.paste(im.resize((k,h),Image.Resampling.LANCZOS),(x,y));d.text((x+9,y+h+1),title or filename,fill='#ead8aa',font=font)
out.save(save,quality=94,subsampling=0)

