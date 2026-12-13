"""逆晓列车 | 纯离线笔触、轨迹和分层动画源。坐标按 Unity 米制。"""
import json, os, math, random, sys
from pathlib import Path
from math import sin,cos,pi,sqrt,exp
from PIL import Image
import numpy as np
BASE=Path(__file__).resolve().parent
STUDIO=Path(os.environ['TEMP'])/'DawnVfxStudio-01a26f6e'
OUT=STUDIO/'Assets'/'DawnRail'/'Art'/'VFX'
CAT=[]
C='47EDFF'; W='ECFFFF'; G='FFB534'; I='FFF3CC'; P='FF388F'; V='C82460'; B='131533'
R='FF593D'; A='1282CB'; L='C8BFFF'; D='50214D'; O='FF741D'
# brush, keyline, corona. Strips 1-4 have a single bright edge and tapering speed cuts.
def atlas():
    data=np.zeros((1024,1024,4),np.uint8)
    x,y=np.meshgrid(np.linspace(0,1,1024),np.linspace(0,1,128))
    def row(k,stops,ink=False):
        z=y.copy()
        if ink:
            z+=np.sin(15*x+6*y)*.017+np.sin(39*x+8*y)*.004
        p=np.empty((128,1024,4),float)
        for i in range(4):
            p[:,:,i]=np.interp(z,[t for t,h in stops],[int(h[2*i:2*i+2],16) for t,h in stops])
        if ink:
            for a,b,c,d,e in [(0,.78,.47,.032,.14),(.16,.92,.57,.052,-.21),(.32,.84,.19,.018,.16),(.02,.56,.29,.026,.14),(.00,.62,.69,.008,-.1),(.14,.67,.12,.033,.15),(.63,.96,.27,.043,.22)]:
                s=np.clip((x-a)/(b-a),0,1)
                m=np.abs(z-c-e*(s-.38))<d*np.sin(pi*s)**.8
                p[m,3]*=.14
            p[:,:,3]*=(.19+.81*np.clip(x*2.3,0,1)**.72)
        data[k*128:(k+1)*128]=np.clip(p,0,255).astype('uint8')
    row(0,[(0,'ffffff00'),(.05,'ffffff00'),(.14,'ffffff12'),(.30,'ffffff3c'),(.42,'ffffff92'),(.5,'ffffffff'),(.58,'ffffff92'),(.70,'ffffff3c'),(.86,'ffffff12'),(.95,'ffffff00'),(1,'ffffff00')])
    for k,colors in enumerate([('1A44C8','0AAAD9',C,W),('AD183B','FF5015',G,I),('700457','CD0E6A',P,'FFE3F6'),('333288','747EE1','BED8FF',W)],1):
        lo,mid,hi,core=colors
        row(k,[(0,lo+'00'),(.07,lo+'00'),(.15,lo+'58'),(.29,mid+'A0'),(.49,mid+'D4'),(.585,hi+'F9'),(.61,lo+'81'),(.65,hi+'E3'),(.69,core+'FF'),(.755,core+'FF'),(.80,hi+'F8'),(.86,mid+'5C'),(.98,mid+'00')],True)
    row(5,[(0,'ffffff00'),(.06,'ffffff00'),(.17,'ffffff32'),(.29,'ffffffb0'),(.33,'ffffffff'),(.67,'ffffffff'),(.71,'ffffffb0'),(.83,'ffffff32'),(.94,'ffffff00'),(1,'ffffff00')])
    row(6,[(0,'ffffff00'),(.09,'ffffff00'),(.18,'ffffff0a'),(.47,'ffffff4a'),(.82,'ffffffbd'),(.935,'ffffffff'),(1,'ffffffff')])
    row(7,[(0,'ffffffff'),(1,'ffffffff')])
    OUT.mkdir(parents=True,exist_ok=True)
    Image.fromarray(data).save(OUT/'DawnBrush.png')
def v(x=0,y=0,z=0):return np.array([x,y,z],float)
X,Y,Z=v(1),v(0,1),v(0,0,1)
def plane(a=X,b=Y,pos=v()):
    def point(x,y):return pos+x*a+y*b
    return point
xy,xz,yz=plane(),plane(X,Z),plane(Z,Y)
def unit(x):return x/max(1e-6,np.linalg.norm(x))
def rgba(c,a=1):
    return [int(c[i:i+2],16) for i in (0,2,4)]+[int(255*max(0,min(1,a)))]
