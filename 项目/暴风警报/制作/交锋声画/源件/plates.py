"""原创接点。直接生成可编辑分层矢量帧。python plates.py bake 只重烘已有 SVG。"""
from pathlib import Path
import random,math as m,io,sys,csv
from PIL import Image
import resvg_py
B=Path(__file__).resolve().parent; V=B.parent/'验证'; OUT=B/'矢量'; OUT.mkdir(exist_ok=True)
BUILD=Path(sys.argv[2]); AT=BUILD/'StormImpact'/'Sheets';AT.mkdir(parents=True,exist_ok=True)
short=[1,1,1,1,1,2]; normal=[1,1,1,1,2,2,2,2]; hard=[1,2,1,2,2,2,2,2,2,2]; big=[1,2,2,1,2,2,2,2,2,2,2,2]; last=[2,3,2,3,2,2,2,3,3,3,3,3]
# frame size, size in units, exposure in 60 Hz ticks
spec={'LanTap':(192,.49,short),'LanCut':(320,.93,normal),'LanCleave':(448,1.22,hard),'LanRain':(512,1.71,big),
 'YueJab':(192,.51,short),'YueCross':(256,.72,normal),'YueHammer':(384,1.05,hard),'YueDrive':(384,1.13,hard),'YueSecond':(448,1.39,big),
 'Kick':(192,.52,short),'HeavyKick':(320,.87,normal),'Guard':(256,.75,normal),'Armor':(320,.82,normal),'Break':(320,.90,normal),
 'Throw':(256,.69,normal),'Tech':(320,.86,normal),'Down':(320,1,hard),'FinishLan':(512,2.33,last),'FinishYue':(512,2.33,last)}
blue=('07162d','1649bc','18dbff','88fff4','fffef1','ffe368')
warm=('250f23','ca1035','ff5520','ffd129','fffccd','81fcff')
ivory=('1a172d','933658','ff9c48','ffec94','fffef2','efffff')
shield=('110d37','342baa','8f67ff','71e2ff','ffffff','c9bfff')
brass=('210f1e','a92818','ff9115','ffe94a','ffffe0','ff5a27')
def fmt(n):return str(round(n,2))
def pair(x,y):return fmt(x)+','+fmt(y)
def pt(a,r,s=0):
 a=m.radians(a);return (r*m.cos(a)-s*m.sin(a),r*m.sin(a)+s*m.cos(a))
def add(s):buf.append(s)
def group(key,trans='',op=1):
 add('<g id="'+name+'_'+str(i)+'_'+key+'" transform="'+(trans or 'translate(0 0)')+'" opacity="'+fmt(max(0,min(1,op)))+'">')
def end():add('</g>')
def col(c):return '#'+(C[c] if isinstance(c,int) else c)
def poly(v,c,o=1):
 if o>.01:add('<polygon fill="'+col(c)+'" opacity="'+fmt(min(o,1))+'" points="'+' '.join(pair(*p) for p in v)+'"/>')
def path(d,c,o=1):add(f'<path d="{d}" fill="{col(c)}" opacity="{fmt(o)}"/>')
def dot(x,y,r,c):add(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r)}" fill="{col(c)}"/>')
def shard(a,r,R,s,w,c,o=1,k=0):
 if R-r<1 or w<.26:return
 # knife point, broad foot and chipped edge
 poly([pt(a,x,y+s) for x,y in [(r,-w*.1),(r+(R-r)*.24,-w*.49),(R,k),(r+(R-r)*.52,w*.18),(r+(R-r)*.17,w*.54)]],c,o)
def band(rx,ry,A,Z,w,c,x=0,y=0,twist=0,o=1,jag=0):
 if w<.45 or Z<=A:return
 v=[];n=max(8,int((Z-A)*.44))
 for k in range(2):
  for h in range(n+1):
   t=h/n if not k else 1-h/n; a=m.radians(A+(Z-A)*t)
   d=w*(.5-k)*m.sin(t*m.pi)**.75*(1-t*.54)
   if k and h%9==0:d*=1-jag
   v.append((x+(rx+d)*m.cos(a)+twist*m.sin(a),y+(ry+d)*m.sin(a)))
 poly(v,c,o)
