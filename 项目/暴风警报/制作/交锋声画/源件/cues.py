"""用正式策划表逐行输出原文件地址，对照 Cue.Start / Swing / Hit。"""
import json,csv,sys
from pathlib import Path
G=Path(sys.argv[1])/'Assets/Game/Content'; D=G/'StormImpact'
R=Path(__file__).resolve().parent.parent
def key(w,fx=False):
 if not w:return ''
 x=('SSFX_' if fx else 'SS_')+w
 assert len(list(D.rglob(x+('.prefab' if fx else '.wav'))))==1,x
 return x
def route(k):
 side,m=k.split('_');lan=side=='Ran';L='LMH'
 if m=='Throw':return '','Reach','Throw','Throw'
 if m=='Follow':return 'Relatch','Second','HitSecond','YueSecond'
 if m[0] in 'QFDB':
  return ({
   'Q':('Draw','Quick','HitCut','LanCut'),
   'F':('Draw','Rain','HitRain','LanRain'),
   'D':('','RiseCut','HitCleave' if m[-1]=='H' else 'HitCut','LanCleave' if m[-1]=='H' else 'LanCut'),
   'B':('','Tide','HitCut','LanCut')} if lan else {
   'Q':('Prime','Rush','HitDrive','YueDrive'),
   'D':('','Upper','HitHammer','YueHammer'),
   'B':('','Slide','HitKickH','HeavyKick')})[m[0]]
 p=m[-2];j=L.index(p)
 if m[-1]=='K':
  w='Sweep' if m[0]=='C' else 'Heel' if m=='HK' and not lan else 'Kick'+p
  return '',w,'HitKick'+p,'Kick' if p!='H' else 'HeavyKick'
 if lan:
  if m=='LP' or m[0]=='C':return '','Hilt','HitTap','LanTap'
  return ('','Cleave','HitCleave','LanCleave') if p=='H' else ('','Cut','HitCut','LanCut')
 return '',('Jab','Cross','Hammer')[j],('HitJab','HitCross','HitHammer')[j],('YueJab','YueCross','YueHammer')[j]
rows=json.loads((G/'Tables/tbstrike.json').read_text('utf-8-sig'))
assert len({r['id'] for r in rows})==60
with (R/'招式接入.csv').open('w',encoding='utf-8-sig',newline='') as o:
 w=csv.writer(o)
 w.writerow(['Strike ID','招式','当前首次有效帧','当前命停帧','Start 可选音','Swing 出手音','Hit 真命中音','Hit 接点预制件','接点局部旋转Z°(向右)','建议缩放'])
 for r in rows:
  k=r['id'];start,wind,h,fx=route(k);m=k.split('_')[1]
  angle=0; scale=1
  if m[0]=='D':angle=-90 if fx=='LanCleave' else 72
  if m[0]=='B':angle=9 if fx=='LanCut' else 0
  if m.startswith('J'):angle=-27
  if k=='Yue_HK':angle=-70
  if m=='MK' or m in ['CMK','JMK']:scale=1.16
  if k.startswith('Ran_C') and m[-1]=='P':scale={'L':1,'M':1.1,'H':1.23}[m[-2]]
  if m in ['QL','DL','BL','JLP']:scale=.86
  if fx in ('YueDrive','YueSecond','LanRain'):scale*={'YueDrive':.87,'YueSecond':.78,'LanRain':.86}[fx]
  scale=round(scale,2)
  w.writerow([k,r['title'],r['start'],r['stop'],key(start),key('Air'+wind),key(h),key(fx,True),angle,scale])
print('All',len(rows),'move keys and referenced addresses verified')
