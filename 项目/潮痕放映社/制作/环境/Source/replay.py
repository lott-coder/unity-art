from pathlib import Path
import cv2,numpy as np,time,sys,shutil
src=Path(sys.argv[1])
shutil.copy('Review/FourReels.mp4',src/'proof.mp4')
cap=cv2.VideoCapture(str(src/'proof.mp4'))
assert cap.isOpened()
fps=cap.get(5);assert fps==24 and cap.get(7)==288
t=time.perf_counter()
samples=[];deltas=[]
for i in range(310):
 if i==288:cap.set(1,0)
 ok,fr=cap.read();assert ok
 if i in (0,24,49,75,124,221,287,289):
  samples.append(np.vstack([fr[0:205,278:466],fr[362:462,854:1042],fr[358:467,149:337]]))
 if i>0:deltas.append(cv2.absdiff(prev,fr).mean())
 prev=fr
 time.sleep(max(0,t+(i+1)/fps-time.perf_counter()))
cap.release()
print('MP4',fps,len(deltas),np.median(deltas),deltas[287])
Path('Review/Crossing.jpg').write_bytes(cv2.imencode('.jpg',np.hstack(samples),[cv2.IMWRITE_JPEG_QUALITY,94])[1].tobytes())

