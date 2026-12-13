import sys,json,subprocess,math,os
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import cv2, numpy as np, imageio_ffmpeg as imff
from functools import lru_cache
p=Path(sys.argv[1])
root=Path(__file__).resolve().parent.parent
frames=json.loads((p/'edit.json').read_text(encoding='utf-8'))
save=root/'预览'
@lru_cache(None)
def font(name,n):
 return ImageFont.truetype('C:/Windows/Fonts/'+dict(black='msyhbd.ttc',cn='msyh.ttc',latin='bahnschrift.ttf',number='georgiab.ttf',serif='simsun.ttc')[name],n)
titles=['票鸥','卷壳蟹','灯水母','检票长','白幕鲸']
ids=['TicketGull','ReelCrab','LampJelly','TicketMaster','ScreenWhale']
aqua='#70ddcf';ivory='#fff0ce';dark='#10253f';mid='#40617b';red='#fa6944';gold='#ffc26b';text='#a9cada'
def label(d,x,y,w,f='cn',sz=22,col=ivory,anc='lm'):
 d.text((x,y),w,font=font(f,sz),fill=col,anchor=anc)
def reel():
 video=imff.write_frames(str(save/'CurtainCall.mp4'),(1440,810),fps=30,codec='libx264',quality=6,macro_block_size=2,output_params=['-preset','veryfast','-movflags','+faststart','-threads','5'])
 video.send(None)
 for i,shots in enumerate(frames):
  group=Image.new('RGB',(438,810),dark);d=ImageDraw.Draw(group)
  d.rectangle((0,0,9,810),fill=red);d.line((53,111,381,111),fill=mid,width=1)
  for x in range(5):d.rectangle((51+x*20,62,63+x*20,80),fill=(gold if x==i else mid))
  label(d,382,72,'潮痕放映社','black',25,ivory,'rm')
  label(d,48,206,'0'+str(i+1),'number',91,gold)
  label(d,380,240,'首领' if i>2 else '潮偶','black',23,text,'rm')
  label(d,48,334,' '.join(titles[i]),'black',65,ivory)
  label(d,52,412,ids[i],'latin',25,text)
  d.line((52,465,382,465),fill=mid,width=1)
  label(d,52,713,'UNITY     /     30 FPS','latin',19,text);label(d,379,713,'动作校样','cn',18,text,'rm')
  for j,(c,time,w,zh) in enumerate(shots):
   raw=np.fromfile(p/'Dailies'/('%d_%04d.jpg'%(i,j)),dtype=np.uint8)
   pic=cv2.imdecode(raw,cv2.IMREAD_COLOR)
   img=group.copy();d=ImageDraw.Draw(img)
   label(d,52,532,zh,'black',35,aqua if c.startswith('M') else gold)
   label(d,53,587,c,'latin',23,text)
   label(d,381,587,f'{round(time*1000/30):04} ms','latin',23,text,'rm')
   d.line((52,646,381,646),fill=mid,width=3)
   if c.startswith('M'):
    for v,title in [(.4,'定势'),(.5,'出手'),(.8,'接触')]:
     x=52+329*v;d.line((x,638,x,653),fill=ivory,width=2)
     if v!=.4:label(d,x,621,title if not c.startswith(('M21','M32')) else ('聚拢' if v==.5 else '生效'),'cn',15,ivory,'mm')
    t=time/30
   else:t=time/dict(Idle=96,Hit=12,ParryEnd=21,ParryMid=5,Down=60,Break=18,Rise=15,Exit=29,OpenScreen=29)[c.removesuffix('P2')]
   x=52+329*t;d.line((52,646,x,646),fill=red,width=4);d.ellipse((x-6,640,x+6,652),fill=red)
   d.line((50,772,382,772),fill=mid,width=2);d.line((50,772,50+332*(j+1)/len(shots),772),fill=gold,width=3)
   canvas=np.empty((810,1440,3),np.uint8);canvas[:,:438]=np.asarray(img);canvas[:,438:]=pic[0,0,::-1]
   canvas[5:805,439:1439]=pic[:,:,::-1]
   video.send(canvas.tobytes())
   if j==7:Image.fromarray(canvas).save(p/('cut%d.jpg'%i),quality=96)
 video.close()
if __name__=='__main__':reel()


