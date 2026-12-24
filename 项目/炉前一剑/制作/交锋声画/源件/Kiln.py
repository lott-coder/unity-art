"""Bake procedural particle field maps for Unity (no gameplay dependency)."""
import numpy as np
from pathlib import Path
from sys import argv
import zlib,struct
out=Path(argv[1]);out.mkdir(exist_ok=True,parents=True)
def chunk(name,b):
 return struct.pack('>I',len(b))+name+b+struct.pack('>I',zlib.crc32(name+b))
def emit(name,arr,ss=2):
 h,w=arr.shape[:2];H,W=h//ss,w//ss
 a=arr.reshape(H,ss,W,ss,4).mean(axis=(1,3));a=np.rint(255*np.clip(a,0,1)).astype('uint8')
 b=b''.join(b'\0'+row.tobytes() for row in a)
 (out/('Forge'+name+'.png')).write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(b,8))+chunk(b'IEND',b''))
def grid(n):
 global x,y,r,theta
 y,x=np.mgrid[0:n,0:n].astype('float32');x=(x+.5)*2/n-1;y=1-(y+.5)*2/n;r=np.hypot(x,y);theta=np.arctan2(y,x)
def sc(v):return np.clip(v,0,1)
def rgba(c,a):return np.stack([q+0*a for q in [*c,a]],axis=-1)
def glow(s,k=2):return np.exp(-(r/s)**k)
def beam(a,l,w,s=1,curve=0,off=0):
 a=np.deg2rad(a);u=x*np.cos(a)+y*np.sin(a);v=x*np.sin(a)-y*np.cos(a)
 u=u/l;v=(v-off-curve*u*u)/w
 return sc((1-np.abs(u)**s-np.abs(v))*9)
def sweep(angle,w0,w1,radius,w,strength=1):
 a=(theta-np.deg2rad(angle)+np.pi)%(np.pi*2)-np.pi;d=np.where(a<0,-a/np.deg2rad(w0),a/np.deg2rad(w1))
 return sc((1-d**1.4-abs(r-radius)/w)*6)*strength
white=(1,1,1)
grid(256)
emit('Feather',rgba(white,sc(.92*glow(.225,1.72)+.22*glow(.469))))
emit('Sliver',rgba(white,sc(beam(0,.966,.223,1.12)*.96+.31*np.exp(-6*x**2-15*y**2))))
chip=sc(np.minimum.reduce([.61-y,.18+x*.9-y*.39,.36-x-y*.07,.61+y+x*.9,.43+y+.05*x])*90)
emit('Scale',rgba((1,sc(.43+y*.18+chip*(x>0)*.43),.4),chip))
grid(512)
flare=beam(11,.964,.031, .85)+beam(101,.449,.034,.8)+beam(49,.279,.026)+beam(-47,.33,.025)+.8*glow(.188,1.0)+glow(.055)
emit('Anvil',rgba((1,sc(1-r*.26),sc(.98-.65*r)),sc(flare)))
parry=sweep(115,64,38,.763,.031)+sweep(304,45,58,.763,.034)+sweep(1,36,55,.83,.008,.6)+sweep(200,44,52,.83,.011,.55)
parry+=sweep(123,43,55,.687,.011,.72)+sweep(288,38,33,.694,.01,.67)
for a in [-36,147,153,-29,42,224]:
 parry+=beam(a,.96,.016,.79)*(r>.638)*(np.cos(theta-np.deg2rad(a))>.84)
emit('Quench',rgba((1,.91,.61),sc(parry+.22*np.exp(-abs(r-.766)/.038)*parry)))
impact=beam(32,.957,.065,.8,.145)+beam(32,.84,.028,1.3,.105,-.116)*.72+beam(32,.52,.016,.9,.089,.088)*.86
emit('Gash',rgba((1,.85,.71),sc(impact+.52*glow(.349,1.4))))
grid(768)
fract=np.zeros_like(r)
def line(a,b,w1,w2,intensity=1):
 dx=b[0]-a[0];dy=b[1]-a[1];mag=np.hypot(dx,dy);u=((x-a[0])*dx+(y-a[1])*dy)/mag**2;v=((x-a[0])*dy-(y-a[1])*dx)/mag
 return sc((np.maximum(0,(1-u)*w1+u*w2)-abs(v))*250)*sc(u*175)*sc((1-u)*175)*intensity
