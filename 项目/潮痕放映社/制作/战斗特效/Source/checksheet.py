from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys
src=Path(sys.argv[1])
names=sorted([f.stem[:-1] for f in src.glob('*0.png') if f.stem[0].isupper()])
w=256;h=144
out=Image.new('RGB',(w*5,(h+2)*len(names)))
for j,name in enumerate(names):
 for i in range(5):
    im=Image.open(src/(name+str(i)+'.png'))
    out.paste(im.resize((w,h)),(i*w,j*(h+2)))
    if i==4:
        import numpy as np
        if np.ptp(np.asarray(im),axis=(0,1)).max():print('check tail',name)
 ImageDraw.Draw(out).text((5,j*(h+2)+4),name,'white')
out.save(src.parent/'Sheet.png')

