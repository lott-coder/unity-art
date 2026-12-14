from PIL import Image,ImageOps,ImageDraw
from design import names
import sys,os
g=Image.new('RGB',(4*448,6*407),'#ece8de')
for i,n in enumerate(names):
 for j in range(4):
  a=ImageOps.mirror(Image.open(os.path.join(sys.argv[1],sys.argv[2]+str(i)+str(j)+'.png')))
  pic=Image.new('RGB',a.size,'#ece8de');pic.paste(a,mask=a)
  if j<3 and sys.argv[2]=='block':
   origin=Image.open('设定/'+n+str(j)+'.png').resize(pic.size)
   pic=Image.blend(pic,origin,.46)
  g.paste(pic,(448*j,407*i))
g.save('校验/'+sys.argv[2]+'.jpg',quality=94);g.resize((910,1240)).save('校验/test.jpg')
