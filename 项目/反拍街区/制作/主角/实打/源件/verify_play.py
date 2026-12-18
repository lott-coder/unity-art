"""Verify the two captures at identical simulation ticks, including any delayed strike."""
from pick import *
from collections import Counter
import json
import re,shutil
def freeze(seq,i,key):
 return max(0,next(n for n,r in enumerate(seq[i:]) if r[key]=='False')-1)
def cue(r):
 return next((c.split('.')[0] for c in r['cues'].split(',') if c.startswith(('Hit.','Block.','Break.','Armored.','TakeHit.'))),None)
def compare():
 a=rows('Old');b=rows('New')
 assert list(a)==list(b) and len(a)==62
 assert sum(map(len,b.values()))==4386
 diffs=Counter(c for k in a for i,j in zip(a[k],b[k],strict=True) for c in i if i[c]!=j[c])
 assert set(diffs)=={'body'}
 table=['take\tf\tmove\tage\tresult\tplayerExtra\tenemyExtra\told\tnew\tthrough\ttarget\tgap\tz\tflip']
 cfg=Path('D:/やりたい放題/2D肉鸽/Assets/Resources/Backbeat/Config')
 tabledata={item['id']:item for fname in ('tbmove','tbaction') for item in json.loads((cfg/(fname+'.json')).read_text(encoding='utf-8-sig'))}
 table[0]+='\ttableKey\tstrike\tlink\tlength\tstop'
 count=Counter();holds={}
 for k,seq in b.items():
  holds[k]=[]
  for i,r in enumerate(seq):
   assert int(r['f'])==i and r['body']!='-'
   kind=cue(r)
   if not kind:continue
   count[kind]+=1
   h=freeze(seq,i,'hold');e=freeze(seq,i,'eHold');holds[k].append((h,e))
   if kind=='TakeHit': assert h==3 and r['age']=='0' and e==3 and (r['flip']=='True')==k.endswith('Rear')
   elif h==0:assert k in ('AMatrix','ADriveFinal','ACrush') and e>0
   else:assert h==e>0
   if kind=='Break':assert min(h,e)>=8
   config='BatO2' if r['move']=='BatO3' else r['move']
   rule=tabledata.get(config,{})
   if kind!='TakeHit':
    assert int(r['age'])==rule['strike'],(k,config,r['age'],rule['strike'])
    stop=rule['stop']
    expected=max(stop,8) if kind=='Break' else min(stop,4 if kind=='Armored' else 2) if kind in ('Block','Armored') else stop
    assert e==expected,(k,config,e,expected)
   for duration,keys in [(h,('body','age','hx','hz')),(e,('enemy','eAge','ex','ez'))]:
    assert all(t[field]==r[field] for t in seq[i:i+duration+1] for field in keys),(k,i)
   after=seq[i+h+1]
   if h:assert after['age']!=r['age'] or after['move']!=r['move'],(k,i)
   table.append('\t'.join([k,r['f'],r['move'],r['age'],kind,str(h),str(e),a[k][i]['body'],r['body'],after['body'],r['enemy'],str(round(float(r['ex'])-float(r['hx']),3)),r['ez'],r['flip'],config,*[str(rule.get(field,'')) for field in ('strike','link','length','stop')]]))
  if k.endswith('Miss'):assert not holds[k] and not any('True' in (r['hold'],r['eHold']) for r in seq)
 for k,durations in {'AJJU':[2,3,7],'AFull':[9],'MFull':[10],'MArcFull':[10],'RFull':[9],'RGunFull':[7],'RSwap':[2,3,2,1,1,4,7],'ABreak':[2,2,8],'MHeavyBreak':[2,2,8],'MBoss':[4],'RBoss':[4]}.items():
  assert [p[0] for p in holds[k]]==durations,(k,holds[k])
 for k,seq in rows('Late').items():
  r=next(r for r in seq if cue(r))
  assert int(r['age'])==12 and r['late']=='3' and r['body'].endswith('_09')
  assert r['body']==next(u for u in b['RJump' if k.endswith('High') else k[:-4]] if cue(u))['body']
 (dst/'接触.tsv').write_text('\n'.join(table)+'\n',encoding='utf8')
 for k in ['Old','New','Late']:shutil.copyfile(tmp/k/'Shots.tsv',dst/(k+'.tsv'))
 print(diffs,count,len(table)-1,'input cases',len(holds),'two-sided',sum(h==e and h>0 for v in holds.values() for h,e in v))
if __name__=='__main__':compare()
