from encore import *
import re,yaml,xml.etree.ElementTree as xml
from PIL import ImageChops
def check(project):
 root=Path(project)/'Assets'
 sprites={};ident={};used={};names=set()
 for page in sorted((root/'Backbeat/Art').glob('*/*.png')):
  if page.parent.name not in ('Mio','Apai'):continue
  a=Image.open(page).convert('RGBA')
  info=yaml.safe_load(page.with_suffix('.png.meta').read_text(encoding='utf-8-sig'))
  imp=info['TextureImporter'];assert imp['spritePixelsToUnits']==120
  ids=imp['spriteSheet']['nameFileIdTable'];assert len(ids)==len(set(ids.values())) and 0 not in ids.values()
  for e in imp['spriteSheet']['sprites']:
   n=e['name']
   assert n not in sprites and int(e['internalID'])==int(ids[n])
   x,y,w,h=[int(e['rect'][v]) for v in ('x','y','width','height')]
   u,v=e['pivot']['x'],e['pivot']['y']
   crop=a.crop((x,a.height-y-h,x+w,a.height-y))
   sprites[n]=(crop,round(w*u),round(h*v))
   ident[(int(ids[n]),info['guid'])]=n
 hero=root/'Resources/Backbeat/Hero'
 for line in (here/'timings.tsv').read_text().splitlines():
  who,k,end,loop,*es=line.split('\t')
  book=mio if who=='Mio' else apai
  clip=(hero/('MioMotion' if who=='Mio' else 'Motion')/(k+'.anim')).read_text()
  assert round(float(re.search(r'm_StopTime: (.+)',clip)[1])*60)==int(end)
  seq=[ident[(int(i),g)] for i,g in re.findall(r'value: \{fileID: (-?\d+), guid: (\w+), type: 3\}',clip)]
  times=[round(float(i)*60) for i in re.findall(r'- time: (.+)',clip)]
  assert len(times)==len(seq) and len(seq) in (len(es),len(es)+1)
  for i,(t,po) in enumerate(book[k][2]):
   n=seq[i]
   assert times[i]==t and es[i]==str(t)+'='+n
   src=drawkey(book,po)
   if "_Live_High" in n:
    dz,cel=arcpose(who,k if k in ("UltimateEcho","BatCharge") else "Ultimate",t,po)
    src=compose(who,cel,dz)
   if n not in used:
    xml.fromstring(src)
    crop,ax,ay=sprites[n]
    dims,x,y=((768,704),384,480) if book is mio else ((512,384),256,320)
    if "_Live_High" in n:y+=360;dims=(dims[0],dims[1]+360)
    restored=Image.new("RGBA",dims)
    restored.paste(crop,(x-ax,y-crop.height+ay))
    assert restored.tobytes()==raster(src).tobytes(),(k,n,t)
    used[n]=src
   assert src==used[n]
  assert len(seq)==len(es) or seq[-2]==seq[-1]
  names.add((who,k))
 with zipfile.ZipFile(here/'原画.zip') as f:
  assert {n for n in used if '_Live_' in n}<={s[:-4] for s in f.namelist()}
  for s in f.namelist():
   if s[:-4] in used:assert f.read(s).decode()==used[s[:-4]]
   else:assert s[:-4] in sprites
 print('Verified',len(names),'clips',sum(len(x[2]) for b in (mio,apai) for x in b.values()),'keys',len(used),'unique references',sum('_Live_' in n for n in used),'new cels')
if __name__=='__main__':check(sys.argv[1])
