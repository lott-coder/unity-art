from PIL import Image, ImageDraw
from pathlib import Path
import sys
p=Path('../预览')
def sheet(id,names,w=460,h=259,n=2,title='组'):
 out=Image.new('RGB',(w*n,h*((len(names)+n-1)//n)),'#233040')
 for i,name in enumerate(names):
  a=Image.open(p/(id+name+'.png'));a.thumbnail((w-3,h-3));out.paste(a,(i%n*w+(w-a.width)//2,i//n*h+(h-a.height)//2))
 out.save(p/(id+title+'.jpg'),quality=92)
if __name__=='__main__':sheet(sys.argv[1],sys.argv[2:] or ['Front','Profile','Rear','3Q','Home','Fork','Pier','Tea','Back'])