def ev(f,t):return f(t) if callable(f) else f
def lobe(t):return max(.00001,sin(pi*t))**.72
def blade(t):return max(.00001,sin(pi*t))**.45*(.09+1.26*t**1.3)
def lerp(a,b,t):return (1-t)*a+t*b
class Layer:
    def __init__(self,fx,name,order):
        self.fx=fx
        self.name=name
        self.qty=0
        self.val=dict(name=name,order=order,points=[],indices=[],curves=[])
        fx.val['layers'].append(self.val)
    def add(self,p,c,a=1,u=.5,v=.5,k=7):
        self.val['points'].extend([round(float(h),5) for h in p]+[round(.002+.996*u,5),round(1-(k+.013+.974*v)/8,5)]+rgba(c,a))
        self.qty+=1
    def face(self,ps,c,alpha=1):
        j=self.qty
        for i,p in enumerate(ps):
            self.add(p,c[i] if isinstance(c,list) else c,alpha[i] if isinstance(alpha,list) else alpha)
            if i>=2:self.val['indices'].extend([j,j+i-1,j+i])
    def strip(self,n,f,g,c='FFFFFF',alpha=1,k=5):
        j=self.qty
        for i in range(n+1):
            t=i/n
            for r,h in enumerate((f,g)):
                self.add(h(t),ev(c,t),ev(alpha,t),t,r,k)
            if i:
                l=j+2*i
                self.val['indices'].extend([l-2,l-1,l,l,l-1,l+1])
    def stroke(self,fn,side,w,c='FFFFFF',alpha=1,k=5,n=12,shape=lambda t:1):
        def p(t,d):
            return fn(t)+d*.5*w*shape(t)*ev(side,t)
        self.strip(n,lambda t:p(t,-1),lambda t:p(t,1),c,alpha,k)
    def bar(self,p,q,side,w,c,alpha=1,k=5):
        if k==0:
            self.stroke(lambda t:lerp(p,q,t),side,w,c,lambda t:ev(alpha,t)*lobe(t)**.77,k,10,lambda t:lobe(t)**.5)
        else:self.stroke(lambda t:lerp(p,q,t),side,w,c,alpha,k,1)
    def line(self,pl,x,y,i,j,w,c,alpha=1,k=5):
        self.bar(pl(x,y),pl(i,j),unit(pl(y-j,i-x)-pl(0,0)),w,c,alpha,k)
    def arc(self,pl,r,a,b,w,c='FFFFFF',alpha=1,k=5,shape=lambda t:1,n=0):
        def radial(t):return pl(cos(lerp(a,b,t)),sin(lerp(a,b,t)))-pl(0,0)
        self.stroke(lambda t:pl(0,0)+ev(r,t)*radial(t),radial,w,c,alpha,k,n or max(5,int(abs(b-a)*14)),shape)
    def facet(self,center,direction,across,h,w,c,alpha=1,tip=.5):
        self.face([center-h*tip*direction,center+w*.5*across,center+h*(1-tip)*direction,center-w*.5*across],c,alpha)
    def glint(self,center,pl,h,w,c,alpha=1):
        for d,vv,ww in [(0,w,h*.10),(pi/2,h,w*.18)]:
            self.facet(center,pl(cos(d),sin(d))-pl(0,0),pl(-sin(d),cos(d))-pl(0,0),vv,ww,c,alpha)
    def curve(self,clip,key,arr):
        self.val['curves'].append(dict(clip=clip,key=key,data=[round(float(a),5) for a in arr]))
    def anim(self,clip=None,a=None,s=None,**kw):
        clip=clip or self.fx.val['clips'][0]['name']
        if a is not None:kw['a']=a
        if s is not None:kw.update(sx=s,sy=s,sz=s)
        for key,arr in kw.items():
            self.curve(clip,key,arr if type(arr) in (list,tuple) else [0,arr,1,arr])
        return self
class Fx:
    def __init__(self,folder,name,label,usage,clips,view,peak=.35):
        if type(clips) in (float,int):
            clips=[('Loop' if clips<0 else 'Play',clips)]
        self.val=dict(folder=folder,name=name,label=label,usage=usage,layers=[],
          clips=[dict(name=k,duration=abs(t),loop=t<0) for k,t in clips],view=view,peak=peak)
        CAT.append(self.val)
    def layer(self,name,order=1):return Layer(self,name,order)
def done():
    d=BASE/'Build';d.mkdir(exist_ok=True)
    for f in CAT:
        for l in f['layers']:
            assert l['points'] and len(l['points'])//9<65535
            assert len(set((i['clip'],i['key']) for i in l['curves']))==len(l['curves'])
            for i in l['curves']:
                assert len(i['data'])%2==0
    (d/'Dawn.json').write_text(json.dumps(dict(effects=CAT),separators=(',',':'),ensure_ascii=False),encoding='utf8')
    print(len(CAT),'effects',sum(len(f['layers']) for f in CAT),'layers',sum(len(l['points'])//9 for f in CAT for l in f['layers']),'vertices')
    (BASE/'Index.json').write_text(json.dumps([{k:v for k,v in f.items() if k not in ('layers','view','peak')} for f in CAT],ensure_ascii=False,indent=2),encoding='utf8')



