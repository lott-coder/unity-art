from survey import *
from random import Random
r=Random(93)
im=Image.new('RGB',(2100,1600),'#fff2d7');d=ImageDraw.Draw(im)
ink='#313547';wood='#8e5340';gold='#edac52';blue='#226371';stone='#717f91';snow='#c7e8e0';red='#b94638'
def text(x,y,s,n):d.text((x,y),s,font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n),fill=ink)
text(52,25,'驮春记     /    山场手札      01      冬夜留下的活计',38)
for i,label in enumerate(['水碓  ·  双轮缘  R 3.65     十六斗  /  双托臂','纸鸢  ·  三开间  7.2 × 5.2     脊高 5.65','星池  ·  石唇  R 4.25     叠阶  /  根抱璇玑']):
 text(52,106+i*495,label,23)
 for j,(a,b) in enumerate([(.72,.38),(0,0),(pi/2,0),(pi,0),(0,pi/2)]):
  x0=244+408*j;y0=345+495*i;S=34
  def P(x,y,z):return (x0+S*(x*cos(a)+z*sin(a)),y0-S*((y-2.65)*cos(b)+(z*cos(a)-x*sin(a))*sin(b)))
  def L(ps,w=.1,c=ink):d.line([P(*p) for p in ps],c,max(1,round(w*S)),joint='curve')
  def O(rad,z,w,c,hor=False,y=2.6):L([(rad*cos(t),y if hor else y+rad*sin(t),rad*sin(t) if hor else z) for t in np.linspace(0,tau,81)],w,c)
  L([(-5,0,0),(5,0,0)],.03,'#b6a796')
  if i==0:
   for k in (1,-1):
    z=k*.67
    O(3.33,z,.32,wood);O(2.84,z,.16,gold)
    for t in np.arange(16)*pi/8:
     L([(0,2.6,z),(3.45*cos(t),2.6+3.45*sin(t),z)],.14,wood)
     L([(3.52*cos(t),2.6+3.52*sin(t),d) for d in (-.82,.82)],.23,blue)
    for q in (1,-1):L([(1.46*q,-.68,k*1.51),(0,2.6,k*1.51)],.32,ink)
    O(.53,z,.37,red)
   L([(0,2.6,-2),(0,2.6,2)],.48,gold)
  elif i==1:
   for k in (1,-1):
    for x in (-3.6,-1.2,1.2,3.6):
     L([(x,0,k*2.6),(x,3.4,k*2.6)],.23,wood)
     L([(x,2.16,k*2.6),(x-.95,3.3,k*2.6)],.13,wood)
    L([(-3.9,3.15,k*2.6),(3.9,3.15,k*2.6)],.34,red)
    for z in np.arange(0,3.69,.17):L([(x,3.25+2.4*(1-z/3.7)**1.72+.34*(x/4.4)**6,z*k) for x in np.linspace(-4.4,4.4,23)],.22,blue)
    L([(4.4,3.65,k*3.63),(-4.4,3.65,k*3.63)],.11,gold)
   for n in range(4):L([(n-2,3.12,-2.73),(n-2,2.24,-2.73)],.71,red if n%2 else gold)
   L([(-1.8,.98,-3),(1.8,.98,-3)],.25,wood)
  else:
   for n in range(4):O(4.25-.31*n,0,.36,stone if n%2 else ink,True,.14+n*.14)
   for n in range(15):O(2.94-.18*n,0,.2,blue,True,.5)
   for k in (1,-1):
    L([(0,1,3),(.8*k,3,3),(2*k,4.8,2.7),(3.8*k,5.5,2.8)],.52,wood)
    for n in range(3):L([(0,2,3),(k*(2+.26*n),.98,2),(k*(3+n*.27),.7,.2),(k*(2+.5*n),.25,-2.6)],.23,wood)
   L([(0,0,3),(0,4,3)],.76,wood)
   for rad in [1.4,1.58]:L([(rad*cos(t),3.72+rad*sin(t),2.35) for t in np.linspace(0,tau,60)],.11,gold)
  text(x0-107,y0+162,['斜视 · 结构意向','正面   − Z','侧面   − X','背面   + Z','俯视   + Y'][j],19)
im.save('预览/设定.png');im.resize((1050,800)).save('预览/design.jpg')
