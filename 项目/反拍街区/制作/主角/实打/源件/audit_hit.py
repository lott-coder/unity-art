"""Read .anim + texture metadata without a Unity cache and rebuild every exposure."""
from print_hit import *
base=here
import re,yaml,xml.etree.ElementTree as xml

def originals():
 d={}
 with zipfile.ZipFile(e.old/'阿拍第二版分层稿.zip') as z:
  for item in z.namelist():
   k,t=item[:-4].split('/')
   d[oldids[A,k,int(t)]]=z.read(item).decode()
 for f in [e.here/'原画.zip',g.base/'地面承力原画.zip',v.here/'逐日原画.zip',mt/'母带原画.zip']:
  with zipfile.ZipFile(f) as z:
   for item in z.namelist():
    if item.endswith('.svg'): d[item[:-4]]=z.read(item).decode()
 return d
def validate(project):
 old=originals()
 root=Path(project)/'Assets'
 sprites={};byid={};used={};new=set()
 cols={r[1]:r for r in [line.split('\t') for line in (base/'sprites.tsv').read_text().splitlines()]}
 for pg in sorted(set(row[0] for row in cols.values())):
  page=root/'Backbeat/Art'/pg.split('_')[0]/(pg+'.png')
  a=Image.open(page).convert('RGBA')
  info=yaml.safe_load(page.with_suffix('.png.meta').read_text(encoding='utf-8-sig'))
  imp=info['TextureImporter'];assert imp['spritePixelsToUnits']==120
  ids=imp['spriteSheet']['nameFileIdTable']
  assert len(ids)==len(set(ids.values())) and 0 not in ids.values()
  if pg in (base/'pages.tsv').read_text().splitlines():
   assert set(ids)=={k for k,v in cols.items() if v[0]==pg}
   assert imp['mipmaps']['enableMipMap']==0
   new.update(ids)
  for cel in imp['spriteSheet']['sprites']:
   n=cel['name'];ident=(int(ids[n]),info['guid'])
   assert n not in sprites and int(cel['internalID'])==ident[0]!=0 and ident not in byid
   if n not in cols:continue
   x,y,w,h=[int(cel['rect'][v]) for v in ('x','y','width','height')]
   u,v=cel['pivot']['x'],cel['pivot']['y']
   ax,ay=round(w*u),round(h*v)
   assert [pg,n,*map(str,(x,y,w,h,ax,ay))]==cols[n]
   crop=a.crop((x,a.height-y-h,x+w,a.height-y))
   sprites[n]=(crop,ax,ay)
   byid[ident]=n
 hero=root/'Resources/Backbeat/Hero'
 total=0
 for line in (base/'timings.tsv').read_text().splitlines():
  who,k,end,loop,*es=line.split('\t')
  poses=book[who,k][2]
  clip=(hero/('MioMotion' if who=='Mio' else 'RinMotion' if who=='Rin' else 'Motion')/(k+'.anim')).read_text()
  assert round(float(re.search(r'm_StopTime: (.+)',clip)[1])*60)==int(end)==book[who,k][0] and f'm_LoopTime: {loop}' in clip
  seq=[byid[(int(i),g)] for i,g in re.findall(r'value: \{fileID: (-?\d+), guid: (\w+), type: 3\}',clip)]
  times=[round(float(i)*60) for i in re.findall(r'- time: (.+)',clip)]
  assert len(times)==len(seq) and len(seq) in (len(es),len(es)+1) and len(es)==len(poses)
  for i,(t,po) in enumerate(poses.items()):
   n=seq[i];total+=1
   assert times[i]==t and es[i]==str(t)+'='+n
   src,(ox,oy)=source(who,po)
   if n not in new:
    src=old[n]
    ox,oy=map(int,re.search(r'viewBox="-([0-9]+) -([0-9]+)',src).groups())
    if n.startswith('Mio_') and oy>480:oy=840
    if n.startswith('Apai_') and oy>320:oy=576 if 'height="800"' in src else 680
    if n.startswith('Rin_'):oy=688 if 'height="944"' in src else 512
   if n not in used:
    xml.fromstring(src)
    crop,ax,ay=sprites[n]
    expected=e.raster(src)
    restored=Image.new("RGBA",expected.size)
    restored.paste(crop,(ox-ax,oy-crop.height+ay))
    assert restored.tobytes()==expected.tobytes(),(k,n,t)
    used[n]=src
   assert src==used[n]
  assert times[-1]==int(end)-1 and (len(seq)==len(es) or seq[-2]==seq[-1])
 with zipfile.ZipFile(base/'实打原画.zip') as f:
  assert new=={s[:-4] for s in f.namelist()}
  for s in f.namelist():assert f.read(s).decode()==used[s[:-4]]
 print('Verified',len(book),'native clips',total,'keys',len(used),'unique sprites',len(new),'new SVGs',len(used)-len(new),'existing sprites')
if __name__=='__main__':validate(sys.argv[1])
