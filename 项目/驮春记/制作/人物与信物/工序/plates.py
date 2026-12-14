from design import *
from PIL import ImageEnhance,ImageFilter, ImageChops
import os,sys
from pathlib import Path
ex=Path(r'C:\Users\Administrator\AppData\Local\CodexBlenderMCP\sessions\01a272f5-b263-77b3-88e6-301f7b0269c2')/'exports'
out=Path('定稿');out.mkdir(exist_ok=True)
def page(x,y,title,small):
 global im,d
 im=Image.new('RGB',(x,y),'#f3ead8');d=ImageDraw.Draw(im)
 d.rectangle((22,22,x-22,y-22),outline='#ad8c6c',width=2)
 d.rectangle((38,44,48,135),fill='#bd483a')
 tx(69,40,title,58);tx(72,116,small,26,'#845844')
def tx(x,y,m,n=30,c='#3b3131'):
 d.text((x,y),m,fill=c,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n))
def ink(fn,x,y,sz=None,crop=None,art=True):
 a=Image.open(ex/(fn+'.png')).convert('RGBA')
 if crop:a=a.crop(crop)
 if sz:a=a.resize(sz,Image.Resampling.LANCZOS)
 rgb=a.convert('RGB');k=rgb.convert('L').filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(.71))
 if art:
  rgb=ImageEnhance.Color(rgb).enhance(1.16)
  rgb=Image.blend(rgb,ImageChops.multiply(rgb,k.point(lambda v: max(45,255-v*1.58)).convert('RGB')),.66)
 im.paste(rgb,(x,y),a)
