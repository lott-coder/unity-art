"""Reconcile the combat capture with authored poses, including frozen ticks."""
from heavy import *
import csv
def trace():
 sheets={};poses={}
 for row in csv.reader(open(HERE/'timings.tsv',encoding='utf-8'),delimiter='\t'):
  name,duration,loop,*data=row
  for v,(n,p) in zip(data,book[name][2]):
   t,label=v.split('=');assert n==int(t)
   poses[label]=p
  sheets[name]=[(int(q.split('=')[0]),q.split('=')[1]) for q in data]
 def take(n):
  return list(csv.DictReader(open(REV/'预览'/n,encoding='utf-8-sig'),delimiter='\t'))
 a,b,c=map(take,['过渡调整前.tsv','过渡调整后.tsv','Take.tsv'])
 assert len(a)==len(b) and all({k:v for k,v in x.items() if k!='sprite'}=={k:v for k,v in y.items() if k!='sprite'} for x,y in zip(a,b))
 def span(data,i,t1,t2):
  result=[poses[r['sprite']]['body'][2] for r in data if int(r['take'])==i and t1<=int(r['frame'])<=t2]
  return result,max(abs(v-u) for u,v in zip(result,result[1:]))
 for i,t1,t2 in [(1,52,56),(0,35,36),(0,82,83)]:print(i,t1,t2,span(a,i,t1,t2),span(b,i,t1,t2))
 samples=0
 for j,r in enumerate(c):
  if r['move']!='None':
   assert r['sprite']==[name for t,name in sheets[r['move']] if t<=int(r['age'])][-1],r
   samples+=1
  if int(r['freeze'])>0:
   assert c[j+1]['sprite']==r['sprite'] and c[j+1]['logic']==r['logic'],r
 assert not any(r['move']!='None' for r in c if r['take']=='4')
 assert not any(r['sprite'].startswith('Apai_Idle') for r in c if r['take']=='9' and 28<=int(r['frame'])<=42)
 assert not any(r['cues'].startswith('Hit.') for r in c if r['take']=='2')
 for i in range(10):
  hits=[r['move'] for r in c if int(r['take'])==i and 'Hit.' in r['cues']]
  print(i,len(hits),hits)
 print('frames',len(c),'attacking',samples,'freeze',sum(int(r['freeze'])>0 for r in c))
if __name__=='__main__':trace()
