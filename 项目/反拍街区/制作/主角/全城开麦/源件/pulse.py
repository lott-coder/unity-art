from listen import *
import imageio_ffmpeg
from PIL import ImageDraw, ImageFont
def test():
 raw=json.loads((here/'Spine.json').read_text())
 data=[(t,d) for k,t,d in raw if k=='Select']
 cels=samplebase()['Select']
 def at(keys,t):return next(p for n,p in reversed(keys) if n<=t)
 rows=[];frames={}
 for t in range(96):
  poses=[layers(at(cels,t)),exposure('Select',t,at(data,t))]
  for j,art in enumerate(poses):
   xy={name:transform for name,_,transform in art}
   tip=xy['Slugger'];rows.append([j,t,*atpt(tip),*xy['HighPony'][:2],*xy['NearSneaker'][:2]])
   if t in (27,30,33,36,39,42):
    frames[j,t]=raster(svg(art))
 def maxjump(part,i):return round(max(length(a[i:i+2],b[i:i+2]) for a,b in zip(part,part[1:]+part[:1]))*.6,2)
 for i in (0,1):
  section=[v for v in rows if v[0]==i]
  print('key holds' if i==0 else 'spine bake','bat tip peak',maxjump(section,2),'pony root',maxjump(section,4),'heel',maxjump(section,6))
 out=Image.new('RGB',(1320,488),'#28213B');d=ImageDraw.Draw(out);f=ImageFont.truetype('msyhbd.ttc',17)
 for j in [0,1]:
  d.text((15,j*244+7),['手摆原格   /   关键姿势停留','Spine 分件曲线   /   正式曝光'][j],font=f,fill='#FFB629')
  for i,t in enumerate((27,30,33,36,39,42)):
   im=frames[j,t];im=im.resize((461,422),Image.Resampling.LANCZOS)
   out.paste(im,(i*220+119-230,j*244+216-288),im);d.text((i*220+90,j*244+217),str(t)+' F',font=f,fill='#E6DDEC')
 out.save(rev/'预览'/'听拍对照.png')
def atpt(v):return at(v[:2],(141*v[3],0),v[2])
def decode():
 data=imageio_ffmpeg.read_frames(str(rev/'预览'/'全城开麦.mp4'),pix_fmt='rgb24');metadata=next(data)
 print(metadata['size'],metadata['fps'])
 out=Image.new('RGB',(1280,8*126))
 for i,buf in enumerate(data):
  if i%23==0 and i<736:
   pic=Image.frombytes('RGB',(1280,720),buf).crop((0,120,1280,624)).resize((320,126),Image.Resampling.LANCZOS)
   out.paste(pic,(i//23%4*320,i//92*126))
 out.save(rev/'预览'/'排演抽查.jpg',quality=93)
 print(i+1,'decoded')
if __name__=='__main__':test();decode()

