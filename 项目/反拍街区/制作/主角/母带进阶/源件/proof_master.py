from score import *
import concurrent.futures as cf
from PIL import ImageDraw,ImageFont
def cache(q,w,k,t):
 src,anchor=art(w,q); x,y=anchor
 path=Path(os.environ['BAKE'])/'raw'
 path.mkdir(exist_ok=True)
 f=path/(hashlib.sha256(src.encode()).hexdigest()+'.png')
 if not f.exists():raster(src).save(f,compress_level=2)
 img=Image.open(f).convert('RGBA')
 l,u,r,b=img.getbbox()
 if min(l,u,img.width-r,img.height-b)<3:print('CROPPED',k,t,(l,u,r,b),img.size,flush=True)
 if b-y>7 and not any(n in k for n in ['Comet','Meteor','Bridge']):print('FLOOR',k,t,b-y,flush=True)
 return img,x,y
def grid(entries,name,cols=5,width=268,height=193,scale=.5):
 board=Image.new('RGB',(width*cols,height*((len(entries)+cols-1)//cols)),'#221c38')
 font=ImageFont.truetype('consolab.ttf',15);p=ImageDraw.Draw(board)
 for i,(w,k,t) in enumerate(entries):
  q=get(w,k,t);im,ox,oy=cache(q,w,k,t)
  l,u,r,b=im.getbbox();im=im.crop((l,u,r,b))
  sc=min(scale,(width-10)/im.width,(height-28)/im.height)
  im=im.resize((round(im.width*sc),round(im.height*sc)),Image.Resampling.LANCZOS)
  x=i%cols*width;y=i//cols*height
  base=y+height-30
  top=max(y+2,min(base-round((oy-u)*sc),base-im.height+3))
  p.line((x,base,x+width-4,base),'#575079')
  board.paste(im,(x+(width-im.width)//2,top),im)
  p.text((x+9,base+5),k+'    '+str(t),font=font,fill='#ffbc33' if t in strikes[w,k] else '#a9e7ff')
 board.save(home/'预览'/(name+'.png'))
def proof(name,who=None,keys=None):
 entries=[]
 for w,k in rec:
  if who and who!=w:continue
  if keys and k not in keys:continue
  for t in strikes[w,k]:
   entries.append((w,k,t))
 grid(entries,name)
def check():
 seen=set();todo=[]
 for (w,k),(_,_,frames) in rec.items():
  for t,q in frames.items():
   src=art(w,q)[0]
   if src in seen:continue
   seen.add(src);todo.append((q,w,k,t))
 with cf.ThreadPoolExecutor(max_workers=4) as pool:
  list(pool.map(lambda args:cache(*args)[1:],todo))
 print(len(seen),'distinct poses',len(rec),'motions',flush=True)
if __name__=='__main__':
 for n in sys.argv[1:]:__import__(n)
 check()
 proof('Contact')

