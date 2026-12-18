"""Append the follow-up pages after release.py without moving a previously imported cell."""
from upper import *
import sys,hashlib
out=Path(sys.argv[1])
rows=lambda path:(here/(path+'.tsv')).read_text().splitlines()
types=['origin','timings','contacts','pages','sprites']
data={k:rows(k) for k in types}
allart=here/'逐日原画.zip'
if 'Rin_7' in data['pages']:raise SystemExit("Already installed")
with zipfile.ZipFile(allart) as z:art={n[:-4]:z.read(n).decode() for n in z.namelist()}
tags={}
for row in data['timings']:
 w,k,n,lp,*frames=row.split('\t')
 for cell in frames:
  t,name=cell.split('=')
  svg,_=source(w,book[w,k][2][int(t)])
  tags[svg]=name
for w,pg in [('Rin','Rin_7'),('Mio','Mio_10')]:
 images={}
 for (who,k),(n,lp,d) in book.items():
  if not k.endswith('High') or w!=who:continue
  entry=[w,k,str(n),'0']
  for t,po in d.items():
   svg,(ox,oy)=source(w,po)
   if svg not in tags:
    tag=f'{w}_Coast_{k}_{t:02}'
    tags[svg]=tag;art[tag]=svg
    data['origin'].append(f'{tag}\t{ox}\t{oy}')
    im=raster(svg);l,u,r,b=im.getbbox()
    assert min(l,u,im.width-r,im.height-b)>=3 and b-oy<7,(tag,b-oy)
    l=min(l,ox-1)-2;r=max(r,ox+1)+2;u=min(u,oy-1)-2;b=max(b,oy+1)+2
    images[tag]=(im.crop((l,u,r,b)),ox-l,b-oy)
   name=tags[svg];entry.append(f'{t}={name}')
   if t in strikes[w,k]:data['contacts'].append(f'{w}\t{k}\t{t}\t{name}')
  data['timings'].append('\t'.join(entry))
 cost,pack=min((e.pack(images,width) for width in range(512,2049,8)),key=lambda q:(len(q[1]),q[0]))
 print(pg,len(images),len(pack),round(cost/262144,3),'MiB')
 assert len(pack)==1
 for width,height,items in pack:
  atlas=Image.new('RGBA',(width,height));data['pages'].append(pg)
  for tag,x,y,sw,sh,ax,ay in items:
   atlas.paste(images[tag][0],(x,y));data['sprites'].append('\t'.join(map(str,[pg,tag,x,height-y-sh,sw,sh,ax,ay])))
  atlas.save(out/(pg+'.png'))
for k,lines in data.items():
 for dst in (out,here):(dst/(k+'.tsv')).write_text('\n'.join(lines)+'\n',encoding='utf8')
print(len(art),'new poses',len(tags)-len(art),'old',len(data['timings']),'motions',sum(len(d) for _,_,d in book.values()),'keys')
with zipfile.ZipFile(allart,'w',compression=zipfile.ZIP_DEFLATED) as z:
 for name,svg in art.items():z.writestr(name+'.svg',svg)