def inkjet(angle,dist,width,slant,fade):
 # hand-set negative notches, rim, white spine
 for k,(c,w,dx) in enumerate([(0,1.23,3),(1,1.04,1),(2,.81,0),(3,.53,-1),(4,.22,-2)]):
  r0=fade*dist*(.80+.018*k)
  L=(dist*(1-k*.029)-r0)
  if L<3:continue
  points=[(0,0),(.11,-.48),(.52,-.35),(.31,-.18),(.65,-.24),(.59,-.105),(1,0),(.39,.245),(.48,.32),(.14,.41)]
  poly([pt(angle,r0+L*x,dx+y*w*width+slant*x) for x,y in points],c)
def chips(angles,limit=1,dots=True):
 g=random.Random(1219+sum(map(ord,name)))
 for k in range(int((54 if final else 32 if heavy else 21)*limit)):
  a=g.choice(angles)+g.uniform(-18,18)
  v=g.uniform(.5,1);d=g.uniform(.74,1.3);h=max(0,min(1,t*d));lp=g.uniform(18,70)*(1-h)**1.25
  r=(16+189*(1-(1-h)**2.4))*v;w=g.uniform(3,13)*(1-h)**.66
  if i==0:r*=.64;w*=.8
  off=g.uniform(-10,10)*(1+2*h)
  if h>.92:continue
  c=g.choice([0,1,2,2,3,4,5]);e=min(245,r+lp)
  if k%3==1:
   ar=a+h*22
   p=pt(ar,r,off);l=max(w*1.3,lp*.36)
   def tile(pad,c):
    poly([(p[0]+q[0],p[1]+q[1]) for q in [pt(ar+96*h,x*pad,y*pad) for x,y in [(-l*.7,0),(l*.16,-w*.56),(l*.68,-w*.44),(.21*l,w*.4),(-.68*l,.55*w)]]],c)
   tile(1.3,0);tile(.85,c if c!=0 else 2)
  else:
   shard(a,r,e,off,w*1.45,0);shard(a,r+1,e,off,w,c)
   if k%5==0:shard(a,r+7,e+4,off-w,1.8,4)
  if dots and k%5==2 and i>0:
   x,y=pt(a,r,off+10);dot(x,y,w*.42,2)
   if w>4:dot(x-5,y-7,w*.27,0)
