from PIL import Image,ImageDraw
from pathlib import Path
import sys
dst=Path(__file__).parent.parent.parent/'预览'/'V2'
cache=Path(sys.argv[1])
def sheet(files,cols,w,h,name):
 out=Image.new('RGB',(cols*w,((len(files)+cols-1)//cols)*(h+3)),(5,6,18))
 for i,s in enumerate(files):
  f=dst/(s+'.jpg')
  if not f.exists():continue
  p=Image.open(f);p.thumbnail((w,h),Image.Resampling.LANCZOS);out.paste(p,(i%cols*w,i//cols*(h+3)))
 out.save(cache/(name+'.jpg'),quality=94)
sheet(['1280-720-'+i for i in 'Title Draft Route Acquire Pause Collection Moves Win Proc Practice'.split()],2,688,387,'review')
sheet([s+'-'+str(i) for s in ['Launch','Fork','Turn','Wipe'] for i in [2,4,5,6,8]],5,352,198,'passes')
