"""Offline bake. Resolve previously delivered poses against the old sheets, never patch a shipped clip."""
from finale import *
import emit,hashlib,io,concurrent.futures,os
from collections import Counter
def previous():
 old,names=emit.oldcache()
 with zipfile.ZipFile(g.base/'地面承力原画.zip') as z:
  for n in z.namelist():old[z.read(n).decode()]=n[:-4]
 return old
def bake(dst):
 old=previous();tape=[];seen=set();cells={};slices=[];art={};seqs={};ids={};issues=[];pages=[];contacts=['artist\tclip\tframe\tname']
 for who in [Rin,A,M]:
  poses={}
  for (w,k),(end,lp,seq) in book.items():
   if w!=who:continue
   row=[who,k,str(end),str(int(lp))];seqs[w,k]={}
   for t,po in seq.items():
    src,(ox,oy)=source(w,po)
    if src in old:name=old[src]
    else:
     name=f'{who}_Coast_{k}_{t:02}'
     poses[name]=(src,ox,oy,k,t)
     art[name]=(src,ox,oy);old[src]=name
    row.append(f'{t}={name}');seen.add(name);seqs[w,k][t]=name
    if t in strikes.get((w,k),[]):contacts.append('\t'.join([w,k,str(t),name]))
   tape.append('\t'.join(row))
  def paint(n):
   src,ox,oy,k,t=poses[n]
   key=hashlib.sha256(src.encode()).hexdigest()
   cache=dst/'raw';cache.mkdir(exist_ok=True)
   path=cache/(key+'.png')
   if path.exists():im=Image.open(path).convert('RGBA')
   else:
    im=raster(src);im.save(path,compress_level=2)
   l,u,r,b=im.getbbox()
   assert min(l,u,im.width-r,im.height-b)>=3,(k,t,im.getbbox())
   if b-oy>6 and not any(f in k for f in ['Air','Slam','Bounce']):issues.append((n,b-oy))
   l=min(l,ox-1)-2;r=max(r,ox+1)+2;u=min(u,oy-1)-2;b=max(b,oy+1)+2
   return n,(im.crop((l,u,r,b)),ox-l,b-oy)
  with concurrent.futures.ThreadPoolExecutor(4) as pool:images=dict(pool.map(paint,poses))
  cost,pack=min((e.pack(images,width) for width in range(1120,2049,8)),key=lambda q:(len(q[1]),q[0]))
  print(who,len(images),'unique new',len(pack),'pages',round(cost/262144,3),'MiB',flush=True)
  for i,(width,height,items) in enumerate(pack):
   atlas=Image.new('RGBA',(width,height));pg=who+'_'+str((0 if who==Rin else 8)+i)
   for tag,x,y,w,h,ax,ay in items:
    atlas.paste(images[tag][0],(x,y));slices.append('\t'.join(map(str,[pg,tag,x,height-y-h,w,h,ax,ay])))
   pages.append(pg)
   atlas.save(dst/(pg+'.png'),compress_level=6)
 print('floor',sorted(issues))
 tables={}
 for path in [e.here,g.base]:
  for line in (path/'sprites.tsv').read_text().splitlines():
   n=line.split('\t')[1]
   if n in seen|{'Mio_Live_Idle_00','Apai_Idle_00'}:tables[n]=line
 assert seen.issubset(tables.keys()|art.keys()),seen-tables.keys()-art.keys()
 with zipfile.ZipFile(here/'逐日原画.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
  for name,(src,_,_) in art.items():z.writestr(name+'.svg',src)
 for name,rows in [('sprites',list(tables.values())+slices),('timings',tape),('pages',pages),('contacts',contacts),('origin',['\t'.join(map(str,[k,x,y])) for k,(_,x,y) in art.items()])]:
  for d in [here,dst]:(d/(name+'.tsv')).write_text('\n'.join(rows)+'\n',encoding='utf-8')
 print('total',len(tape),'clips',sum(len(v[2]) for v in book.values()),'keys',len(art),'new',len(seen)-len(art),'prior',len(contacts)-1,'contacts')
if __name__=='__main__':bake(Path(sys.argv[1]))

