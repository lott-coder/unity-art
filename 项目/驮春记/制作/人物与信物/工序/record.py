from pathlib import Path
import json,hashlib,re,shutil
from PIL import Image,ImageOps
P=Path(r'D:\やりたい放題\驮春记');W=Path.cwd()
out=Image.new('RGB',(1920,960),'#fff3d7')
for j,n in enumerate(['Run','Empty','DodgeL0','DodgeL1','DodgeL2','DodgeL3','DodgeR0','DodgeR1','DodgeR2','DodgeR3']):
 a=Image.open('Unity_Game'+n+'.png')
 if j<2:out.paste(a.crop((80,160,560,480)),(j*480+480,0))
 else:out.paste(a.crop((80,160,560,480)),((j-2)%4*480,(1+(j-2)//4)*320))
from PIL import ImageDraw, ImageFont
d=ImageDraw.Draw(out)
F=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',30)
for j,s in enumerate(['春种在身','落地后','左闪 · 起','左闪 · 收','回春 · 伸手','回春 · 收手','右闪 · 起','右闪 · 收','回春 · 伸手','回春 · 收手']):
 x,y=((j+1)*480,0) if j<2 else (((j-2)%4)*480,320*(1+(j-2)//4))
 d.rectangle((x,y,x+479,y+319),outline='#506068',width=1)
 d.text((x+12,y+8),s,font=F,fill='#fff3d7')
for x,ss in [(32,['驮春记   /   背影读数','探索    28°    6.3 m','战斗    33°    7.6 m']),(1480,['视场角    54°','固定机位、横移摆位','未叠加战斗特效'])]:
 for j,s in enumerate(ss):d.text((x,76+j*60),s,font=F,fill='#283a42')
out.save('复核/机位.png')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files={}
for sub in ['Assets/SpringCast','Assets/Resources/SpringCast']:
 for f in list((P/sub).rglob('*'))+[P/(sub+'.meta')]:
  if f.is_file():files[f.relative_to(P).as_posix()]=digest(f)
assert not any(n.endswith(('.cs','.asmdef'))for n in files)
assetIds={re.search('^guid: (.+)$',(P/n).read_text(encoding='utf8'),re.M)[1] for n in files if n.endswith('.meta')}
assert len(assetIds)==sum(n.endswith('.meta')for n in files)
unknown=set()
for n in files:
 if n.endswith(('.controller','.mat','.prefab','.anim')):
  unknown.update(g for g in re.findall('guid: ([a-z0-9]{32})',(P/n).read_text(encoding='utf8')) if g not in assetIds and not g.startswith('0000000000000000'))
print('GUID',len(assetIds),'unknown',unknown)
assert not unknown
refs={}
for n in ['Combat/CombatActor','Combat/CombatDirector','Combat/CombatMotion','Combat/CombatView','World/TownCast','World/WorldEnding']:
 f=P/'Assets/Scripts'/(n+'.cs')
 refs[str(f)]={'sha256':digest(f),'lines':{j:ln.strip()for j,ln in enumerate(f.read_text(encoding='utf-8-sig').splitlines(),1) if any(q in ln for q in ('RunSpeed','Play(','PlayerPose','SeedOnBack','fov','fieldOfView','pitch = 28','6.3f','Drink','ReturnSeed','SeedCarried','SpringCast/','Down;','SwingDuration =>'))}}
Path('复核/Manifest.json').write_text(json.dumps(dict(unity=str(P),files=files,readOnly=refs,source=digest(Path('源件/SpringCast.blend'))),ensure_ascii=False,indent=2),encoding='utf8')
print(len(files))


