"""New cels only. Old poses are referenced from the shipped atlases by name."""
from ground import *
def oldcache():
 out={};name={}
 for line in (e.here/'timings.tsv').read_text().splitlines():
  who,k,n,l,*keys=line.split('\t')
  for item in keys:
   t,tag=item.split('=');t=int(t)
   name[who,k,t]=tag
   if k.startswith('Ultimate'):
    src,_=source(who,ref(who,k,t));out[src]=tag
   elif '_High' not in tag:
    cel=dict((e.mio if who==M else e.apai)[k][2])[t]
    out[e.drawkey(e.mio if who==M else e.apai,cel)]=tag
 for row in (e.old/'timings.tsv').read_text().splitlines():
  key,n,l,*keys=row.split('\t')
  for rec in keys:
   t,tag=rec.split('=')
   out[ap.draw(dict(ap.book[key][2])[int(t)])]=tag
 return out,name
def build(dst):
 lookup,original=oldcache()
 seq=[];slices=[];art={};needed=set()
 for who in (A,M):
  pics={}
  for (w,k),frames in book.items():
   if w!=who:continue
   row=[w,k,'60','0']
   for t,pose in frames.items():
    src,origin=source(w,pose);ox,oy=origin
    if src in lookup:
     tag=lookup[src]
     if isinstance(pose,tuple) and pose[0]=='old':tag=original[pose[1:]]
    else:
     tag=f'{w}_Base_{k[8:]}_{t:02d}'
     im=e.raster(src)
     l,u,r,b=im.getbbox()
     assert min(l,u,im.width-r,im.height-b)>3,(k,t)
     if k.endswith('Ground') and not (-8<=b-oy<=8):raise ValueError((tag,b-oy))
     l=min(ox-1,l)-2;u=min(oy-1,u)-2;r=max(r,ox+1)+2;b=max(b,oy+1)+2
     pics[tag]=(im.crop((l,u,r,b)),ox-l,b-oy)
     art[tag]=(src,ox,oy);lookup[src]=tag
    needed.add(tag)
    row.append(f'{t}={tag}')
   seq.append('\t'.join(row))
  total,pack=min((e.pack(pics,width) for width in range(920,2049,8)),key=lambda v:(len(v[1]),v[0]))
  print(who,len(pics),'new cels',len(pack),'pages',total/262144,'MiB')
  for i,(width,height,items) in enumerate(pack):
   atlas=Image.new('RGBA',(width,height));pg=who+'_'+str(7+i)
   for tag,x,y,w,h,ax,ay in items:
    atlas.paste(pics[tag][0],(x,y));slices.append('\t'.join(map(str,[pg,tag,x,height-y-h,w,h,ax,ay])))
   print(pg,width,height)
   atlas.save(dst/(pg+'.png'))
 old=[line for line in (e.here/'sprites.tsv').read_text().splitlines() if line.split('\t')[1] in needed|{'Mio_Live_Idle_00','Apai_Idle_00'}]
 assert needed.issubset({x.split('\t')[1] for x in old+slices})
 with zipfile.ZipFile(base/'地面承力原画.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
  for name,(src,_,_) in art.items():z.writestr(name+'.svg',src)
 for f,lines in [('timings',seq),('sprites',old+slices),('origin',['\t'.join(map(str,[k,x,y])) for k,(_,x,y) in art.items()])]:
  for d in [base,dst]:(d/(f+'.tsv')).write_text('\n'.join(lines)+'\n',encoding='utf-8')
 print('new',len(art),'reused',len(needed)-len(art),'keys',sum(len(v) for v in book.values()))
if __name__=='__main__':build(Path(sys.argv[1]))
