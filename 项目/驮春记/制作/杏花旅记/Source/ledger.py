import hashlib,json, re,os
from pathlib import Path
from PIL import Image
os.chdir(Path(__file__).resolve().parents[1])
base=Path('D:/やりたい放題/驮春记')
desk=Path('D:/DevelopTools/Unity资深策划/spec/驮春记')
summer=['画面与交互','春种与实战','归镇与旅程']
def sh(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assets=[]
for d in [base/'Assets/SpringUI',base/'Assets/Resources/SpringUI']:
 assets.extend([p for p in d.rglob('*') if p.is_file()]+[d.with_suffix('.meta')])
assert not any(p.suffix in ['.cs','.dll','.asmdef'] for p in assets)
metas=[p for p in assets if p.suffix=='.meta']
guids={re.search('^guid: (.*)$',p.read_text(encoding='utf-8-sig'),re.M)[1] for p in metas}
assert len(guids)==len(metas)
Path('Proof/Assets.sha256').write_text(''.join(sh(p)+'  '+p.relative_to(base).as_posix()+'\n' for p in sorted(assets)),encoding='utf8')
files=[desk/(t+'.md') for t in summer]+list((base/'Tables/Generated/Json').glob('*.json'))+list((base/'Assets/Scripts/Journey').glob('*.cs'))+[base/'Assets/Scenes/Journey.unity',base/'Assets/Tests/Journey/PlayMode/JourneyPlayTests.cs']
Path('Proof/References.sha256').write_text(''.join(sh(p)+'  '+p.as_posix()+'\n' for p in sorted(files)),encoding='utf8')
for j,names in enumerate(['Title Route Trial2 EndWake','Title TitleNarrow Route Errands Stitches Trials Purchase Acquire Slot Pause Settings Help','Town Pier Battle Trial0 Trial1 Trial2 Exposure Clear','Opening Door Friend1 Friend2 Friend3 EndOffer EndWake EndValleys EndTogether EndTravel']):
 a=Image.new('RGB',(1600,450*((len(names.split())+1)//2)),'#18313c')
 for k,n in enumerate(names.split()):
  b=Image.open('Proof/Final/'+n+'.png');b.thumbnail((800,450),Image.Resampling.LANCZOS)
  a.paste(b,(800*(k%2)+(800-b.width)//2,450*(k//2)+(450-b.height)//2))
 a.save('Proof/'+['Overview','Book','Wild','Story'][j]+'.jpg',quality=95)
a=Image.new('RGB',(1600,1350),'#173744')
for i,n in enumerate(['Trial2','Purchase','Town']):
 for k,f in enumerate(['FirstPlay','Final']):
  b=Image.open('Proof/'+f+'/'+n+'.png');b.thumbnail((800,450));a.paste(b,(k*800,i*450))
a.save('Proof/Changes.jpg',quality=94)
print(len(assets),sum(p.stat().st_size for p in assets),len(metas))
for p in sorted(Path('Proof/Final').glob('*.png')):print(p.stem,Image.open(p).size)

