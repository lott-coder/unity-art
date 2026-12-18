"""Match the lifted actor on the shared O timeline while keeping the footprint stationary."""
from press import *
import re
from collections import defaultdict
def arcpose(who,key,t,po):
 if key=='BatCharge':
  if t==6:return 0,mod(po,w=(97,-123),arc=-21,el=(77,-101),depth=.81)
  if t==7:return 0,mod(po,hip=(27,-98),a=29,h=-7,w=(92,-166),arc=-37,el=(82,-122),ef=(45,-164),flow=88,tail=41,twist=-.94)
  return 0,po
 if who=='Mio':
  z={12:41,14:86,16:131,18:152,20:166,22:176,23:179,24:185,27:193,29:182,31:172,34:160,36:149,39:137,41:141,42:145,43:151,44:155,48:139,51:96,54:42,56:8}.get(t,0)
  if t==8:po=mod(po,w=(119,-108),arc=-21,depth=1.07)
  if 27<=t<=44:
   knees={27:leap,29:((-42,-132),(-75,-78,29),(38,-108),(69,-69,5)),31:((-35,-116),(-74,-79,35),(41,-124),(72,-83,5)),34:((-41,-73),(-69,-44,34),(38,-105),(71,-65,9)),36:((-57,-65),(-81,-37,23),(13,-114),(46,-75,26)),39:((-54,-74),(-82,-33,21),(19,-126),(55,-81,26)),41:((-35,-53),(-65,-28,11),(47,-102),(75,-67,25)),42:((-31,-59),(-76,-34,27),(62,-76),(39,-39,29)),43:((-34,-61),(-81,-53,32),(65,-74),(41,-29,17)),44:((-23,-77),(-83,-101,59),(84,-87),(62,-39,25))}
   po=mod(po,legs=knees[t])
  if t==44:po=mod(po,arc=-39,w=(120,-145),el=(93,-121),depth=1.01)
  if t==48:po=mod(po,legs=leap)
  if t==54:po=mod(land,w=(-15,-108),arc=-166)
  if t==56:po=tuck
 elif key=='UltimateEcho':
  z={15:42,17:82,19:129,21:162,22:176,23:185,24:190,27:190,29:172,31:141,33:94,35:52,36:28}.get(t,0)
  if z:po=mod(po,a=((-39,-74),(-98,-106,57)),b=((64,-89),(41,-41,28)))
 else:
  z={16:17,18:61,20:99,22:137,24:177,26:198,28:214,30:227,32:231,34:246,36:254,39:273,41:290,43:304,44:301,48:236,51:161,54:83,56:21}.get(t,0)
  if t==8:po=mod(po,a=((96,-91),(178,-128,-34)))
  if t in (44,48,51):po=mod(po,a=((-34,-93),(-98,-137,65)),b=((16,-35),(-34,-17,28)))
  if t==54:po=ap.walkback
  if t==56:po=ap.compress
 return z,po
def compose(who,po,z):
 src=imageof(po) if who=='Mio' else ap.draw(po)
 x,y,w,h=(384,480,768,704) if who=='Mio' else (256,320,512,384)
 # Extra space above the canvas holds the internal jump. Sprite anchor stays at the game footprint.
 y+=360;h+=360
 src=re.sub(r'width="\d+" height="\d+" viewBox="[^"]+"',f'width="{w}" height="{h}" viewBox="{-x} {-y} {w} {h}"',src,count=1)
 at=src.index('>')+1
 return src[:at]+f'<g id="Air" transform="translate(0 {-z})">'+src[at:-6]+'</g></svg>'
def adjust(out):
 root=out/'base'
 root.mkdir(exist_ok=True)
 for name in ['timings.tsv','contacts.tsv','sprites.tsv','原画.zip']:
  if not (root/name).exists():(root/name).write_bytes((here/name).read_bytes())
 maps={};books={'Apai':apai,'Mio':mio};sheets=[];timelines=[];contactsNew=[];pins={}
 pages={'Apai':'Apai_5','Mio':'Mio_5'}
 art={}
 for who,book in books.items():
  pics={}
  for key in ['Ultimate']+(['UltimateEcho'] if who=='Apai' else ['BatCharge']):
   for t,po in book[key][2]:
    z,pose=arcpose(who,key,t,po)
    if not z and po==pose:continue
    tag=f'{who}_Live_High{key}_{t:02d}'
    src=compose(who,pose,z);im=raster(src)
    x,y=(384,840) if book is mio else (256,680)
    l,u,r,b=im.getbbox()
    assert min(l,u,im.width-r,im.height-b)>2
    l=min(l,x-1)-2;r=max(x+1,r)+2;u=min(u,y-1)-2;b=max(y+1,b)+2
    pics[tag]=(im.crop((l,u,r,b)),x-l,b-y)
    art[tag]=src;maps[who,key,t]=tag
    if book is mio:
     v=at(pose['w'],(125*pose['depth'],0),pose['arc'])
     pins[tag]=[f'{v[0]/120:.2f}',f'{(z-v[1])/120:.2f}']
  total,data=min((pack(pics,w) for w in range(1104,2049,8)),key=lambda e:e[0])
  print(who,len(pics),total/262144)
  for i,(w,h,rows) in enumerate(data):
   page=who+'_'+str(5+i);im=Image.new('RGBA',(w,h))
   for tag,x,y,tw,th,ax,ay in rows:
    im.paste(pics[tag][0],(x,y));sheets.append('\t'.join(map(str,[page,tag,x,h-y-th,tw,th,ax,ay])))
   print(page,w,h);im.save(out/(page+'.png'))
 for line in (root/'timings.tsv').read_text().splitlines():
  who,k,n,loop,*cells=line.split('\t')
  if k in ('Ultimate','UltimateEcho','BatCharge') or k[-2:] in ('O1','O2','O3'):
   s=k if k in ('UltimateEcho','BatCharge') else 'Ultimate'
   for i,cell in enumerate(cells):
    t=int(cell.split('=')[0]);tag=maps.get((who,s,t))
    if tag:cells[i]=f'{t}={tag}'
  timelines.append('\t'.join([who,k,n,loop,*cells]))
 for line in (root/'contacts.tsv').read_text().splitlines():
  v=line.split('\t');key=v[0]
  if key[-2:] in ('O1','O2','O3'):
   who='Mio' if key.startswith('Bat') else 'Apai'
   v[4]=maps[who,'Ultimate',int(v[1])]
   if who=='Mio':v[5:]=pins[v[4]]
  if key=='BatCharge':
   v[4]=maps['Mio',key,7];v[5:]=pins[v[4]]
  contactsNew.append('\t'.join(v))
 for filename,rows in [('sprites.tsv',(root/'sprites.tsv').read_text().splitlines()+sheets),('timings.tsv',timelines),('contacts.tsv',contactsNew)]:
  for path in (here,out):(path/filename).write_text('\n'.join(rows)+'\n',encoding='utf-8')
 used={e.split('=')[1] for line in timelines for e in line.split('\t')[4:]}
 with zipfile.ZipFile(root/'原画.zip') as f,zipfile.ZipFile(here/'原画.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
  for filename in f.namelist():z.writestr(filename,f.read(filename))
  for tag,src in art.items():z.writestr(tag+'.svg',src)
 print('active',len(used),'reserved',sum(n[:-4] not in used for n in zipfile.ZipFile(here/'原画.zip').namelist()))
if __name__=='__main__':adjust(Path(sys.argv[1]))