def brush(ps,c,w):d.line(ps,c,w,joint='curve')
def det(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def hand(x,y):
 # heel of palm through thenar and individually flexed digits
 def poly(ps,c):
  p=[(x+a,y+b) for a,b in ps];d.polygon(p,c);brush(p+[p[0]],'#693537',4)
 def stroke(ps,c,w):brush([(x+a,y+b)for a,b in ps],c,w)
 for j,col in enumerate(['#d38766','#e69e73','#f0b185','#f6c092']):
  u=j*29
  poly([(374,263+j*11),(463+u,236),(527+u,209-j*6),(580+u,156-j*4),(599+u,155-j*4),(608+u,173-j*4),(575+u,231-j*3),(507+u,286),(438,329),(337,377)],col)
  stroke([(535+u,214-j*6),(555+u,225-j*6)],'#ae5a4d',4)
 poly([(117,271),(225,263),(290,228),(343,184),(398,180),(430,201),(425,220),(389,232),(344,277),(446,268),(522,288),(555,332),(412,388),(317,395),(231,371),(149,396)],'#f4b485')
 poly([(374,89),(400,38),(419,25),(432,63),(479,100),(508,150),(510,208),(487,252),(441,271),(403,263),(365,238),(341,195),(344,143)],'#a94b2d')
 poly([(400,70),(418,39),(427,91),(473,153),(485,206),(465,243),(420,256),(376,227),(350,174),(371,118)],'#efaa45')
 for q in range(4):
  stroke([(408+q*4,70),(392+q*14,133),(382+q*24,191),(408+q*12,239)],['#803921','#fff087'][q%2],6)
 poly([(247,283),(290,239),(333,220),(369,187),(401,186),(415,207),(399,232),(340,286),(302,324)],'#fac595')
 stroke([(367,202),(398,193),(404,207),(387,222),(373,220),(367,202)],'#fff2d9',6)
 stroke([(324,245),(337,254),(341,267)],'#bc7250',4)
 stroke([(397,315),(451,300),(523,310)],'#c56e4b',5)
 poly([(61,196),(173,219),(202,320),(176,440),(50,495)],'#145562')
 for z,col,w in [(74,'#1e8580',54),(118,'#efc061',23),(151,'#8e2934',54),(188,'#fff0cf',48)]:
  stroke([(z-26,211),(z+7,267),(z+20,335),(z+10,385),(z-14,437)],col,w)
 for j in range(11):det(x+146+int(24*sin(j*.302)),y+230+j*19,5,'#ffc861')
def edit(i,a,base):
 # orthographic paint-over, overlapping braid, cuff seams, shaped hem and cinched scarf
 s=5.4154*S[i];w=width[i]
 def p(x,z):return (int(base+352+s*x),int(170+572+5.4154*94-s*z))
 def l(ps,c,t):brush([p(x,z)for x,z in ps],c,int(s*t)+1)
 if a in [0,180]:
  for k in [-1,1]:
   x=k*19*w
   for j in range(3):
    l([(x+k*(5+j*2),111-j*3),(x+k*(9+j*2),106-j*3),(x+k*(14+j),105-j*3)],'#764838' if i==2 else C[pal[i][1]],.45)
   for z in [35,38,49,55]:l([(k*11*w-5,z+2),(k*11*w,z),(k*11*w+5,z+1)],'#39333d',.39)
  if a==0:
   l([(-16,128),(-7,125),(3,124),(13,125),(18,128)],'#793135' if i==0 else '#765547',.76)
   l([(-15,128),(-6,125),(5,125),(16,127)],'#efb584',.37)
   if i==0:
    for k in [-1,1]:
     l([(k*15.2,118),(k*13.5,109),(k*10,94)],'#57292b',4.5)
     for n in (-1,1):l([(k*15.2+n*1.68,118),(k*13.5+n*1.68,109),(k*10+n*1.68,94)],'#ce8947',.43)
     for z in range(96,118,3):det(*p(k*(10+(z-94)*.223),z),3,'#ffde9b')
     l([(k*15.8,114),(k*11,113),(k*10.8,109),(k*15.4,110),(k*15.8,114)],'#ffc662',.97)
  if a==180 and i==0:
   for k in [-1,1]:
    l([(k*10,119),(k*12,112),(k*14,102),(k*12,93)],'#c48a51',.55)
    l([(k*15,121),(k*18,115),(k*19,110)],'#593026',3)
   l([(-4,85),(-4,80),(4,80),(4,85),(-4,85)],'#e4af5a',1.36)
 if a==90:
  for j in range(3):l([(-17+j*3,123+j*3),(-8,121+j*3),(6,123+j*3),(15,128)],'#af6555',.42)
  if i==0:l([(9,125),(15,122),(20,115),(21,109)],'#744435',3.9)
def sheets():
 for j,n in enumerate(['青禾  /  守种人','梨婆  /  云脚茶','阿绫  /  补风筝','朔  /  观星客']):
  page(2920,1728,'驮春记    /    '+n,'造型定稿     '+['杏花簪压碎发，朱砂围巾向左肩受力，皮背带压衣襟，木匣底扣接双穗。','茶色绒领，银灰发髻。洗旧的棉麻围腰，两侧各压一条绑带，腰边收小盏。','朱红束发、交叉弯竹。线轴沿背脊竖置，线头与燕尾同色。','蓝紫叠袍，帽檐嵌铜。两卷纸图护住星盘袋，铜件与镜架同色。'][j])
  for z in (0,43,77,95,121,145,166):
   y=170+572+5.4154*(94-z*S[j]);d.line((45,y,2875,y),'#d6c7af',2);tx(2820,y-28,str(round(z*S[j])),20)
  for k,a in enumerate([38,0,90,180]):
   x=52+k*704;ink('draft'+str(a),x,170,crop=(j*704,0,(j+1)*704,1144));edit(j,a,x)
   tx(x+255,1310,['概念  38°','正面','侧面','背面'][k],33)
  if j==0:
   for k,txt in enumerate(['杏核种匣   /   桦木、嵌布与旧铜','春种   /   外壳半透，凹槽留暗','束带   /   穿双孔，压住衣襟','衣身   /   肩厚腰收，膝外留褶']):
    x=80+k*704;tx(x,1420,txt,30)
    for q,c in enumerate([[46,53,51,20],[30,31,29,28],[4,3,45,25],[17,19,20,15]][k]):d.rectangle((x+q*131,1510,x+117+q*131,1620),fill=C[c])
  else:
   for k,a in enumerate([38,0,90,180]):ink('draft'+str(j-1)+'_'+str(a),256+704*k,1367,(319,319))
  im.save(out/('0'+str(j+1)+'_'+cast[j]+'.png'))
 page(3176,1960,'青禾    /    归还最后一颗春种','细部设定     发束顺耳后收拢，眼尾稍抬，鼻梁连向眉心。拇指贴壳，掌根向上，指腹托下缘。')
 for j,a in enumerate([18,90,155]):ink('draftp'+str(a),56+1030*j,201)
 hand(75,1300);tx(94,1825,'托种侧剖    食指至小指依次弯曲，腕线从袖口露出。',25)
 for k,(name,note) in enumerate([('肩部搭接','背带从围巾下缘穿出，压到外襟。'),('双层包边','皮沿包桦木，铜钉压紧，内侧嵌深青布。'),('弹片扣合','铜舌插入方扣，双穗挂在下环。')]):
  x=1000+k*694;tx(x,1290,name,37);tx(x,1350,note,25)
  if k==0:
   for q,c,r in [(0,17,283),(0,4,131),(-52,45,7),(52,45,7)]:
    brush([(x+280+q,1460),(x+216+q,1610),(x+198+q,1841)],C[c],r)
   for z in range(3):
    for a in [-1,1]:det(x+228+45*a-z*4,1589+44*z,8,C[51])
   brush([(x+162,1629),(x+288,1649),(x+282,1695),(x+155,1677),(x+162,1629)],C[51],14)
   brush([(x+216,1638),(x+204,1692)],C[51],9)
  if k==1:
   for q,c,r in [(0,53,166),(38,46,135),(81,49,88),(119,51,26),(166,20,55)]:
    brush([(x+158+q,1471),(x+119+q,1564),(x+109+q,1669),(x+161+q,1834)],C[c],r)
   for z in range(4):det(x+104+abs(z-1)*20,1513+z*89,21,C[51])
  if k==2:
   for s1,c in [(0,53),(22,50),(46,4)]:
    d.rounded_rectangle((x+82+s1,1450+s1,x+435-s1,1746-s1),radius=36,fill=C[c])
   d.rounded_rectangle((x+205,1425,x+307,1646),radius=19,fill=C[51]);det(x+256,1525,25,C[4])
   for u in [170,347]:brush([(x+u,1717),(x+u,1837)],C[25],16);det(x+u,1781,24,C[51])
 im.save(out/'05_归种.png')
if __name__=='__main__':sheets()
