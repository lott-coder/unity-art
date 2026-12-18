from pathlib import Path
import sys,os
here=Path(__file__).resolve().parent.parent
sister=here.parent/'悬钟教区'
sys.path.insert(0,str(sister/'Source'))
from capital import *
os.chdir(here)
zones=[[-3.5,3.5,62,76,8,0,0],[-17,17,76,84,8,0,0],[-4,4,84,94,8,-2.75,0],[-4,4,94,106,5.25,0,0],[4,12,96,104,5.25,0,2.75],[17,28,76,84,8,0,0],[22,28,84,96,8,0,0],[12,28,96,110,8,0,0],[-16,-10,84,100,8,-4,0],[-16,-10,100,111,4,0,0],[-4,4,106,111,5.25,-1.25,0],[-16,4,111,117,4,0,0],[-4,4,117,126,4,3,0],[-12,12,126,150,7,0,0]]
if __name__=='__main__':
 from PIL import Image,ImageDraw,ImageFont
 im=Image.new('RGB',(1560,1080),'#101c26');d=ImageDraw.Draw(im)
 def L(x,y,t,n=18,ink='#efd598'):d.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n),fill=ink)
 L(40,20,'墓河与日棺    /    陵门后的两条路',34)
 L(40,80,'A    平面  ·  10 px/m     ↑ +Z     浅色为高台，暗青为水下回路')
 d.rectangle((55,140,565,1038),'#203c45','#456570')
 for i,(l,r,n,f,y,dz,dx) in enumerate(zones):
  x=248+l*10;z=1650-f*10
  d.rectangle((x,z,248+r*10,1650-n*10),['#7b858b' if i in [0,1,5,6,7,13] else '#8b684e' if i<5 else '#226973'][0],'#c7c9c2')
 for x,z in [(22,102),(-8,138),(8,138)]:
  a,b=248+10*x,1650-10*z;d.rectangle((a-25,b-30,a+25,b+30),'#85bfbd')
 for x,z in [(0,154),(19,108.5)]:
  a,b=248+10*x,1650-10*z;d.ellipse((a-11,b-11,a+11,b+11),'#ffaa42')
 def trace(ps,c):d.line([(248+10*x,1650-10*z) for x,z in ps],c,4)
 trace([(0,62),(0,100),(19,100),(19,108.5)],'#ffc474');trace([(0,80),(25,80),(25,99),(19,99)],'#ffecbe');trace([(-13,80),(-13,114),(0,114),(0,148)],'#7aefe5');trace([(0,100),(0,114)],'#7aefe5')
 for a,b,t in [(289,106,'日棺'),(88,199,'祭场  +7'),(84,399,'露天中轴'),(290,509,'退水合流  +4'),(358,606,'闸室  +8'),(310,730,'浅滩  +5.25'),(45,665,'西坡'),(460,778,'东廊'),(296,896,'门内高台  +8'),(301,1002,'陵门  +8')]:L(a,b,t)
 L(660,118,'B    中轴纵剖  ·  近岸高台至棺船      +Z →',22)
 for i in [0,1,2,3,10,11,12,13]:
  l,r,n,f,y,dz,dx=zones[i]
  x=652+9*(n-62);p=652+9*(f-62)
  d.polygon([(x,534-20*y),(p,534-20*(y+dz)),(p,544-20*(y+dz)),(x,544-20*y)],'#d9b779')
 for y,c in [(5.61,'#9ef3f6'),(5.11,'#68a7b7'),(3.24,'#418192')]:d.line((822,534-20*y,1228,534-20*y),c,2)
 d.rectangle((1490,303,1550,384),'#975933')
 for x,h in [(677,8),(947,5.25),(1320,7)]:d.rectangle((x,498-h*20,x+9,534-h*20),'#b9cbdb')
 for x in range(796,1260,90):
  d.line((x,216,x,353),'#667079',3);d.arc((x,188,x+90,261),180,360,'#667079',3)
 L(693,317,'+8');L(886,342,'浪顶 +5.61');L(1006,495,'退水 +3.24');L(1244,312,'+7   决战')
 L(644,589,'C    稳固石面与潮线',23)
 for i,(a,c) in enumerate([('高地  +8　→　东廊绕行　→　守闸石台','#dac293'),('浅滩  +5.25　→　涨至脚下 36 cm　→　落潮复位','#fbb975'),('西坡  +8 至 +4　→　退水合流　→　前厅登高','#8fcdd0')]):
  y=665+i*57;d.line((665,y+11,742,y+11),c,4);L(775,y,a,20,c)
 L(651,894,'D    王陵横向    ·    祭场 24 × 24 m    ·    石台 5 × 6 m × 2',20)
 L(651,937,'主棺居中，两侧空出侧移与回扫范围，终局沿中轴看远海。')
 im.save('Review/Plan.png')
 src=(sister/'Source/study.py').read_text()
 exec(src[src.index('import moderngl'):src.index('im=Image.new')])
 im=Image.new('RGB',(1280,1080))
 for tide in [True,False]:
  mats.clear()
  for l,r,n,f,y,dz,dx in zones:block('m',((l+r)/2,y+(dz+dx)/2-.33,(n+f)/2),(r-l,.66,f-n),(dx,dz))
  for z in range(76,121,10):
   for side in [-1,1]:
    x=side*18+(12 if side==1 else 0);block('m',(x,11,z),(1.2,22,1.2));beam('m',(x,18,z),(0,28,z),1.2)
  for j in range(7):
   for a in [-7,7]:block('m',(a,4.7,86+j*3),(1,1,2.55))
  for x in [-8,8]:block('m',(x,7,138),(5,.07,6))
  block('m',(0,9.5,154),(19,4.8,6));hoop('m',(0,18,158),8,.46)
  block('m',(19,11,111),(9,6,.8))
  block('m',(0,4.96 if tide else 3.11,100),(62,.26,51))
  buf=context.buffer(np.vstack([np.c_[p,n][f.ravel()] for p,n,u,f in mats['']['m']]).astype('f4'));vao=context.simple_vertex_array(prog,buf,'p','n')
  shots=[((0,10.41,72),(0,8.1,93)),((0,7.77,96),(19,8.7,103)),((25,10.4,82),(22,9,103))] if tide else [((-13,7,91),(-9,4,114)),((0,6.4,114),(0,9,132)),((0,9.4,130),(0,10.3,151))]
  for j,params in enumerate(shots):
   k=3*int(not tide)+j;im.paste(shot(*params),((k%2)*640,k//2*360))
 im.save('Review/Volume.jpg',quality=93)
