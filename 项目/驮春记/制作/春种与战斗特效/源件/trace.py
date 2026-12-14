import hashlib,sys,re
from pathlib import Path
p=Path(sys.argv[1])
base=Path(__file__).resolve().parents[1]/'预览'
def h(f):return hashlib.sha256(f.read_bytes()).hexdigest()
for doc in ('交付','依赖'):
 data=(base/(doc+'.sha256')).read_text(encoding='utf-8').splitlines()
 for item in data:
  value,k=item.split('  ',1)
  assert h(p/k)==value,k
 print(doc,len(data))
s=[]
for q in ['Assets/Scripts/Combat/CombatEffects.cs','Assets/Scripts/World/EndingEffects.cs','Assets/Scripts/Combat/CombatDirector.cs','Assets/Scripts/Combat/CombatRules.cs','Assets/Scripts/Combat/CombatView.cs','Assets/Scripts/Combat/CombatActor.cs','Assets/Scripts/Combat/CombatEnemy.cs','Assets/Scripts/Combat/CombatMotion.cs','Assets/Scripts/Combat/CombatInk.cs','Assets/Scripts/World/WorldDirector.cs','Assets/Scripts/World/WorldMap.cs','Assets/Scripts/World/WorldEnding.cs','Assets/Scripts/World/TownCast.cs','Assets/Resources/SpringCfg/tbparam.json','Assets/SpringCast/Motions/Qinghe_ReturnSeed.anim','Assets/Resources/SpringCast/Qinghe.prefab','D:/DevelopTools/Unity资深策划/spec/驮春记/春种与实战.md']:
 f=p/q
 s.append(f'{f.as_posix()}    {h(f)}')
 for n,l in enumerate(f.read_text('utf-8-sig').splitlines(),1):
  if re.search(r'SpringFX|_Wall|_Arena|_Safe|OfferingRise|ManmanBloom|VeinReturn|WorldEffect|WarmRadius|RecallRadius|RecallArea|class CombatInk|InPreview|enum AttackState|Area = new AttackArea|AttackState.Striking|Track\(\)|Cue.Peel|Cue.Break|\.69f|\.65f|\.28f|3\.88f|7\.36f|2\.7f|fieldOfView|pitch =|radius = n|Play\(0, "ReturnSeed"|path: Offering|m_Name: Qinghe|## R[1-5]|AC1',l):
   s.append(f'  {n}    {l.strip()}')
(base/'依据.txt').write_text('\n'.join(s),encoding='utf-8')

