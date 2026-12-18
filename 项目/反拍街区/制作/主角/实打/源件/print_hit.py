from pin import *
import glove,slug,edge,capstone,stagger
from collections import Counter
import concurrent.futures as cf
import re
book={};known={};oldids={};existing={};tables={}
for d in (e.old,e.here,g.base,v.here,m.here):
 for row in (d/'sprites.tsv').read_text().splitlines():
  page,tag,*meta=row.split('\t')
  if page.isdigit():page='Apai_'+page
  existing[tag]='\t'.join([page,tag]+meta)
 for row in (d/'timings.tsv').read_text().splitlines():
  fields=row.split('\t')
  if d==e.old:fields.insert(0,A)
  w,k,n,l,*keys=fields;tables[w,k]=fields
  for pair in keys:
   t,tag=pair.split('=');oldids[w,k,int(t)]=tag
for (w,k),d in revised.items():
 n,l,_=orig[w,k];seq=dict(sorted(d.items()));book[w,k]=n,l,seq
 assert n==int(tables[w,k][2]),(w,k,n,tables[w,k][:4])
 for t in orig[w,k][2]:
  if (w,k,t) in oldids:
   po=pose(w,k,t)
   known[source(w,po)[0]]=oldids[w,k,t]
def paint(item):
 name,(s,x,y)=item
 path=dest/'raw'/(hashlib.sha256(s.encode()).hexdigest()+'.png')
 if not path.exists():raster(s).save(path,compress_level=2)
 im=Image.open(path).convert('RGBA')
 l,u,r,b=im.getbbox()
 assert min(l,u,im.width-r,im.height-b)>=3,(name,im.getbbox())
 if b-y>7 and not any(n in name for n in ['Air','Bridge','Comet','Dive','Slam','Bounce','Meteor']):print('floor',name,b-y)
 l=min(l,x-1)-2;r=max(x+1,r)+2;u=min(u,y-1)-2;b=max(y+1,b)+2
 return name,(im.crop((l,u,r,b)),x-l,b-y)
def make():
 (dest/'raw').mkdir(exist_ok=True)
 pages=[];sprites=[];rows=[];old=[];newart={};seqs={};used=set();changes=['hero\tclip\ttick\tstage\told\tnew']
 total=0
 for who,first in [(A,12),(M,14),(Rin,12)]:
  draw={}
  for (w,k),(n,lp,d) in book.items():
   if w!=who:continue
   seq=[w,k,str(n),'0'];prev=tables[w,k]
   old.append('\t'.join(prev));before={int(p.split('=')[0]):p.split('=')[1] for p in prev[4:]}
   for t,q in d.items():
    src,pt=source(w,q)
    prior=before[max(u for u in before if u<=t)]
    tag=prior if (w,k,t) not in phases else known.get(src)
    if not tag:
     tag=f'{w}_Press_{k}_{t:02}';known[src]=tag
     draw[tag]=(src,*pt);newart[tag]=src
    if tag!=prior:changes.append('\t'.join([w,k,str(t),phases.get((w,k,t),'original'),prior,tag]))
    if tag in existing:used.add(tag)
    seq.append(str(t)+'='+tag)
   rows.append('\t'.join(seq))
  with cf.ThreadPoolExecutor(4) as pool: images=dict(pool.map(paint,draw.items()))
  cost,pack=min([e.pack(images,u) for u in range(1024,2049,8)],key=lambda x:(len(x[1]),x[0]))
  print(who,len(draw),'new',len(pack),'pages',round(cost/262144,2),'MiB',flush=True);total+=cost
  for i,(width,height,items) in enumerate(pack):
   pg=who+'_'+str(first+i);pages.append(pg);atlas=Image.new('RGBA',(width,height))
   for tag,x,y,sw,sh,ax,ay in items:
    atlas.paste(images[tag][0],(x,y));sprites.append('\t'.join(map(str,[pg,tag,x,height-y-sh,sw,sh,ax,ay])))
   atlas.save(dest/(pg+'.png'),compress_level=6)
 sprites.extend(existing[n] for n in sorted(used))
 with zipfile.ZipFile(here/'实打原画.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
  for k,s in newart.items():z.writestr(k+'.svg',s)
 for fn,ls in [('sprites',sprites),('timings',rows),('pages',pages),('positions',changes),('old',old)]:
  for base in [here,dest]:(base/(fn+'.tsv')).write_text('\n'.join(ls)+'\n')
 print(len(rows),Counter(w for w,k in book),len(sprites),'sprites',len(newart),'new',len(used),'old',len(changes)-1,'changes',sum(len(k[2]) for k in book.values()),'keys',total/262144,'MiB')
if __name__=='__main__':make()
