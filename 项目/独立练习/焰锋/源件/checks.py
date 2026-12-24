from PIL import Image
import numpy as np,sys,hashlib,shutil
from pathlib import Path
from csv import writer
raw=Path(sys.argv[1])/'Frames'
e=Path(__file__).resolve().parents[1]/'验证'
def image(p):return np.asarray(Image.open(p)).astype(np.int16)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(a,b):
    d=np.abs(image(a)-image(b)).max(axis=2)
    return (int((d>12).sum()),d.max())
markers=np.loadtxt(raw/'Projection.csv',delimiter=',',skiprows=1)
with (e/'Pixels.csv').open('w',newline='') as f:
    w=writer(f)
    w.writerow(['pose','changed_gt12','maxDelta','nearestStrongPxToTip','strongWithin15px','onSHA256','offSHA256'])
    for i,x,y,tx,ty in markers:
        i=int(i);a=raw/f'P{i:02}.jpg';b=raw/f'F{i:02}.jpg'
        d=np.abs(image(a)-image(b)).max(axis=2)
        yy,xx=np.where(d>45)
        dist=np.hypot(xx+.5-tx,yy+.5-ty)
        item=[i,(d>12).sum(),d.max(),round(dist.min(),2) if len(xx) else '',(dist<15).sum()]
        if item[1]:print(item[0],int(item[1]),int(item[2]),item[3],int(item[4]))
        w.writerow([*item,sha(a),sha(b)])
with (e/'Compare.csv').open('w',newline='') as f:
    w=writer(f)
    w.writerow(['A','B','changed_gt12','maxDelta','SHA256_A','SHA256_B'])
    for a,b in [('Key45','Restored'),('Key45','Clean'),('Cancel','CancelOff'),('On45','Resume'),('On45','Hold')]:
        x=raw/(a+'.png');y=raw/(b+'.png')
        if not y.is_file():continue
        w.writerow([a,b,*check(x,y),sha(x),sha(y)]);print(a,b,check(x,y))
for s,j in [('Speed',1),('Rig',0),('Live',2)]:
    m=np.loadtxt(raw/(s+'.csv'),delimiter=',',skiprows=1,usecols=range(j,j+6))
    print(s,m.shape[0],np.max(np.abs(m[:,1]-m[:,0])),m.max(axis=0))

