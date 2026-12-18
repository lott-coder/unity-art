"""Validate the handoff and export standalone layered SVG originals without changing the Unity project."""
from heavy import *
import re,sys,csv,zipfile,hashlib,xml.etree.ElementTree as ET
from collections import defaultdict
import yaml
def package(project):

 base=Path(project)/'Assets';sheets=base/'Backbeat/Art/Apai';hero=base/'Resources/Backbeat/Hero'
 assert set(book)=={p.stem for p in (hero/'Motion').glob('*.anim')}
 frames={};ident={};refs={}
 for path in sorted(sheets.glob('Apai_*.png')):
  atlas=Image.open(path).convert('RGBA')
  info=yaml.safe_load(path.with_suffix('.png.meta').read_text(encoding='utf-8-sig'))
  data=info['TextureImporter']; assert data['spritePixelsToUnits']==120
  ids={name:int(i) for name,i in data['spriteSheet']['nameFileIdTable'].items()}
  assert len(ids)==len(set(ids.values())) and 0 not in ids.values()
  for ob in data['spriteSheet']['sprites']:
   x,y,w,h=map(lambda k:int(ob['rect'][k]),('x','y','width','height'))
   name=ob['name'];assert name not in frames and ids[name]==int(ob['internalID']),name
   im=atlas.crop((x,atlas.height-y-h,x+w,atlas.height-y))
   u,v=ob['pivot']['x'],ob['pivot']['y']
   about=Image.new('RGBA',(512,384))
   about.paste(im,(256-round(w*u),320-h+round(h*v)))
   frames[name]=about
   ident[(ids[name],info['guid'])]=name
 pattern=r'value: \{fileID: (-?\d+), guid: (\w+), type: 3\}'
 ledger={a[0]:{int(k.split('=')[0]):k.split('=')[1] for k in a[3:]} for a in csv.reader((HERE/'timings.tsv').read_text().splitlines(),delimiter='\t')}
 scanned=set();n=0
 with zipfile.ZipFile(HERE/'阿拍第二版分层稿.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
  for name,(duration,loop,keys) in book.items():
   clip=(hero/'Motion'/(name+'.anim')).read_text()
   assert round(float(re.search(r'm_StopTime: (.+)',clip).group(1))*60)==duration
   seq=[ident[(int(i),guid)] for i,guid in re.findall(pattern,clip)]
   assert len(seq) in (len(keys),len(keys)+1)
   times=[round(float(i)*60) for i in re.findall(r'- time: (.+)',clip)]
   assert times[:len(keys)]==list(ledger[name]),(name,times)
   for (t,p),current in zip(keys,seq):
    assert ledger[name][t]==current,(name,t,current)
    src=draw(p);ET.fromstring(src)
    assert render(p).tobytes()==frames[current].tobytes(),(name,t,current)
    scanned.add(current);n+=1
    archive.writestr(f'{name}/{t:02d}.svg',src)
   if len(seq)>len(keys):assert seq[-2]==seq[-1]
 print('clips',len(book),'exposures',n,'unique',len(scanned),'reserve',set(frames)-scanned)
if __name__=='__main__':package(sys.argv[1])
