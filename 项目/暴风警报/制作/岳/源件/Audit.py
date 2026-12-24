# Run after the last Unity transfer and editor render.
from Motion import *
from PIL import Image,ImageDraw
from hashlib import sha256
import csv,re,subprocess,imageio_ffmpeg
root=Path(r'D:\やりたい放題\2D格斗')
dst=root/'Assets/Game/Content/StormYue'
def asset(f):return sha256(f.read_bytes()).hexdigest()
def audit():
 files=list(dst.rglob('*.meta'))
 db={re.search(r'^guid: ([a-f0-9]+)$',p.read_text(),re.M)[1]:p.with_suffix('') for p in files}
 assert len(db)==len(files) and all(f.exists() for f in db.values())
 pref=(dst/'Yue.prefab').read_text()
 guids=re.findall(r'guid: ([a-f0-9]+)',pref+(dst/'YueEnamel.mat').read_text())
 assert all(k in db for k in guids)
 actions=[p for k,p in db.items() if p.suffix=='.anim']
 assert len(actions)==50 and len([k for k in guids if db[k].suffix=='.anim'])==51
 for f in actions:
  txt=f.read_text()
  assert 'm_Name: '+f.stem[4:]+'\n' in txt and 'm_Legacy: 1' in txt
  assert set(re.findall(r'^    path: (.+)$',txt,re.M))==set(paths)
 assert asset(root/'Assets/Game/Content/Tables/tbstrike.json')==asset(Path('strikes.json'))
 print('Assets, guids, bindings OK',len(guids),len(paths),sum(p.stat().st_size for p in actions))
 sources=list(dst.rglob('*'))+[dst.with_suffix('.meta'),root/'Assets/Game/Content/Tables/tbstrike.json']+[root/'Assets/Game/Runtime/Storm'/f for f in ['Bout.cs','Fighter.cs','Contacts.cs','FightCamera.cs','Match.cs','FightInput.cs']]
 with (out/'Unity.sha256').open('w',encoding='utf8') as fp:
  for f in sorted(sources):
   if f.is_file():print(asset(f),f.relative_to(root).as_posix(),file=fp)
 refs=[p for p in Path(os.environ['TEMP']).glob('YueRef0410_*')]
 if refs:
  with (out/'Research.sha256').open('w',encoding='utf8') as fp:
   for f in sorted(refs):print(asset(f),f.name,file=fp)
def shots():
 model();mesh();base();attacks();init()
 with (out/'contacts.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  table=csv.writer(fp);table.writerow('片段,招名,出手,末帧,片尾,挂点,前缘X,Y,Z向镜头,判定极限,期间最远X,最远与极限接点差,风压主帧'.split(','))
  for k,(f,a,tip,p) in events.items():
   row=data[k];n=row['start']
   q=clips[k][n];x,y,z=np.rint(q[tip][:3,3]*10).astype(int)
   far=round(max(t[tip][0,3] for t in clips[k][n:n+a])*10)
   table.writerow([k,row['title'],n,n+a-1,len(clips[k])-1,tip,x,y,-z,row['reach'],far,far-row['reach']+150,f])
 print('rest height',(src.verts[:,1].max()-src.verts[:,1].min())/100)
 print('Walk support')
 for name,speed in [('WalkF',2.4),('WalkB',-1.7)]:
  for s,k in sides:
   t=12 if (name=='WalkF')!=(s==1) else 0
   foot=[clips[name][f]['Boot'+k][0,3]+f*speed for f in range(t,t+13)]
   print(name,k,round(np.ptp(foot),6))
 ref=Image.open('../设计/Yue.png').convert('RGB')
 stance=P(neutral,hip=(0,54),tor=0,turn=0,bend=0,nod=0,look=0,a=(-10,6,14,0),b=(10,6,14,0),r=(-21,47,0),l=(21,47,0),z=0,er=(0,0,1),el=(0,0,1),twist=-55)
 q=solve(stance)
 sims=[shot(q,486,800,0,55,120,a=v,aa=1.7) for v in [0,90,180]]
 views=[]
 for x,w in [(729,204),(1046,116),(1329,201)]:
  top=Image.new('RGB',(486,800),'#e8ded7');im=ref.crop((x-w,0,x+w,1024)).resize((int(1.5625*w),800));top.paste(im,((486-im.width)//2,0));views.append(top)
 montage([*views,*sims],3).save(out/'Volume.png')
 ims=[Image.open(out/('Unity_Pair'+x+'.png')).resize((800,450),Image.Resampling.LANCZOS) for x in ['Idle','Armour','Rush','Piston']]
 montage(ims,2).save(out/'PairsFinal.png')
 def take(k,f,fx=True):
  q=clips[k][f].copy()
  if not fx:
   for i in range(6):q['Wake'+str(i)]=tr(O,np.eye(3)*.00001)
  return shot(q,420,320,15,55,119,aa=1.35)
 montage([take(k,f,w) for w in [False,True] for k,f in [('QH',12),('QH',21),('Follow',5),('HitLight',1)]],4).save(out/'StrikeFx.png')
def reel():
 ff=imageio_ffmpeg.get_ffmpeg_exe()
 outp=subprocess.run([ff,'-hide_banner','-i',str(out/'Yue.mp4'),'-f','null','-'],capture_output=True,check=True)
 print(outp.stderr.decode('utf8','replace')[-125:])
paths=[]
for k in names:
 par=parents[k]
 paths.append((paths[names.index(par)]+'/' if par else '')+k)
for k in names:
 if k.startswith(('Thigh','Shin','Shoulder')):paths.append(paths[names.index(k)]+'/'+k+'Flex')
if __name__=='__main__':audit();shots();reel()

