from layout import *
import cv2,sys,subprocess
src=Path(sys.argv[1])/'movie'
out=R/'Review'
def frame(name,i):
 p=src/f'{name}_{i:03}.png';return cv2.imdecode(np.frombuffer(p.read_bytes(),np.uint8),1)
check={}
for n in names:
 start=frame(n,0);prev=start;ds=[];ls=[];ranges=[]
 for i in range(1,289):
  c=frame(n,i)
  ds.append(float(cv2.absdiff(c,prev).mean()))
  ls.append(float(cv2.mean(cv2.cvtColor(c,cv2.COLOR_BGR2GRAY))[0]))
  ranges.append(float((cv2.absdiff(c,start).max(axis=-1)>14).mean()*100));prev=c
 check[n]=dict(deltaMedian=float(np.median(ds)),deltaMax=max(ds),deltaWrap=ds[-1],endPointMAD=float(cv2.absdiff(start,prev).mean()),changedPercentMax=max(ranges),maxFrameLumaShift=float(np.max(np.abs(np.diff(ls)))))
 print(n,check[n],flush=True)
(out/'Loop.json').write_text(json.dumps(check,indent=2))
args=[sys.argv[2],'-loglevel','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1280x720','-r','24','-i','pipe:0','-pix_fmt','yuv420p','-c:v','libx264','-crf','15','-movflags','+faststart',str(out/'FourReels.mp4')]
with subprocess.Popen(args,stdin=subprocess.PIPE) as proc:
 for i in range(288):
  a,b,c,d=[frame(n,i) for n in names]
  proc.stdin.write(cv2.cvtColor(np.vstack([np.hstack([a,b]),np.hstack([c,d])]),cv2.COLOR_BGR2YUV_I420).tobytes())
 proc.stdin.close()
 assert proc.wait()==0
