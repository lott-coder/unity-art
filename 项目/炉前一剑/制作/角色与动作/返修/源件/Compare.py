# registration check of model renders, without changing source plates
from PIL import Image
import sys
from pathlib import Path
root=Path(sys.argv[1]);key=sys.argv[2]
sheet=Image.new('RGB',(456*6,840*2))
for i,fig in enumerate(('试剑客','玄砧')):
 art=Image.open('../设定/'+fig+'三视图.png').convert('RGB')
 for j,c in enumerate(([359,764,1180],[323,762,1213])[i]):
  h=2.23 if i else 1.827;scale=(2.34 if i else 1.92)/h*817/840
  y=(829 if i else 834)-.995*840*scale
  a=art.transform((456,840),Image.Transform.AFFINE,(scale,0,c-228*scale,0,scale,y),2,fillcolor='#d5d5d5')
  b=Image.open(root/(key+str(i)+str(j)+'.png')).convert('RGB')
  for k,s in enumerate([b,Image.blend(a,b,.47) if key=='Block' else a]):sheet.paste(s,((j*2+k)*456,i*840))
sheet.save('验证/'+key+'.jpg',quality=94)
sheet.resize((1368,840)).save(root/(key+'Small.jpg'),quality=92)
