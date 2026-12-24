from PIL import Image, ImageDraw,ImageFont
from pathlib import Path
import sys
P=Path(sys.argv[1])
def plate(n,files,w=520,h=293,cols=3):
 I=Image.new('RGB',(w*cols,((len(files)+cols-1)//cols)*h),'#101923')
 for i,f in enumerate(files):
  a=Image.open(P/(f+'.png'));a.thumbnail((w-2,h-2))
  I.paste(a,(i%cols*w+(w-a.width)//2,i//cols*h+(h-a.height)//2))
 I.save('../预览/'+n+'.jpg',quality=95)
plate("Around",['Outer%02d'%i for i in range(12)])
plate("Status",['Entry','Cross','Ready','Burn','Break','Win','Loss','Narrow'],660,372,2)