def stipple(deg,x,y,scale,offset=0):
 # tapered screen-tone wedge
 add(f'<g transform="rotate({deg}) translate({fmt(x)} {fmt(y)}) scale({fmt(scale)})">')
 for h in range(8):
  for j in range(6-h//2):
   dot(h*7+(j%2)*3.5,j*7+.3*h,3.15-.32*h,offset)
 end()
def core(angles,ratio=1):
 if t>.53:return
 u=max(0,1-t*1.84)**1.36*(.9 if not i else 1.27)*ratio
 for c,b in [(0,1.5),(2,1.24),(3,.99),(4,.73)]:
  v=[]
  for a,L in angles:
   v.extend([pt(a-13,14*u*b),pt(a,L*u*b),pt(a+11,17*u*b)])
  poly(v,c)
def single():
 blast=[(0,68),(64,43),(115,55),(167,31),(211,41),(254,36),(298,59),(328,29)]
 f=(1-(1-t)**3)
 group('halftone',op=1-t*1.4)
 if heavy or final:
  stipple(-31,58+58*f,7,1.3);stipple(157,79+36*f,-6,.93,1)
  if final:stipple(60,87,-13,1.4);stipple(233,100,-11,1.44)
 end()
 group('fragment');chips([-50,-23,10,42,128,166,211,274] if not sword else [-73,67,120,31,190,212,323,14],1.6 if final else 1)
 end()
 if final:
  group('print',op=1-t*.92)
  # Centerless, irregular ink strips narrowing towards contact
  g=random.Random(861)
  for j in range(41):
   a=g.choice([4,30,145,180,220,324,258])+g.uniform(-12,12)
   r=g.uniform(72,174)+118*t;L=g.uniform(180,246);w=g.uniform(1.5,16)*(1-t)
   shard(a,r,L,0,w,0)
   if j%4==1:shard(a,r+3,L,2,w*.43,4)
  for j in range(8):
   a=j*45+f*48;R=65+150*f;band(R,R*.93,a,a+32*(1-t),15*(1-t),0,0,0,9)
  end()
 group('shock')
 if sword:
  for j in range(4):
   a=[-84,118,35,208][j]+f*24;d=[93,73,42,49][j]*(1-t*.88)
   R=(40+139*f)*(1-j*.089);w=(15-j*3)*(1-t)**1.17
   band(R,R*.86,a,a+d,w*1.46,0,0,0,13,1,.76)
   band(R,R*.86,a,a+d,w,2+j%2,0,0,13)
   band(R+6,R*.86+6,a-11,a+d*.73,w*.3,4,0,0,13)
 else:
  # a canted piston pressure wave / foot shock ellipse
  for j in range(2 if name in ('YueSecond','FinishYue','YueDrive') else 1):
   h=max(0,t-.125*j)
   if h==0 and j:continue
   cx=(22+107*(1-(1-h)**2.4))*(1-.39*j)
   R=(52+139*(1-(1-h)**3))*(1-.26*j); w=(26 if heavy else 17)*(1-h)**1.38
   for a,b in [(-76+15*h,22-22*h),(27+23*h,105),(-161,-100),(120,145-16*h)]:
    for shift,c,th in [(0,0,1.61),(0,1,1.2),(2,2,.99),(5,3,.48),(7,4,.23)]:
     band(R*.39+shift,R+shift,a,b,w*th,c,cx,0,-21,1,.66)
   if name in ('YueDrive','YueSecond','FinishYue') and t<.78:
    for si in (-1,1):
     for a in range(3):
      p=cx+R*.32+a*8;yy=si*(21+a*6)
      poly([(p,yy),(p+7,yy),(p-7,yy+si*29),(p-16,yy+si*29)],3 if a==1 else 0)
 end()
 if name in ('YueSecond','FinishYue'):
  group('second_stage',op=1-t*.96)
  # blunt trailing edge and stepped motor cleats
  for b in [-1,1]:
   for j in range(2):
    x=(28+111*f)-j*43
    add(f'<g transform="translate({fmt(x)} {fmt(-b*t*84)}) scale({fmt((1-t)**.58)} {fmt(-b*(1-t)**.72)})">')
    path('M-41 126 L-76 153 -42 95 -64 103 23 24 69 17 49 56 39 49 10 125 9 99 -28 143 -17 111 -57 159 Z',0)
    path('M-52 127 L-22 84 -40 91 22 30 61 21 45 49 39 40 14 102 12 85 -18 127 -7 95 Z',2)
    path('M-27 97 L24 32 61 21 48 28 33 29 -7 88 2 69 Z',3)
    path('M-27 91 L13 37 50 27 25 38 Z',4)
    for v in range(3):
     poly([(43-v*9,61+v*14),(61-v*9,54+v*14),(56-v*9,64+v*14),(38-v*9,72+v*14)],3)
    end()
  end()
 if name in ('LanRain','FinishLan'):
  group('rain',op=1-t)
  for b in [-1,1]:
   add(f'<g transform="rotate({-4 if not final else -11}) scale({b} {b}) translate({fmt(f*131)} 0) scale({fmt(1-.63*f)} {fmt(1-t)})">')
   path('M-10 0 L132 -51 104 -27 221 -24 158 -11 233 -7 160 2 172 7 36 7 Z',0)
   path('M-4 0 L110 -40 88 -22 196 -22 74 -7 218 -7 68 5 Z',2)
   path('M-4 0 L83 -27 55 -12 137 -18 44 -4 189 -6 23 3 Z',4)
   for h in range(7):
    poly([(155-h*5,16),(157-h*5,16),(182-h*5,59-h*4)],2 if h%2 else 4)
   end()
  end()
 group('rupture')
 if sword:
  A={'LanCleave':43,'LanCut':-14,'LanRain':-4,'FinishLan':-11}[name]
  rays=[(A,237,24,2),(A+177,212,15,-3),(A-63,166,35,-9),(A+112,139,19,12),(A+51,112,27,14),(A+205,97,18,-5)]
  if name in ('LanRain','FinishLan'):
   rays.extend([(A+4,211,8,6),(A+182,233,5,1),(A-80,194,12,-8)])
 elif name in ('Kick','HeavyKick','LanTap'):
  rays=[(-39,203,36,9),(21,180,23,-8),(58,122,30,6),(145,143,25,10),(220,135,27,-5),(282,115,18,-2)]
 else:
  rays=[(-36,222,41,-9),(26,192,40,-9),(-78,128,28,3),(94,101,22,-3),(167,169,17,-12),(208,114,16,4),(1,224,22,-5)]
  if name=='YueHammer':rays=[(a+23,b,c,d) for a,b,c,d in rays]
 for n,(a,L,w,s) in enumerate(rays):
  h=min(1,t*(1.42+n*.092))
  if h>=1:continue
  K=(.56 if not i else 1 if i==1 else 1.03)
  inkjet(a,L*K,w*(1-h)**1.2*(1.24 if heavy else 1),s,max(0,h-.22)*1.26)
  if n%2==0:shard(a,L*(.23+h*.7),L*K+5,-w*.47,4*(1-h),4)
 end()
 group('key')
 if i==0 or heavy and i==1:
  # graphic contact. solid ink plate only on strong impact
  if heavy:
   for j in (0,1):
    a=-47+j*180
    shard(a,12,146,0,19,0)
  if final and i==0:
   core(blast,1.65)
 core(blast,1.14 if heavy else .95)
 end()
def defense():
 f=1-(1-t)**3;g=1-t;A=name=='Armor'
 group('ricochet')
 chips([141,167,203,220,-100,96],.75)
 end()
 group('lock')
 if A:
  # two separated steel gates bite, hazard stripe and escape steam
  for si in [-1,1]:
   add(f'<g transform="scale(1 {si}) translate({fmt(24*f)} {fmt((30 if i==0 else 0)+59*t*t)}) scale(1 .94)">')
   for j in range(2):
    add(f'<g transform="translate({-j*27} {j*36})" opacity="{fmt(g**(1+j))}">')
    path('M-48 3 L-15 0 52 92 32 137 -15 139 10 98 Z',0)
    path('M-38 7 L-17 5 44 93 28 130 -4 132 18 98 Z',2)
    path('M-30 6 L-17 5 44 93 28 130 21 130 33 94 Z',4)
    for y in (27,49,71):
     x=.68*y;poly([(x-30,y),(x-10,y),(x-16,y+10),(x-23,y+10)],0)
    path('M-9 158 L42 150 56 111 55 150 33 165 Z',3)
    end()
   end()
  # sparks kick back toward attacker
  if t<.57:
   for a in [151,182,210]:inkjet(a,136 if i else 88,13*g,-6,f*.94)
 else:
  r=112+76*f;cx=54+24*f
  for j in range(3):
   R=r-j*21;w=(23-j*8)*g
   for a,z in [(88+9*t,180-27*t),(180+32*t,267-21*t),(270+9*t,337-37*t),(24+24*t,72)]:
    for dx,c,k in [(0,0,1.49),(0,1,1.18),(-2,2,1),(-4,3,.61),(-6,4,.31)]:band(R*.4+dx,R+dx,a,z,w*k,c,cx,0,9,1)
  for si in [-1,1]:
   for j in range(4):
    x=15+j*5;y=si*(81+11*j+54*f)
    shard(0,x,x+48-6*j,y,10*g,4 if j%2 else 1)
  if t<.6:
   for a in [135,217]:inkjet(a,140,11*g,5,f*.78)
 end()
 group('snap');core([(32,23),(88,68),(160,47),(199,52),(273,70),(314,30)],1);end()
def split():
 f=1-(1-t)**2.4;g=1-t
 group('scatter');chips([-97,44,149,194,255,282,5,-28],.82);end()
 group('crack')
 if name=='Break':
  for j,a in enumerate([4,65,110,154,231,279,316]):
   L=[177,152,110,204,134,192,128][j]
   add(f'<g transform="rotate({a}) translate({fmt(100*f)} 0) scale({fmt(.6*g+.32)} {fmt(g)})">')
   for off,c in [(7,0),(0,1),(-4,2),(-9,4)]:
    poly([(0,off),(65,off-31),(53,off-4),(L,off-40),(23,off+23),(42,off-12)],c,g**.6)
   end()
 else:
  for b in [-1,1]:
   h=f*(80 if name=='Tech' else 12)
   add(f'<g transform="scale({b} 1) translate({fmt(h)} 0)">')
   for j in range(3):
    A=(f*90-90 if name=='Throw' else -56)+j*13
    R=(44+67*f)*(1-.18*j);W=(32-9*j)*g
    for x,c in [(1.42,0),(1.05,2),(.67,3),(.31,4)]:band(R,1.27*R,A,A+(168 if name=='Throw' else 113)-65*t,W*x,c,0,0,-19)
   if name=='Tech':inkjet(0,120,22*g,0,f)
   else:inkjet(-32 if b==1 else 32,184,23*g,0,f)
   end()
 end()
 group('snap');core([(20,65),(83,32),(145,53),(211,61),(258,42),(318,66)]);end()
def ground():
 g=1-t;f=1-g**2.7
 group('wash')
 for s in [-1,1]:
  add(f'<g transform="scale({s} 1)">')
  for j in range(3):
   x=(108-22*j)*f;h=(.54 if i==0 else 1)*g*(.92-j*.08)
   add(f'<g transform="translate({fmt(x)} {fmt(-j*11)}) scale({fmt(h)} {fmt(h)})" opacity="{fmt(g**.66)}">')
   path('M-27 3 L10 -19 Q48 -62 117 -61 L88 -49 Q158 -37 184 -89 Q180 -26 110 -19 L167 -19 L109 -1 Z',0)
   path('M-20 0 L16 -17 Q46 -54 94 -57 L79 -47 Q147 -27 178 -71 Q153 -18 78 -13 L142 -14 L104 -3 Z',2)
   path('M3 -4 Q49 -51 75 -46 Q50 -43 41 -28 Q91 -49 124 -31 Q62 -37 78 -17 Z',4)
   end()
  shard(0,110*f,227,0,9*g,4);shard(0,118*f,245,-3,7*g,0)
  rng=random.Random(128+s)
  for h in range(22):
   d=rng.uniform(60,209);y=rng.uniform(8,130)
   x=21+d*f
   Y=-y*(m.sin(t*m.pi)+.21*g)
   w=rng.uniform(3,16)*g
   poly([(x,Y),(x+w,Y-w*.4),(x+w*.6,Y+w*.4),(x-w*.3,Y+w*.5)],rng.choice([0,2,3,4]))
  end()
 end()
def draw():
 global i,t,buf,heavy,final,C,sword
 sword=name in ('LanRain','LanCut','LanCleave','FinishLan')
 final=name.startswith('Finish');heavy=len(ticks)>=10
 C=blue if sword or name=='LanTap' else warm if 'Yue' in name else shield if name in ('Guard','Tech') else brass if name=='Armor' else ('112231','26668b','66c1cc','d7eceb','fffadd','fbb045') if name=='Down' else ('19091b','c6003f','ff2147','ffaccc','fffcda','ffffcc') if name=='Break' else ivory
 buf=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {cols*512} {rows*512}">']
 for i in range(len(ticks)):
  t=i/len(ticks)
  group('frame',f'translate({256+i%cols*512} {256+i//cols*512})',min(1,(1-t)*3.7))
  if name in ['Guard','Armor']:defense()
  elif name in ['Tech','Break','Throw']:split()
  elif name=='Down':ground()
  else:single()
  end()
 endtag='</svg>';add(endtag);svg.write_text('\n'.join(buf),encoding='utf8')
script=BUILD/'timing.tsv'
with script.open('w',encoding='utf8') as csvout:
 for name,(size,units,ticks) in spec.items():
  cols=3 if ticks==short else 4;rows=m.ceil(len(ticks)/cols)
  width=cols*size;height=rows*size
  svg=OUT/(name+'.svg')
  if sys.argv[1]=='draw':draw()
  if sys.argv[1] in ['bake','draw']:
   png=resvg_py.svg_to_bytes(svg_path=str(svg),zoom=2,skip_system_fonts=True)
   im=Image.open(io.BytesIO(png)).convert('RGBA').resize((width,height),Image.Resampling.LANCZOS)
   im.save(AT/f'SSAtlas_{name}.png')
  else:im=Image.open(AT/f'SSAtlas_{name}.png')
  for j in range(len(ticks)):
   a=j%cols*size;b=j//cols*size
   alpha=im.crop((a,b,a+size,b+size)).getchannel('A')
   box=alpha.point(lambda x:255 if x>10 else 0).getbbox()
   if not box or min(*box[:2],size-box[2],size-box[3])<2:print('check edge',name,j,box)
  print(name,size,units,cols,','.join(map(str,ticks)),sep='\t',file=csvout)
