from pathlib import Path
from PIL import Image
import sys
base=Path('Proof/Unity')
names=sorted([p.stem for p in base.glob('*.jpg') if not '_' in p.stem])
for j in range(0,len(names),8):
 a=Image.new('RGB',(1440,1620))
 for k,n in enumerate(names[j:j+8]):
  x=Image.open(base/(n+'.jpg'));x.thumbnail((720,405))
  a.paste(x,(k%2*720,k//2*405))
 a.save('Proof/Pages'+str(j//8)+'.jpg',quality=91)
print(names)

