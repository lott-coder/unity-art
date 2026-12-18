"""Pack only new painted poses. Existing clips keep their original references and GUIDs."""
from heavy import *
from collections import OrderedDict
import hashlib,csv
def fingerprint(p):
 return hashlib.sha256(draw(p).encode()).hexdigest()
def pack(images,width):
 sheets=[]
 places=[]
 for name,(im,ax,ay) in sorted(images.items(),key=lambda i:-i[1][0].height):
  w,h=im.size
  for row in sheets:
   if row[0]+w<=width-4 and h<=row[2]:break
  else:
   row=[4,4 if not sheets else sheets[-1][1]+sheets[-1][2]+4,h]
   sheets.append(row)
  places.append([3,name,*row[:2],w,h,ax,ay])
  row[0]+=w+4
 H=(sheets[-1][1]+sheets[-1][2]+11)//8*8
 return H,places
def press(folder):
 out=Path(folder);out.mkdir(parents=True,exist_ok=True)
 oldDir=REV.parent/'源件'
 fs={};prior=(oldDir/'timings.tsv').read_text(encoding='utf-8').splitlines()
 for line in prior:
  key,total,loop,*cells=line.split('\t')
  end,cycle,keys=original[key];assert int(total)==end and len(keys)==len(cells) and cycle==bool(int(loop))
  for (t,p),c in zip(keys,cells):
   i,name=c.split('=')
   assert t==int(i)
   fs[fingerprint(p)]=name
 pictures={};clips=[];changed=[]
 for key,(total,loop,keys) in book.items():
  row=[key,str(total),str(int(loop))]
  for n,p in keys:
   h=fingerprint(p)
   if h not in fs:
    i=render(p);l,u,r,b=i.getbbox()
    assert min(l,u,512-r,384-b)>2,(key,n)
    b=max(b,321)
    # Keep subasset names independent of the new Chase timing.
    label={'Chase':{0:1,1:3,4:5},'RushPunch':{7:8,8:9,9:10}}.get(key,{}).get(n,n)
    name=f'Apai_R2_{key}_{label:02}'
    pictures[name]=(i.crop((l-2,u-2,r+2,b+2)),258-l,b-318)
    fs[h]=name
   row.append(f'{n}={fs[h]}')
  record='\t'.join(row)
  clips.append(record)
  if record not in prior: changed.append(key)
 h,w,places=min(((h,w,pos) for w in range(768,2049,8) for h,pos in [pack(pictures,w)] if h<=2048),key=lambda item:item[0]*item[1])
 art=Image.new('RGBA',(w,h))
 for item in places:
  _,key,x,y,iw,ih,ax,ay=item
  art.paste(pictures[key][0],(x,y))
  item[3]=h-y-ih
 art.save(out/'Apai_3.png')
 print(len(book),'clips',sum(len(a[2]) for a in book.values()),'keys',len(pictures),'new',w,h,w*h/262144,'MiB',changed)
 sprites=(oldDir/'sprites.tsv').read_text(encoding='utf-8').splitlines()
 sprites+=['\t'.join(map(str,p)) for p in places]
 for label,lines in [('sprites',sprites),('timings',clips),('changed',changed)]:
  for directory in (out,HERE):(directory/(label+'.tsv')).write_text('\n'.join(lines)+'\n',encoding='utf-8')
if __name__=='__main__':press(sys.argv[1])
