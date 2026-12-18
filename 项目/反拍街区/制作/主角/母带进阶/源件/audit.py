"""Read .anim + texture metadata without a Unity cache and rebuild every exposure."""
from master import *
book=rec
source=art
base=here
import re,yaml,xml.etree.ElementTree as xml

def validate(project):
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
 with zipfile.ZipFile(base/'母带原画.zip') as f:
  assert new=={s[:-4] for s in f.namelist()}
  for s in f.namelist():assert f.read(s).decode()==used[s[:-4]]
 print('Verified',len(book),'native clips',total,'keys',len(used),'unique sprites',len(new),'new SVGs',len(used)-len(new),'existing sprites')
if __name__=='__main__':validate(sys.argv[1])
