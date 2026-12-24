from motion import *
def qa():
 poses()
 table={r['id'][4:]:r for r in json.loads(Path('strikes.json').read_text('utf-8-sig')) if r['id'].startswith('Ran_')}
 def tip(frame,kind):
  if kind in ('edge','full','pommel'):
   g,r=frame['Grip'];return g+r@(v(-152,0,0) if kind=='pommel' else v(1075,18,0))
  if kind=='foot':
   g,r=frame['BootL'];return g+r@v(0,-26,96)
  return frame['Saya'][0]
 result=[]
 for name,(a,b,k) in hits.items():
  r=table[name.replace('Tap','')];goal=r['reach']-150
  F=clips[name][a];P=tip(F,k);pos=[tip(ff,k)[0] for ff in clips[name][a:b+1]]
  result.append([name,r['title'],a,b,len(clips[name])-1,k,*np.rint(P).astype(int),r['reach'],round(max(pos)),round(max(pos)-goal)])
  print(name,a,b,k,*np.rint(P).astype(int),r['reach'],round(max(pos)),round(max(pos)-goal))
 import csv
 with (root/'预览'/'contacts.csv').open('w',encoding='utf-8-sig',newline='') as f:
  writer=csv.writer(f);writer.writerow(['动作','名称','开始','末帧','总长','取样点','前缘X','Y','Z向镜头','判定极限','期间最远X','最远与极限接点差']);writer.writerows(result)
 for k in ('ArmL','ArmR','LegL','LegR'):
  print(k,sorted([(round(float(P[k][2][1]),2),name,i) for name,f in clips.items() for i,P in enumerate(f)],reverse=True)[:6])
 for i,F in enumerate(clips['Charge'][8:14]):
  G,r=F['Grip'];S,u=F['Saya'];print(i+8,'seat',np.round(u.T@(G+r@v(55,0,0)-S),2),np.round(u.T@(G+r@v(1075,18,0)-S),2))
 for t in ('Idle','Charge','FH','Fallen','Rise','Lose','DashB','JumpStart','Win'):
  print(t,min(round(tip(x,'edge')[1]) for x in clips[t]),min(round((x['Saya'][0]-x['Saya'][1]@v(1038,0,0))[1]) for x in clips[t]))
if __name__=='__main__':qa()
