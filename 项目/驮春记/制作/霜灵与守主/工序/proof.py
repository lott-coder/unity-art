from PIL import Image,ImageDraw
from pathlib import Path
from design import names
import sys
p=Path(sys.argv[1])/'proof';pics=[f for n in names for f in sorted(p.glob(n+'*.jpg'),key=lambda v:(len(v.stem),v.stem))]
im=Image.new('RGB',(4*322,(len(pics)+3)//4*274))
for j,f in enumerate(pics):
 a=Image.open(f);im.paste(a.resize((322,260)),(j%4*322,j//4*274));ImageDraw.Draw(im).text((j%4*322+4,j//4*274+260),f.stem)
im.save('校验/Unity_all.jpg',quality=91)
