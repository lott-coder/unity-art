from pathlib import Path
import hashlib,json,re
from PIL import Image,ImageDraw,ImageFont
src=Path('D:/やりたい放題/驮春记/Assets')
rev=Path('../预览')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
folders=[src/'SpringTown',src/'Resources/SpringTown']
fs=[p for r in folders for p in r.rglob('*') if p.is_file() and p.suffix!='.meta']
print(len(fs))
ids=[re.search(r'^guid: ([\da-f]+)',Path(str(p)+'.meta').read_text(),re.M)[1] for p in fs]
assert len(ids)==len(set(ids))
deps=set()
for p in fs:
 if p.suffix in ['.png','.asset']:continue
 deps.update(i for i in re.findall(r'guid: ([\da-f]{32})',p.read_text()) if not i.startswith('0000000'))
assert not (deps-set(ids)),deps-set(ids)
assert len(deps)==len(ids)-1,len(deps)
assert not set(p.suffix for p in fs)-{'.png','.asset','.prefab','.anim','.mat'}
(rev/'Inventory.sha256').write_text(''.join(f'{digest(p)}  Assets/{p.relative_to(src).as_posix()}\n' for p in sorted(fs)),encoding='utf8')
print(len(deps),sum(p.stat().st_size for p in fs))
# compare matched orthographic views
x=Image.new('RGB',(2060,1632),'#f7ead4');d=ImageDraw.Draw(x);font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',36)
d.text((45,28),'满满     /     正、侧、背同尺对照         ·         伏卧时镇面高 17 m',fill='#322f38',font=font)
for j,v in enumerate(['Front','Profile','Rear']):
 a=Image.open(rev/('G'+v+'.png')).convert('RGB');b=Image.open(rev/('Ice'+v+'.png')).convert('RGB')
 # let early mass show through final silhouette
 m=Image.blend(a,b,.62)
 for k,im in enumerate([a,m,b]):
  im.thumbnail((943 if j==1 else 511,438));x.paste(im,([28,552,1514][j],180+k*479))
for j,title in enumerate(['灰模','同投影叠合','精模']):
 d.text((41,119+j*479),title,fill='#874a37',font=font)
x.save(rev/'三视复核.jpg',quality=94)
x=Image.new('RGB',(1920,1620),'#24323d')
for j,name in enumerate(['Sleep','Cottage','Offering','Eyes','TravelEnd','StayEnd']):x.paste(Image.open(rev/'World'/(name+'.png')),(960*(j%2),540*(j//2)))
x.save(rev/'背上镇实机.jpg',quality=94)
x.thumbnail((940,840));x.save(rev/'背上镇实机小.jpg',quality=90)
