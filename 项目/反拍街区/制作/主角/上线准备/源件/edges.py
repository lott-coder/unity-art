from readplay import *
from PIL import Image,ImageDraw,ImageFont
font=ImageFont.truetype('msyhbd.ttc',23)
small=ImageFont.truetype('consolab.ttf',18)
ink='#14132a';cream='#fff5d7';amber='#ffb629';ice='#94ebff'
def input_at(k):
 v=data[k]
 return [(i,int(v[i-1]['beat']),r['move']) for i,r in enumerate(v) if r['input']=='Kick']
checks={
 'MioFirst':[(14,'BatBeat'),(13,'BatDrop')],
 'MioLast':[(30,'BatBeat'),(28,'BatDrop')],
 'MioSlideFirst':[(14,'BatBeat'),(13,'BatDrop')],
 'MioDash':[(30,'BatBeat'),(20,'BatDrop')],
 'MioEarly':[(13,'BatSweep'),(13,'BatDrop')],
 'MioAfter':[(31,'BatSweep'),(13,'BatDrop')],
 'MioJustBefore':[(14,'BatBeat'),(12,'BatBeat')],
 'MioJustAfter':[(14,'BatBeat'),(29,'BatBeat')]}
with (dest/'拍窗边缘.tsv').open('w',encoding='utf-8-sig') as log:
 log.write('test\tf\tpressAt\tpriorSprite\tafterPress\tcues\n')
 for k,expect in checks.items():
  got=input_at(k)
  assert [s[1:] for s in got]==expect,(k,got)
  for i,b,m in got:
   log.write('\t'.join([k,str(i),str(b),data[k][i-1]['body'],m,data[k][i]['events']])+'\n')
  if k in ['MioJustBefore','MioJustAfter']:assert all(r['move']!='BatDrop' for r in data[k])
board=Image.new('RGB',(1260,1430),ink);d=ImageDraw.Draw(board)
cases=[('MioEarly',0,'早按接横扫'),('MioFirst',0,'挑月首帧'),('MioLast',0,'挑月末帧'),('MioAfter',0,'晚按接横扫'),('MioJustBefore',1,'未接落星'),('MioFirst',1,'续拍首帧'),('MioLast',1,'续拍末帧'),('MioJustAfter',1,'未接落星')]
for z,(key,part,caption) in enumerate(cases):
 i,age,move=input_at(key)[part];x=z%2*630;y=z//2*357
 d.text((x+16,y+12),f'第 {part+1} 拍   /   {age:02}     {caption}',font=font,fill=amber if z in [1,2,5,6] else cream)
 d.text((x+602,y+17),move,font=small,fill=ice,anchor='ra')
 j=i+({'BatBeat':6,'BatDrop':7,'BatSweep':7}[move] if not z in [4,7] else 1)
 for a,t in enumerate([i-1,j]):
  tile=Image.open(folder/key/f'{t:03}.jpg').crop((449,122,855,513)).resize((310,298),Image.Resampling.LANCZOS);board.paste(tile,(x+a*311+3,y+53))
  d.text((x+a*311+12,y+58),f'F{t:03}',fill=cream,font=small)
board.save(dest/'拍窗边缘.jpg',quality=95,subsampling=0)
print('16 edges verified.')
for k,n in [('MioCharge',7),('MioLate',7),('ApaiHeavy',5)]:
 rows=data[k];j=next(t for t,r in enumerate(rows) if 'Hit.' in r['events'])
 assert all(r['age']==rows[j]['age'] and rows[j]['body']==r['body'] for r in rows[j:j+n+1]) and rows[j+n+1]['age']!=rows[j]['age']
for k in ['ApaiShow','ApaiBoss','ApaiLeft','MioShow','MioBoss','MioMiss','RinShow','RinGunBoss','RinPop','RinLeft']:
 expect=[8,15,22,29,46] if k.startswith('Apai') else [10,58] if k.startswith('Mio') else [6,12,18,35]
 assert [int(v['age']) for v in data[k] if v['super']!='-' and any(g+'.' in v['events'] for g in ['Hit','Armored','Break'])]==expect,k
print('3 holds and 10 performances confirmed.')
