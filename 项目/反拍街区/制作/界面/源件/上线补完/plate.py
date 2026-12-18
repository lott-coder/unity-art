from PIL import Image,ImageDraw
from pathlib import Path
import math,sys
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
cols=['#dcff14','#ffbe64','#ff99de','#ffbe64','#ff6b35','#94ebff','#ff6b35','#94ebff','#ff6b35','#94ebff']
ink='#11182b';white='#fff6df'
def line(d,p,c,w=8):d.line(p,fill=c,width=w,joint='curve')
for k,c in enumerate(cols):
 im=Image.new('RGBA',(336,336));d=ImageDraw.Draw(im);d.ellipse((6,6,330,330),fill=ink,outline=c,width=6)
 for r in (145,138,132,124,115,105,94,87):d.ellipse((168-r,168-r,168+r,168+r),outline='#39475f',width=2)
 for a in range(36):d.arc((13,13,323,323),a*10+k*3,a*10+k*3+5,fill=c,width=4)
 pts=[(168+80*math.cos(math.pi/6+j*math.pi/3),168+80*math.sin(math.pi/6+j*math.pi/3)) for j in range(6)];d.polygon(pts,fill='#1d263d',outline=c,width=5)
 if k==0:line(d,[(105,147),(135,147),(135,128),(165,160),(135,190),(135,171),(105,171)],c,9);line(d,[(231,189),(202,189),(202,208),(174,176),(202,146),(202,165),(231,165)],white,9)
 elif k==1:line(d,[(120,120),(160,175),(136,213),(196,213),(215,186)],c,12);line(d,[(100,227),(230,227)],white,7)
 elif k==2:line(d,[(112,124),(143,156),(166,139),(198,170),(225,143)],c,10);line(d,[(111,188),(144,218),(170,201),(199,226),(225,198)],white,8)
 elif k==3:d.arc((111,112,223,224),20,315,fill=c,width=10);line(d,[(206,105),(225,105),(225,223),(206,223)],white,8)
 elif k==4:d.arc((106,105,229,231),15,330,fill=c,width=11);line(d,[(105,215),(213,116),(215,159)],white,10)
 elif k==5:
  for y in (135,165,195):line(d,[(112,y),(220,y-28)],c,8)
 elif k==6:line(d,[(113,205),(216,122)],c,13);line(d,[(121,225),(218,151)],white,4)
 elif k==7:
  for y in (130,164,198):line(d,[(109,y),(218,y-20)],c,8)
  d.polygon([(215,115),(235,130),(214,144)],fill=white)
 elif k==8:d.rectangle((117,125,219,209),outline=c,width=8);line(d,[(130,146),(204,146),(130,177),(204,177)],white,7)
 else:line(d,[(112,214),(215,111)],c,14);d.rectangle((179,176,225,212),outline=white,width=7);line(d,[(130,226),(201,226)],c,6)
 d.ellipse((164,164,172,172),fill=white);im.save(out/('Disc%02d.png'%(22+k)))
