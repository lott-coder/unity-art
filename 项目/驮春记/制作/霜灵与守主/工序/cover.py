from PIL import Image,ImageDraw,ImageFont
from design import names
from pathlib import Path
from collections import Counter
import sys,json,hashlib,re,csv
p=Path('校验/Unity')
base=Image.open(p/'Hantuan_0.jpg').getpixel((0,0))
im=Image.new('RGB',(2256,1570),base);d=ImageDraw.Draw(im)
def label(x,y,t,size,col,b=False):
 d.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if b else '')+'.ttc',size),fill=col)
ink='#1a3742';red='#a43f32'
label(80,37,'驮春记',73,ink,True);label(414,68,'山 野 异 灵 志    /    霜 灵 与 守 主',35,red)
label(1816,64,'Unity    角色近景',36,ink)
d.line((80,163,2175,163),'#897362',3)
for i,n in enumerate(names):
 a=Image.open(p/(n+'_0.jpg'))
 box=a.crop((180 if i!=4 else 45,0,1420 if i!=4 else 1555,1000));box.thumbnail((732,561),Image.Resampling.LANCZOS)
 x=i%3*735+26;y=i//3*680+180
 im.paste(box,(x+(732-box.width)//2,y+(560-box.height)//2))
 label(x+148,y+566,['寒团','雪雀','壳獾','石背狛','断线鸢','霜冠鹿'][i],45,ink,True)
 label(x+359,y+577,['收圆前扑','振翅落冰','伏低直冲','负石镇溪','纸燕离线','冻枝戴霜'][i],32,red)
im.save('校验/春山六灵.jpg',quality=95);im.resize((1250,870)).save('校验/小样.jpg',quality=93)
proj=Path(sys.argv[1]);lab=Path(sys.argv[2]);paths=[]
for folder in [Path('Assets/SpringFauna'),Path('Assets/Resources/SpringFauna')]:
 paths+=[(proj/folder).with_suffix('.meta')]+list((proj/folder).rglob('*'))
paths=[v for v in paths if v.is_file()]
def h(f):return hashlib.sha256(f.read_bytes()).hexdigest()
d={};refs=set();uuids=set()
for f in paths:
 rel=f.relative_to(proj);d[rel.as_posix()]=h(f)
 if f.suffix in ('.asset','.prefab','.anim','.png','.mat'):assert h(lab/rel)==d[rel.as_posix()],str(rel)
 if f.suffix=='.meta':uuids.add(re.search(rb'^guid: (\w+)',f.read_bytes(),re.M)[1])
 elif f.suffix in ('.prefab','.mat'):refs.update(re.findall(rb'guid: (\w+)',f.read_bytes()))
for ref in refs-uuids:assert ref.startswith(b'00000000000'),ref
assert len(uuids)==sum(f.suffix=='.meta' for f in paths)
cv=list(csv.DictReader(open('校验/Final.csv')))
print(len(d),len(uuids),len(refs),len(cv),sum(int(c['frames'])+1 for c in cv),min(float(c['low']) for c in cv),max(float(c['loopGap']) for c in cv))
json.dump(d,open('校验/Manifest.json','w'),indent=1)

