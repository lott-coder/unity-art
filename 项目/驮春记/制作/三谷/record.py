from pathlib import Path
from hashlib import sha256
import re
art=Path.cwd().parents[3]
p=Path('D:/やりたい放題/驮春记')
planning=Path('D:/DevelopTools/Unity资深策划/spec/驮春记')
def hashfile(f):
 return sha256(f.read_bytes()).hexdigest()
def make():
 source=[(art/'knowledge/工作台/关卡空间复查.md','Windbreaker'),(art/'规范/3D设计图验收.md','正交'),(art/'规范/3D关卡空间设计与验收.md','俯视图'),(planning/'画面与交互.md','## R1'),(planning/'归镇与旅程.md','每地路线'),(planning/'春种与实战.md','半径'),(p/'Assets/Scripts/World/WorldMap.cs','SetBridge'),(p/'Assets/Scripts/World/TownCast.cs','AddToken'),(p/'Assets/Scripts/World/WorldDirector.cs','radius ='),(p/'Assets/Scripts/Combat/CombatMotion.cs','pitch = 28'),(p/'Assets/Tests/World/PlayMode/WorldJourneyTests.cs','FromCottageToThreeValleysAndBack'),(p/'Tables/Generated/Json/tberrand.json','hint'),(art/'项目/独立练习/霁翎/预览/Eira_Turnaround.png',''),(art/'项目/独立练习/霁翎/预览/Eira_Portrait.png',''),(art/'项目/驮春记/制作/背上镇/源件/snow.py','def horizon')]
 report=[]
 for f,k in source:
  line=[] if not k else [j+1 for j,v in enumerate(f.read_text('utf-8-sig').splitlines()) if k in v]
  assert not k or line,(f,k)
  report.append(f'{hashfile(f)}  {f}  {k}  {line}')
 Path('预览/依据核对.txt').write_text('\n'.join(report),'utf8')
 files=[]
 for f in [p/'Assets/ApricotValleys',p/'Assets/Resources/Valleys']:
  files.extend([f.with_suffix('.meta')]+[k for k in f.rglob('*') if k.is_file()])
 ids={};used=set()
 for f in files:
  if f.suffix=='.meta':
   k=re.search(r'^guid: ([a-f0-9]{32})',f.read_text('utf8'),re.MULTILINE).group(1)
   assert k not in ids;ids[k]=f
  if f.suffix in ('.mat','.prefab','.anim'):used.update(re.findall(r'guid: ([0-9a-f]{32})',f.read_text('utf8')))
  if f.suffix!='.meta':assert Path(str(f)+'.meta').is_file(),f
  assert f.suffix in ('.asset','.mat','.meta','.png','.prefab','.anim'),f
 print('GUID',len(ids),'total',len(files),'external',used-set(ids),'bytes',sum(f.stat().st_size for f in files))
 assert all(g.startswith('0000000000000000') for g in used-set(ids))
 Path('工程清单.sha256').write_text('\n'.join(f'{hashfile(f)}  {f.relative_to(p).as_posix()}' for f in sorted(files))+'\n','utf8')
if __name__=='__main__':make()