def poly(points,wide=1):
 for a,b in zip(points,points[1:]):
  fract[:]+=line(a[:2],b[:2],a[2]*wide,b[2]*wide)
for px,py,mirror in [(-1,-1,-.03),(1,1,.025)]:
 def shard(data,g=1):
  poly([(px*k,py*q+mirror,z) for k,q,z in data],g)
 shard([(-.69,.32,0),(-.46,.558,.024),(-.36,.606,.019),(-.295,.491,.006),(-.19,.823,.003)])
 shard([(-.25,.79,.002),(-.185,.50,.017),(-.112,.622,.006),(.084,.646,.002)])
 shard([(.114,.732,.024),(.284,.56,.007),(.621,.43,.001)])
 shard([(.348,.683,.001),(.60,.491,.018),(.577,.412,.006),(.675,.36,.002)])
 shard([(.629,.309,.002),(.702,.212,.017),(.665,.038,.003),(.96,-.048,.001)])
 shard([(.684,-.013,.016),(.78,-.22,.002),(.52,-.419,.001)])
 shard([(-.462,.38,.001),(-.13,.26,.016),(-.292,.174,.005),(-.014,.091,.002)])
 shard([(.086,.02,.021),(.256,-.119,.01),(.224,-.19,.007),(.829,-.416,.001)])
 shard([(.412,.117,.009),(.54,.15,.001)])
 shard([(-.29,.401,.015),(-.422,.779,.001)])
 shard([(.26,.39,.021),(.41,.496,.001)])
 shard([(-.419,-.333,.01),(-.426,-.46,.001)])
emit('Rift',rgba((1,.81,.56),sc(fract)))
grid(256)
emit('Skim',rgba(white,np.power(sc(1-abs(y)),1.6)*(.5+.5*np.exp(-60*y*y))))
u=(x+1)/2
w=.328+.047*np.sin(11*x)+.033*np.cos(24*x)+.013*np.sin(86*x)
grain=1-.15*np.sin(x*14+2*y)-.19*np.sin(x*39+5*y)
a=(.88*np.exp(-((abs(y)-w)/.116)**2)+.392*np.exp(-(y/.684)**2))*sc(13*u)*sc(9*(1-u))
emit('Edge',rgba((1,sc(.33+.44*(abs(y)<w)),.106),sc(a*grain)))
grid(288)
def tongue(i):
 a=2*np.pi*i/16;h=(y+1)*.5
 vx=x+.085*np.sin(10*h-a)+.058*np.sin(17*h-2*a+4*x)+.079*np.sin(h*6+a-3*x)
 w=.82*np.sin(7*x-6*h+2*a)+.57*np.cos(14*x+18*h-2*a)+.28*np.sin(25*vx-23*h+3*a)+.14*np.cos(41*x+27*h-5*a)
 v=.87-.911*h-1.53*abs(vx)+.168*w
 lick=sc(.56+8*(v-.05))*sc(7.7*(h-.051-abs(x)*.14))*sc((.987-h)*16)
 body=sc(.58+v*1.7)*sc((h-.041)*8)*sc(3.5*(.89-h))
 k=sc((v-.132)*1.62)*sc(2.3*(.95-h))
 alpha=sc(lick*.88+body*.32)*sc(9*(1-abs(x)))*sc(11*(1-h))
 return rgba((1,.165+.705*k,.019+.347*k**2),alpha)
emit('Draft',np.concatenate([np.concatenate([tongue(i+j) for j in range(4)],axis=1) for i in range(0,16,4)]))
grid(256)
n=.87+.14*np.sin(9*x+4*np.cos(6*y))+.28*np.sin(18*y+3*np.cos(11*x))+.1*np.sin(29*x+19*y)
emit('CinderDust',rgba(white,sc((1-r)**2*1.22)*n))



