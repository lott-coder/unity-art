from math import *
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
names=['Xingxibu','Fengzhengya','Dongxingtai']
places=['杏溪埠','风筝垭','冻星台']
# z,x,halfwidth,ground. Face along positive Z.
maps=[
[(-6,0,6,0),(0,0,6,0),(6,0,4,0),(8,0,3.5,0),(16,0,3.5,0),(20,0,5,0),(25,2,10,0),(34,3,13,0),(43,2,10,0),(49,-1,5,.35),(54,-4,5,.9),(58,-4,5,.9),(62,-4,5,.9),(69,-9,4,.6),(75,-7,5,.2),(80,0,11,0),(89,2,15,0),(98,4,11,0),(106,9,4,1),(113,11,8,1.5),(118,11,7,1.5),(124,6,4,1.9),(131,1,13,2),(143,0,18,2),(155,-1,14,2),(161,-1,7,2)],
[(-7,1,6,0),(0,0,8,0),(7,-2,7,0),(13,-8,5,1),(19,-14,6,2.8),(25,-16,11,3),(34,-16,14,3),(43,-15,11,3),(49,-9,5,4.2),(54,-2,5,5),(58,-2,5,5),(62,-2,5,5),(67,5,4.5,6),(74,9,4.5,7.8),(80,5,11,8.8),(89,3,14,8.8),(98,3,11,8.8),(105,-3,4.5,10.2),(112,-10,8,11),(118,-11,8,11),(125,-6,5,12.4),(132,4,14,13.4),(143,8,19,13.4),(155,10,15,13.4),(161,9,8,13.4)],
[(-6,0,4,0),(0,0,6,0),(7,1,4.5,1.7),(16,7,3.9,5),(24,10,11,6.6),(34,10,13,6.6),(43,8,12,6.6),(49,5,5,8),(54,3,5,9.6),(58,3,5,9.6),(62,3,5,9.6),(69,-3,3.6,11.3),(74,-12,6,13),(80,-14,11,14.5),(89,-13,14,14.5),(98,-13,11,14.5),(104,-15,4.2,16.2),(113,-13,8,19),(118,-13,7,19),(125,-7,4,21),(132,-4,13,23),(143,-3,18,23),(155,-4,15,23),(163,-4,7,23)]]
class Route:
 def __init__(self,i):
  self.i=i; self.s=[1,-1,1][i]
  a=np.array(maps[i],float)
  self.curve=PchipInterpolator(a[:,0],a[:,1:],axis=0)
  self.lo=int(a[0,0]);self.hi=int(a[-1,0])
  self.f,self.w,self.y=self.at(58)
  self.b=self.f+5*self.s
  self.g=[7,8,7][i]
  self.token=self.b+self.s*(self.g+4)
  self.j=82
 def at(self,z):return tuple(self.curve(z))
 def edge(self,z,s):x,w,h=self.at(z);return x+w*s
 def branch(self,z):
  k=self.s; q=(z-58)/24
  x=self.token+k*[2*sin(q*pi),-3*sin(q*pi*1.1),-6*q*q][self.i]
  j=self.j
  end=self.edge(j,k)+3*k
  a=max(0,(q-.38)/.62); x=x*(1-a)+end*a
  w=2.05+2.2*exp(-((z-58)/5.3)**2)+.95*exp(-((z-82)/3.8)**2)
  if z<62:x=self.token;w=4
  h=self.y+(self.at(j)[2]+1.15-self.y)*max(0,q)**1.33+sin(pi*max(0,q))*[.8,1.6,1.1][self.i]
  # blend the last landing down to a short, one-way lip
  a=np.clip((z-78)/6.4,0,1)
  h=(1-a*a*(3-2*a))*h+a*a*(3-2*a)*(self.at(85)[2]+.592)
  return x,w,h
 def pos(self,z,dx=0):x,w,y=self.at(z);return [x+dx,y,z]
 def side(self,z,dx=0):x,w,y=self.branch(z);return [x+dx,y,z]
if __name__=='__main__':
 im=Image.new('RGB',(1800,1330),'#f4efdc');d=ImageDraw.Draw(im)
 ink='#1e3e50'; path='#e3ae59'; mist='#a3bac0';wood='#823f30';red='#dd5238'; jade='#358e80'
 def label(x,y,s,size=20,c=ink):d.text((x,y),s,font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',size),fill=c)
 label(48,20,'驮春记    /    山谷行脚图      一格十米     ↑ +Z',34)
 label(925,32,'石径与台地      绕行旧物      花桥      守主与遭遇      茶亭',22)
 for i in range(3):
  r=Route(i); x0=295+590*i;S=5.45
  label(x0-235,87,places[i]+'      '+['水脉绕滩  ·  高差 2 m','穿过风口  ·  高差 13.4 m','越过雪线  ·  高差 23 m'][i],24)
  def P(x,z):return x0+x*S,1010-z*S
  for z in range(0,161,10):d.line([P(-43,z),P(43,z)],'#dfd9c9');label(x0-265,P(0,z)[1]-7,str(z),12)
  for x in range(-40,41,10):d.line([P(x,-7),P(x,165)],'#dfd9c9')
  for part,a,b,c in [(r.at,r.lo,r.hi,mist),(r.branch,54,85,jade)]:
   for k in [1,-1]:
    for z in range(a,b):
     if i==0 and a<0 and 8<=z<16:continue
     x,w,y=part(z);X,W,Y=part(z+1)
     d.polygon([P(x,z),P(x+w*k,z),P(X+W*k,z+1),P(X,z+1)],c)
   d.line([P(part(z)[0],z) for z in range(a,b)],path,8 if a<0 else 5)
  d.line([P(r.b,58),P(r.token-4*r.s,58)],red,17)
  if not i:d.line([P(0,8),P(0,16)],red,22)
  for z,l in [(34,'01'),(89,'02'),(143,'守主')]:
   x,_,y=r.at(z);v,u=P(x,z);t=(8 if z<100 else 12)*S
   d.ellipse((v-t,u-t,v+t,u+t),outline=ink,width=2);label(v+9,u-15,l,15)
  for x,z,l in [(r.token,58,'旧物'),(r.at(114)[0]+5,114,'茶亭'),[(-8,41,'水车'),(7,3,'作坊'),(6,151,'星池')][i]]:
   u,v=P(x,z);d.ellipse((u-11,v-11,u+11,v+11),wood);label(u+12,v-16,l,19,wood)
  d.line([P(r.f,58),P(r.token,58)],'#ffffff',2)
  label(x0-230,1078,'沿路展开    A — A′     纵向放大 2.4 倍',17)
  def cut(z,y):return x0-235+z*2.8,1275-y*6.72
  for z in range(r.lo,r.hi):
   if not i and 8<=z<16:continue
   y=r.at(z)[-1];d.line([cut(z,y),cut(z,-3)],mist,4)
  d.line([cut(z,r.at(z)[2]) for z in range(r.lo,r.hi)],ink,3)
  d.line([cut(z,r.branch(z)[2]) for z in range(54,86)],jade,4)
  for z in [2,58,114,143]:
   y=r.at(z)[-1];d.line([cut(z,y),cut(z,y+1.6)],red,4);d.line([cut(z-6,y+4.3),cut(z+9,y)],wood,1)
 im.save('预览/行脚图.png'); im.resize((1080,798)).save('预览/plan.jpg')
