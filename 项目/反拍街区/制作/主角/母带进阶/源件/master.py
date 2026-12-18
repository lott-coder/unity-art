"""Incremental native sprite payload for the mastering update."""
from proof_master import *
import sides,inning,coda
from release import previous
import collections,re
def configuration():
 root=game/'Assets/Resources/Backbeat/Config'
 dst=home/'预览'
 files=['tbaction','tbmix','tbtalent','tbextra','tbpress','tbmove']
 (dst/'配置.sha256').write_text('\n'.join(hashlib.sha256((root/(n+'.json')).read_bytes()).hexdigest()+'  Assets/Resources/Backbeat/Config/'+n+'.json' for n in files)+'\n')
 return {s['id']:s for s in json.loads((root/'tbaction.json').read_text(encoding='utf-8-sig'))}
def name(k,index):
 for prefix in ('ACrush','AMatrix','MTriple','MStars','RFlash','RGrid'):
  if k.startswith(prefix):return prefix+str(index+1)
 return k.removesuffix('High').removesuffix('Beat')
def pack(out):
 check()
 actions=configuration();allrows={};known=previous()
 with zipfile.ZipFile(prior/'逐日原画.zip') as z:
  known.update({z.read(n).decode():n[:-4] for n in z.namelist()})
 for d in (e.old,e.here,g.base,prior):
  for row in (d/'sprites.tsv').read_text().splitlines():
   pg,tag,*st=row.split('\t')
   if pg.isdigit():pg='Apai_'+pg
   allrows[tag]='\t'.join([pg,tag]+st)
 unique={};priorused=set();artwork={};frames=[];cells=[];pages=[]
 contacts=['artist\tclip\taction\tstrike\tlink\tlength\tstop\ttag']
 tested=set()
 for w,base in [(A,10),(M,11),(Rin,8)]:
  images={}
  for (who,k),(n,loop,d) in rec.items():
   if who!=w:continue
   seq=[w,k,str(n),'0']
   for t,q in d.items():
    src,(x,y)=art(w,q)
    tag=unique.get(src)
    if not tag:
     if src in known and known[src] in allrows:
      tag=known[src];priorused.add(tag)
     else:
      tag=f'{w}_Master_{k}_{t:02}'
      img,ox,oy=cache(q,w,k,t)
      l,u,r,b=img.getbbox()
      assert min(l,u,img.width-r,img.height-b)>=3,(k,t,img.getbbox())
      assert b-oy<8 or k.startswith(('AMeteor','MComet','RBridge')),(k,t,b-oy)
      l=min(l,ox-1)-2;r=max(r,ox+1)+2;u=min(u,oy-1)-2;b=max(b,oy+1)+2
      images[tag]=img.crop((l,u,r,b)),ox-l,b-oy
      artwork[tag]=src
     unique[src]=tag
    seq.append(str(t)+'='+tag)
    if t in strikes[w,k]:
     id=name(k,strikes[w,k].index(t));a=actions[id]
     assert a['strike']==t and a['length']==n,(k,id,t,n,a)
     contacts.append('\t'.join([w,k,id,str(t),str(a['link']),str(n),str(a['stop']),tag]))
     tested.add(id)
   frames.append('\t'.join(seq))
  cost,atlases=min((e.pack(images,x) for x in range(1024,2049,8)),key=lambda item:(len(item[1]),item[0]))
  print(w,len(images),'new poses',len(atlases),'pages',round(cost/262144,3),'MiB')
  for i,(width,height,items) in enumerate(atlases):
   pg=f'{w}_{base+i}';atlas=Image.new('RGBA',(width,height))
   pages.append(pg)
   for tag,x,y,sw,sh,ax,ay in items:
    atlas.paste(images[tag][0],(x,y))
    cells.append('\t'.join(map(str,[pg,tag,x,height-y-sh,sw,sh,ax,ay])))
   atlas.save(out/(pg+'.png'),compress_level=6)
 cells.extend(allrows[n] for n in sorted(priorused))
 with zipfile.ZipFile(here/'母带原画.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
  for key,src in artwork.items():z.writestr(key+'.svg',src)
 for fn,ls in [('sprites',cells),('timings',frames),('pages',pages),('contacts',contacts)]:
  for base in [here,out]:(base/(fn+'.tsv')).write_text('\n'.join(ls)+'\n')
 print(len(frames),'motions',len(cells),'poses',len(artwork),'new',len(priorused),'old',len(tested),'IDs',len(contacts)-1,'hits',sum(len(d) for _,_,d in rec.values()),'keys')
 print(collections.Counter(w for w,k in rec))
if __name__=='__main__':pack(Path(os.environ['BAKE']))
