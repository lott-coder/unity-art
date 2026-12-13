from pathlib import Path
import json,sys
root=Path(__file__).resolve().parent.parent
p=Path(sys.argv[1])
moves=json.loads(Path('D:/Learning/Unity/潮痕放映社/Assets/Resources/TideData/tbmove.json').read_text(encoding='utf-8-sig'))
timing={m['Id']:m for m in moves}
all=[]
for i,order in enumerate([[11,12],[21,22],[32,31],[41,42,43],[51,52,0,53]]):
 frames=[];sfx=''
 def show(c,zh,duration,start=0,stop=None,blend=0):
  if stop is None:stop=start+duration
  for j in range(duration):
   time=start+(stop-start)*j/duration;f=min(1,(j+1)/max(1,blend));w=f*f*(3-2*f)
   frames.append([c+sfx,time,w,zh])
 show('Idle','待机',59)
 for mi in order:
  if mi==0:
   show('OpenScreen','银幕展开',30,0,29);sfx='P2';show('Idle','二阶段',20,0,None,3);continue
  move=timing[mi];hits=move['Hits']
  for h in range(max(1,hits)):
   n=round(move[['WindupMs','Gap1Ms','Gap2Ms'][h]]*.03)
   key=f'M{mi}_{h+1}';mid=(h>0 and mi in [12,41,53])
   if mid:show('ParryMid','中途弹反',5,0,5)
   zh=move['Name']+('   '+str(h+1)+' / '+str(hits) if hits>1 else '')
   show(key,zh,n-5*mid,24*5*mid/n,24,3 if mid or h==0 else 2)
  if mi==order[-1]:show('ParryEnd','末拍弹反',21,0,21)
  else:show(key,'回势',6,24,30)
  show('Idle','待机',12,0,None,3)
 show('Hit','受击',12);show('Break','破势',18);show('Down','软倒',20);show('Rise','起身',15,0,None,3);show('Idle','待机',12,0,None,3);show('Exit','退场',30,0,29)
 print(i,len(frames))
 (p/f'play{i}.txt').write_text('\n'.join(f'{c} {t:.6f} {w:.4f}' for c,t,w,z in frames))
 all.append(frames)
(p/'edit.json').write_text(json.dumps(all,ensure_ascii=False),encoding='utf-8')
