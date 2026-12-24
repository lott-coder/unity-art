"""Offline pigment, frame and emblem plates. Run in this directory; args: font cache, ForgeHud output."""
from PIL import Image, ImageDraw, ImageFilter
import math as m,numpy as np,random,sys,string
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
src=Path(sys.argv[1]);dest=Path(sys.argv[2])
random.seed(112);rng=np.random.default_rng(14)
chars='炉前一剑玄砧胜败试剑客守炉人生命架势火种焰刃刀附魔近身左键终结再战退出开始交锋任意战斗输入开战走位斩击按住右键防御临击点弹反两次后破势失衡时燃尽蓄积可用胜利落败取击倒点连格挡负敌闪烁灭对局锻铁炼成锋还鞘已招重来轻速破防御力气血满余剩发招式准备引燃剩余试炼焰穿挡破创燃敌击临点架焰引燃成功连防守蓄势蓄力未临时案力破暂已保留挥空连需逐灭造成·　，。×：—「」＋/！…'+string.printable
def font(source,ofl,name,wt=None):
 f=TTFont(src/source);missing=set(chars)-{chr(c) for c in f.getBestCmap()};print(source,repr(''.join(sorted(missing))))
 opt=subset.Options();opt.name_IDs=['*'];opt.name_languages=['*'];sub=subset.Subsetter(opt);sub.populate(text=chars);sub.subset(f)
 if wt: instantiateVariableFont(f,{'wght':wt},inplace=True)
 for rec in list(f['name'].names):
  if rec.nameID in [1,2,3,4,6,16,17,25]:
   label='Regular' if rec.nameID in [2,17] else name+'-Regular' if rec.nameID==6 else name
   f['name'].setName(label,rec.nameID,rec.platformID,rec.platEncID,rec.langID)
 f.save(dest/(name+'.ttf'))
 (dest/(name+'-OFL.txt')).write_text((src/ofl).read_text(encoding='utf8')+'\nSubset and renamed for ForgeHud by the project art team.\n',encoding='utf8')
font('Ma.ttf','ofl1.txt','EmberBrush')
font('Song.ttf','ofl2.txt','EmberSerif',625)
k=3
def canvas(w,h):
 global I,D,W,H
 W=w;H=h;I=Image.new('RGBA',(k*w,k*h));D=ImageDraw.Draw(I)
def save(n): I.resize((W*2,H*2),Image.Resampling.LANCZOS).save(dest/(n+'.png'))
def p(P,c):D.polygon([(int(x*k),int(y*k)) for x,y in P],c)
def l(P,c,w=1):D.line([(int(x*k),int(y*k)) for x,y in P],c,round(w*k))
def dia(x,y,a,b,c):p([(x-a,y),(x,y+b),(x+a,y),(x,y-b)],c)
def bar(n,w,h,tone,glint):
 canvas(w,h)
 for j in range(h*k):
  y=j/(h*k);base=(1-.46*y+.22*m.sin(y*m.pi))
  for i in range(w*k):
   lum=base*(1-.085*m.cos(i*.008)+random.uniform(-.04,.04))
   I.putpixel((i,j),tuple(min(int(t*lum),255) for t in tone)+(255,))
 if n=='GuardBand':
  for i in range(0,w,15):l([(i+5,0),(i,h)],'#8f512398',2)
 l([(0,.5),(w,.5)],glint,1);l([(0,h-.6),(w,h-.6)],'#461a18',1)
 save(n)
