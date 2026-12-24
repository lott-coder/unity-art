from PIL import Image,ImageDraw,ImageFont
import math as m
from pathlib import Path
font=lambda n:ImageFont.truetype("C:/Windows/Fonts/msyh.ttc",n)
I=Image.new("RGB",(1440,860),"#192637");d=ImageDraw.Draw(I)
ink="#e4dcca"; fire="#f6a158";steel="#809fb1";faint="#3b5162"
def title(x,y,t,n=21,c=ink):d.text((x,y),t,font=font(n),fill=c)
title(30,19,"炉前一剑    /    铸台    +Z 向北     ·     1 格 = 2 m",26)
P=lambda x,z:(368+x*15,425-z*15)
for x in range(-20,21,2):
 d.line((P(x,-20),P(x,20)),faint)
 d.line((P(-20,x),P(20,x)),faint)
for r,c in [(14,steel),(9,steel),(8,ink)]:
 d.ellipse([P(-r,r),P(r,-r)],fill=("#374657" if r==8 else None),outline=c,width=2)
for x,z,w,h,t,col in [(4,18,11,6,"锻炉",fire),(-13,15,8,4,"吊臂",steel),(17,3,4,8,"峰",steel),(-3,-17,12,4,"回山门",steel),(-18,-5,4,7,"松",steel)]:
 d.rectangle([P(x-w/2,z+h/2),P(x+w/2,z-h/2)],col);d.text(P(x,z),t,fill="#12202d",font=font(17),anchor="mm")
d.line([P(0,-14),P(0,20)],fire,2)
for x,z,t,c in [(0,-7.5,"相机",steel),(0,-3,"试剑客",ink),(0,3,"玄砧",fire)]:
 d.ellipse([P(x-.4,z+.4),P(x+.4,z-.4)],c); title(*P(x+1,z+1),t,17,c)
title(440,543,"8 m",16);title(406,635,"14 m 净空",17,steel);title(26,780,"环视方向    炉口 → 松崖 → 山门 → 吊架",20)
title(719,72,"南北剖面    /    起手与贴边",22)
def s(z,y):return (1065+16*z,326-16*y)
d.line([s(-21,0),s(21,0)],steel);d.line([s(-8,0),s(8,0)],ink,5)
for z,h,w,c in [(-17,5,3,steel),(17,7,2,fire),(-3,1.75,.32,ink),(3,2.15,.38,fire)]:
 d.rectangle([s(z-w,h),s(z+w,0)],c)
for z in (-7.5,-13):
 d.polygon([s(z,2.8),s(3,2.1),s(-3,0)],outline=fire);d.ellipse([s(z-.2,3),s(z+.2,2.6)],fire)
title(745,343,"周缘降台     /     走面 Y = 0     /     +Z 炉阶",17,steel)
title(719,410,"灰模镜头   ·   肩后起手 / 炉口位置",21)
for k in [0,1]:
 x=725+340*k;y=477; d.rectangle((x,y,x+315,y+177),"#7c8895")
 d.rectangle((x,y+83,x+315,y+177),"#48525c")
 def rect(cx,y0,w,h,c):d.rectangle([x+cx-w,y+y0-h,x+cx+w,y+y0],c)
 a=159+42*k
 for i in [-1,1]:rect(a+74*i,85,24,34,"#445060")
 rect(a,85,34,51,"#363f4c");rect(a,42,16,40,"#374453");rect(a,85,22,28,"#b67950")
 for px,b,ht,c in [(159,119,42,"#222831"),(91,168,81,"#202630")]:
  rect(px,b,ht*.19,ht*.78,c);rect(px,b-ht*.76,ht*.1,ht*.24,c)
 rect(157,15,57,3,ink);rect(65,153,45,4,ink)
 title(x,y+185,["A   中轴炉口与对手叠影","B   炉口右偏，留出刀侧"][k],17,[steel,fire][k])
title(722,743,"摄距按 4.5–5 m 估算，过肩视线优先。",17)
title(722,779,"高物退到 14 m 外，脚下用嵌铜分界。",17)
I.save("../预览/Plan.png")
