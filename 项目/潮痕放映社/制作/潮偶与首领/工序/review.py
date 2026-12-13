from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import cv2,numpy as np,sys,json,time
root=Path(__file__).resolve().parent.parent
folder=root/'预览'
p=Path(sys.argv[1])
rows=json.loads((p/'edit.json').read_text(encoding='utf-8'))
vid=cv2.VideoCapture(str(folder/'CurtainCall.mp4'))
fps=vid.get(cv2.CAP_PROP_FPS)
assert round(fps)==30
frames=[];sheets=[];count=0;sample=[];clock=time.monotonic();previous=None
for i,table in enumerate(rows):
 images=[]
 for j,(c,t,w,z) in enumerate(table):
  good,img=vid.read();assert good
  fg=img[5:805,439:1439]
  small=cv2.resize(fg,(256,205),interpolation=cv2.INTER_AREA)
  mask=cv2.absdiff(small,np.full_like(small,(218,220,193))).max(axis=2)>49
  gap=0.0 if previous is None else cv2.absdiff(small,previous).mean()
  frames.append((i,j,c,round(t,2),round(count/fps,4),round(float(gap),4),int(mask.sum()),int(mask[0].sum()+mask[-1].sum()+mask[:,0].sum()+mask[:,-1].sum())))
  previous=small
  if j%3==0:images.append(small.copy())
  if j==0 or c!=table[j-1][0]:sample.append((count/30,i,c))
  count+=1
  pause=clock+count/fps-time.monotonic()
  if len(sys.argv)<3 and pause>0:time.sleep(pause)
 out=np.full((205*((len(images)+9)//10),2560,3),255,np.uint8)
 for ix,im in enumerate(images):out[ix//10*205:(ix//10+1)*205,ix%10*256:(ix%10+1)*256]=im
 cv2.imencode('.jpg',out,[1,88])[1].tofile(root/'校验'/('Motion'+str(i)+'.jpg'))
bad=[v for v in frames if not v[2].startswith('Exit') and (v[6]<150 or v[7]>1)]
print(fps,count,vid.read()[0],len(bad));print(bad[:10]);print('steep',sorted(frames,key=lambda k:-k[5])[:8])
(root/'校验/Screen.csv').write_text('id,frame,clip,local_frame,second,change,pixels,border\n'+'\n'.join(','.join(map(str,v)) for v in frames))
(root/'校验/Timeline.csv').write_text('second,index,clip\n'+'\n'.join('%.3f,%d,%s'%v for v in sample))


