from pathlib import Path
from PIL import Image,ImageDraw,ImageOps
import numpy as np,sys
base=Path(__file__).resolve().parent.parent
ref=Image.open(base/'设定/Turn.png').convert('RGB')
folder=base/'校验'
# inspection overlays on fixed vertical datum. keep source proportions
ix=[[190,512,832],[183,498,836],[190,510,835],[192,510,833],[170,504,870]]
iy=[(24,247),(254,514),(513,804),(808,1189),(1200,1535)]
w=[374,286,308,279,323]
out=Image.new('RGB',(1580,935),'white')
for j,ang in enumerate([0,-90,180]):
 obj=Image.open(folder/(sys.argv[1]+str(ang)+'.png')).convert('RGBA')
 for i,x in enumerate([-5.95,-3.11,-.59,2.15,5.46]):
  wl=391 if j==1 and i==4 else (242 if i==0 and j==1 else w[i])
  xx=ix[i][j];r=ref.crop((xx-wl//2,iy[i][0],xx+wl//2,iy[i][1]))
  r.thumbnail((308,303));im=Image.new('RGB',(316,311),'white');im.paste(r,((316-r.width)//2,155-r.height//2))
  box=np.array([x*1900/15.4+950,438]);half=[202,163,170,135,268][i];top=[156,159,92,71,38][i]
  cl=obj.crop((int(box[0]-half),top,int(box[0]+half),439))
  cl.thumbnail((309,r.height),Image.Resampling.LANCZOS)
  fg=Image.new('RGB',im.size,'white');fg.paste('#10aacd',((316-cl.width)//2,155-cl.height//2,(316-cl.width)//2+cl.width,155-cl.height//2+cl.height),cl.getchannel('A'))
  out.paste(Image.blend(im,fg,.47),(316*i,j*311))
out.save(folder/(sys.argv[1]+'Overlay.png'))

