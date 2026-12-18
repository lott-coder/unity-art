from take import *
import csv
from collections import defaultdict
src=rev/'预览'
data=defaultdict(list)
for row in csv.DictReader((src/'Live.tsv').read_text().splitlines(),delimiter='\t'):data[int(row['take'])].append(row)
report=[];tested=set();checks=0
for i in sorted(data):
 rows=data[i];a=rows[0];seen=[]
 for r in rows:
  k=r['move'];t=int(r['age']);who=r['artist']
  if r['cross'] and int(r['age'])==24:
   assert r['cross']==current(clips['Apai','UltimateEcho'][1],24)
  if not any(evt in r['cues'].split(',') for evt in ['Hit.'+k,'KO.'+k]):continue
  if k in contacts:
   assert t==contacts[k][0],(i,t,k)
   assert r['sprite']==current(clips[who,k][1],t),(r['sprite'],t,k)
   tested.add(k);checks+=1
  seen.append(k+'@'+r['frame']+'/'+str(t))
 report.append([str(i),a['artist'],a['input'],str(max(int(r['charge']) for r in rows)),','.join(seen),str(any('Perfect.' in r['cues'] for r in rows))])
assert set(contacts)==tested,set(contacts)-tested
print('checked',checks,'hit/KO events',len(tested),'distinct moves',sum(map(len,data.values())),'ticks')
(src/'取样汇总.tsv').write_text('take\tartist\tbuttons\tmaxCharge\tcontact@frame/age\tperfect\n'+''.join('\t'.join(line)+'\n' for line in report),encoding='utf-8')

