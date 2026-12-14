from pathlib import Path
import numpy as np,sys
from PIL import Image
P=Path(sys.argv[1])/'frames'
def read(n):return np.int16(Image.open(P/(n+'.png')).convert('RGB'))
def diff(a,b='Blank'):return np.max(abs(read(a)-read(b)),2)>6
y,x=np.mgrid[:512,:1024];z=(255.5-y);x=x-511.5
def check(n,m,sd,p):
 off=int((m&(sd>p)).sum());missing=int((~m&(sd<-p)).sum())
 print(f'{n} | pixels {m.sum()} | outside {off} | lost interior {missing} | tolerance +/- {p:.4f}m')
 assert off==0 and missing==0
for name,l,r in [('Radius',3.13,.85),('Zero',0,.85)]:
 m=diff(name);dist=np.hypot(np.maximum(abs(x*.02)-l,0),z*.02)
 print(name,'width at midpoint',m[:,512].sum()*.02,'length',m[256].sum()*.02)
 check(name,m,dist-r,.021)
m=diff('Wall')
check('Wall',m,np.maximum.reduce([x*.02-2.44,np.hypot(x*.02,z*.02)-4.7,np.hypot(np.maximum.reduce([x*.02-5.6,-4-x*.02,np.zeros_like(x)]),z*.02-1.77)-.92]),.021)
m=diff('Band','Plain')
check('Stag offset',m,np.maximum(5.04-np.hypot(x*.05-8.36,z*.05),np.hypot(x*.05,z*.05)-10.5),.051)
m=diff('Warm0')
print('Warm border at central scan',m[256].sum()*.02,'span',np.ptp(x[m])*.02+.02)
assert np.ptp(x[m])<=301 and np.ptp(x[m])>=298
print('Warm 0s / 4s',diff('Warm0','Warm4').sum())
for k in ['Live','Gone','GoneIce','GoneShock','GoneFreeze']:
 v=int(diff(k).sum());print(k,v);assert (k=='Live' and v>0) or (k!='Live' and v==0)
for k in ['Solo','Less','Quiet']:print('vs. InBattle',k,diff(k,'InBattle').sum())

for file in sorted(P.glob('End-*.png')):
 k=file.stem[4:]; c='Begin-'+k if (P/('Begin-'+k+'.png')).exists() else 'BG'
 t=diff('End-'+k,c).sum();v=diff('Middle-'+k,'Replay-'+k).sum()
 print(k,'loop' if c!='BG' else 'stop',t,'repeat at 31%',v,'middle',diff('Middle-'+k,'BG').sum())

