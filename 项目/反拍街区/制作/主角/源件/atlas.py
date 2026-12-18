"""Bake native-sized cels and a placement ledger for Unity's importer."""
from beats import *
import hashlib,sys,json
def bake(folder):
 out=Path(folder)
 out.mkdir(exist_ok=True,parents=True)
 settings={};images={};hashes={}
 for name in ['Idle']+[n for n in book if n!='Idle']:
  end,loop,keys=book[name]; ledger=[]
  for t,p in keys:
   im=render(p)
   l,u,x,y=im.getbbox()
   assert min(l,u,512-x,384-y)>2
   y=max(321,y)
   im=im.crop((l-2,u-2,x+2,y+2))
   code=hashlib.sha256(im.tobytes()+str((l,u,y,x)).encode()).hexdigest()
   if code not in hashes:
    cel=f'Apai_{name}_{t:02d}'
    images[cel]=(im,258-l,y-318)
    hashes[code]=cel
   ledger.append([t,hashes[code]])
  settings[name]=dict(ticks=end,loop=loop,keys=ledger)
 # Height-sorted shelves with the first free slot; two transparent pixels within sprites and four pixels between rects.
 pages=[];cells=[]
 for key,(im,ax,ay) in sorted(images.items(),key=lambda k:-k[1][0].height):
  w,h=im.size
  for page,(art,shelves) in enumerate(pages):
   shelf=next((s for s in shelves if w+s[0]<=2044 and h<=s[2]),None)
   if shelf:break
   y=shelves[-1][1]+shelves[-1][2]+4
   if y+h<=2044:
    shelf=[4,y,h];shelves.append(shelf);break
  else:
   page=len(pages);shelf=[4,4,h];art=Image.new('RGBA',(2048,2048));pages.append((art,[shelf]))
  art.paste(im,tuple(shelf[:2]))
  cells.append([page,key,shelf[0],shelf[1],w,h,ax,ay])
  shelf[0]+=w+4
 dims=[]
 for index,(im,shelves) in enumerate(pages):
  ymax=shelves[-1][1]+shelves[-1][2]+4
  ymax=(ymax+7)//8*8
  im.crop((0,0,2048,ymax)).save(out/f'Apai_{index}.png')
  dims.append(ymax)
 for cell in cells:cell[3]=dims[cell[0]]-cell[3]-cell[5]
 print(len(book),'clips',len(images),'unique',dims,'heights',sum(dims)/128,'MiB')
 with open(out/'sprites.tsv','w',encoding='utf-8') as f:
  for c in cells:print(*c,sep='\t',file=f)
 with open(out/'timings.tsv','w',encoding='utf-8') as f:
  for name,s in settings.items():
   print(name,s['ticks'],int(s['loop']),*(str(t)+'='+key for t,key in s['keys']),sep='\t',file=f)
 return settings
if __name__=='__main__':bake(sys.argv[1])

