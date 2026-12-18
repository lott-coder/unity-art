from pathlib import Path
from PIL import Image,ImageDraw
import sys
out=Path(__file__).parent.parent/'预览'
root=Path(sys.argv[1]);prefix=sys.argv[2] if len(sys.argv)>2 else '1920x1080'
def grid(files,w,h,n,fn):
 img=Image.new('RGB',(n*w,(h+3)*((len(files)+n-1)//n)))
 for i,f in enumerate(files):
  p=Image.open(f);p.thumbnail((w,h));img.paste(p,(i%n*w,i//n*(h+3)))
 img.save(fn,quality=94)
grid([out/(prefix+'-'+name+'.jpg') for name in ('Title','Pause','Draft','Drop','Route','Moves','Collection','Victory','HUD','Clear','Defeat','Wipe')],680,383,2,root/'all.jpg')