bar('Blood',424,16,(213,67,58),'#ffb689')
bar('GuardBand',320,11,(255,184,75),'#ffea9d')
gold='#c49962';hi='#ffdb94';deep='#171923';ink='#090e18'
for n,w,h,step in [('Boss',720,14,20),('Self',400,16,5),('Guard',330,10,0)]:
 Wpad=35;canvas(w+70,h+34);a=Wpad;b=Wpad+w;mid=H/2
 def box(extra,c):p([(a-extra-h*.38,mid),(a-extra,17-extra),(b+extra,17-extra),(b+extra+h*.38,mid),(b+extra,H-17+extra),(a-extra,H-17+extra)],c)
 box(6,'#060b14ca');box(4,'#7e6250');box(3,ink); box(1,'#453238' if step else '#333242')
 l([(a,13),(b,13)],'#d2ad78');l([(a,H-13),(b,H-13)],'#856948')
 for x,sign in [(a,-1),(b,1)]:
  def side(coords,c):p([(x+u*sign,mid+v) for u,v in coords],c)
  side([(0,-h/2-5),(24,0),(0,h/2+5),(5,0)],ink)
  side([(1,-h/2-4),(23,0),(1,h/2+4),(8,0)],gold)
  side([(6,-h/2),(19,0),(6,h/2),(11,0)],deep)
  side([(-14,-h/2-7),(7,-h/2-7),(31,0),(19,-2),(4,-h/2-5)],hi)
  dia(x+sign*16,mid,3,3,hi)
  dia(x+sign*30,mid,2,2,gold)
 save(n+'Frame')
 if step:
  canvas(w,h)
  for j in range(1,step):
   x=w*j/step;t=h if step==5 or j%5==0 else h*.48
   l([(x,0),(x,t)],'#160f19c4',2 if t==h else 1.65)
   l([(x+1.35,0),(x+1.35,t)],'#ffcd9b6c',.66)
  save(n+'Notches')
canvas(62,68)
dia(31,34,26,29,ink);dia(31,34,24,27,gold);dia(31,34,22,25,'#182232')
for i in [-1,1]:
 l([(31+i*4,3),(31+i*28,30)],'#b58f68',1.5)
 dia(31+i*27,34,3,4,hi)
dia(31,34,7,10,'#67635b');dia(31,34,5,8,deep)
save('Coal')
canvas(62,68)
for j in range(32,2,-1):
 a=int(135*(1-j/32)**.8);dia(31,34,j,j*1.13,(255,93,14,a))
dia(31,34,22,25,'#e27438');dia(31,34,20,23,'#72221b')
p([(30,12),(40,25),(41,32),(46,27),(46,39),(42,46),(31,53),(20,46),(16,37),(18,25),(23,32),(30,21)],'#ff8c29')
p([(33,21),(38,34),(43,33),(39,45),(31,51),(24,46),(20,37),(24,39)],'#ffdf62')
p([(31,31),(36,42),(32,49),(27,44)],'#fffdf0')
save('Ember')
canvas(400,22)
for a,s in [(200,1),(200,-1)]:
 p([(a+s*14,10),(a+s*200,11),(a+s*14,12)],gold);dia(a+s*18,11,4,3,hi)
dia(200,11,11,10,gold);dia(200,11,9,8,deep);dia(200,11,5,5,hi)
save('Divider')
canvas(58,58);dia(29,29,28,28,'#dda869');dia(29,29,26,26,'#992e21');dia(29,29,22,22,'#e5ae65');dia(29,29,21,21,'#a72817')
p([(27,9),(31,9),(31,29),(40,34),(31,33),(29,43),(27,33),(18,34),(27,29)],'#ffdda0')
for x in [21,37]:l([(x,22),(x,27)],'#ffdda0',2)
save('Seal')
for n,w,h in [('Veil',256,128),('Haze',256,128),('Corner',256,128),('Notice',512,96),('Cinder',512,256)]:
 y,x=np.mgrid[0:h,0:w];x=x/(w-1);y=y/(h-1)
 if n=='Veil':a=(1-y)**1.5*.97
 if n=='Haze':a=(y**1.45)*.98
 if n=='Corner':a=np.maximum(0,1-x**2-y**2)**1.3*.88
 if n=='Notice':a=np.minimum(1,np.sin(x*np.pi)*1.9)*np.minimum(1,np.sin(y*np.pi)*1.6)*.93
 if n=='Cinder':a=.25+.61*np.sin(y*np.pi)**6
 im=Image.new('RGBA',(w,h),'#060c16');im.putalpha(Image.fromarray(np.clip(a*255,0,255).astype(np.uint8)));im.save(dest/(n+'.png'))



