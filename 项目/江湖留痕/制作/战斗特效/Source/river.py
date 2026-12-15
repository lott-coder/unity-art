"""江湖留痕 / 栖灯渡。离线分色和逐格笔形。xy 以画心为原点，向右、向上。"""
from pathlib import Path
import cv2, numpy as np, json, math, sys, random
from PIL import Image
from math import sin, cos, exp, pi, atan2
from functools import lru_cache
T=pi*2
def clip(x):return max(0,min(1,x))
def pt(x,y):return np.array([x,y])
def unit(a):return pt(cos(a),sin(a))
def mix(a,b,p):return a+(b-a)*p
def out(p):return 1-(1-p)**2
def path(a,b,c,d,n=81):
    u=np.linspace(0,1,n)[:,None]
    return (1-u)**3*a+3*(1-u)**2*u*b+3*(1-u)*u**2*c+u**3*d
def arc(r,a,b,z=1,n=140,ctr=pt(0,0)):
    w=np.linspace(a,b,n)
    return np.stack([r*np.cos(w),z*r*np.sin(w)],1)+ctr
def rot(p,a):return p @ np.array([[cos(a),sin(a)],[-sin(a),cos(a)]])
@lru_cache(None)
def rgb(c):return tuple(bytes.fromhex(c))
# 墨、孔雀石、薄荷、玉白，淡金、虎珀、红漆
D='0a1827'; K='123c49'; P='116471'; J='23b9a5'; M='86ffe2'; W='f3fff1'
B='442327'; A='bd6426'; O='ffb139'; Y='ffe594'; F='fff9d1'; R='ff5140'; V='792335'
class Plate:
    def __init__(self,w,h,k,seed):
        self.w,self.h,self.k=w,h,k
        self.im=np.zeros((h*2,w*2,4),np.uint8)
        self.r=random.Random(seed)
        self.aura=[]
    def poly(self,p,c,alpha=1):
        if alpha<.004:return
        q=np.int32(np.asarray(p)*[2*self.k,-2*self.k]+[self.w,self.h]+.5)
        a=min(255,round(255*alpha))
        if a==255:cv2.fillPoly(self.im,[q],rgb(c)+(255,));return
        x,y,w,h=cv2.boundingRect(q)
        x0=max(0,x); y0=max(0,y)
        x1=min(x+w,self.w*2); y1=min(y+h,self.h*2)
        if x1<=x0 or y1<=y0:return
        s=self.im[y0:y1,x0:x1]
        m=np.zeros(s.shape[:2],np.uint8)
        cv2.fillPoly(m,[q-(x0,y0)],255)
        m=m>0; d=s[m].astype(np.float32)
        if not len(d):return
        da=d[:,3:4]*(1-a/255)
        d[:,:3]=(d[:,:3]*da+np.array(rgb(c))*a)/(da+a)
        d[:,3:4]=da+a
        s[m]=d.astype(np.uint8)
    def line(self,p,w,c,a=1,skew=0,ruff=.0,bias=0):
        p=np.asarray(p); u=np.linspace(0,1,len(p))
        d=np.gradient(p,axis=0)
        n=np.stack([-d[:,1],d[:,0]],1)/np.maximum(.00001,np.linalg.norm(d,axis=1,keepdims=True))
        thick=(w*.5*np.maximum(0,np.sin(pi*u))**.69*(1+skew*(2*u-1)))[:,None]
        gr=thick*ruff*(np.sin(89*u+3.1)+.58*np.cos(273*u))[:,None]
        p=p+bias*n
        self.poly(np.vstack((p+n*(thick+gr*.24),(p+n*(-thick+gr))[::-1])),c,a)
    def slash(self,p,w,a=1,gold=False,skew=.35,cut=True):
        dark,mid,light,hot=(B,A,O,F) if gold else (K,P,J,W)
        u=np.linspace(0,1,len(p))
        d=np.gradient(p,axis=0)
        n=np.stack([-d[:,1],d[:,0]],1)/np.maximum(.00001,np.linalg.norm(d,axis=1,keepdims=True))
        band=w*np.maximum(0,np.sin(pi*u))[:,None]**.74*(1+skew*(2*u[:,None]-1))
        self.line(p,w*1.43,dark,.88*a,skew,.26)
        self.line(p,w,mid,a,skew,.26)
        self.line(p+band*n*.15,w*.75,light,a,skew,.18)
        self.line(p+band*n*.31,w*.39,hot,a,skew,.2)
        self.line(p-band*n*.14,w*.16,Y if gold else M,.9*a,skew,.16)
        if not cut:return
        for l in range(9):
            start=int(len(p)*self.r.uniform(0,.72)); end=min(len(p),start+int(len(p)*self.r.uniform(.06,.38)))
            if end-start<4:continue
            pp=p[start:end]; b=band[start:end]; nn=n[start:end]
            self.line(pp+nn*b*self.r.uniform(-.75,.15),w*self.r.uniform(.024,.129),[dark,dark,hot,light][l%4],a*.87,.5,.2)
    def glow(self,p,r,c,a): self.aura.append((p,r,c,a))
    def star(self,p,size,a=1,c=F,theta=.0,aspect=.44):
        q=np.array([[1,0],[.11,.105],[0,1],[-.11,.105],[-1,0],[-.11,-.105],[0,-1],[.11,-.105]])
        self.poly(rot(q*[size,size*aspect],theta)+p,c,a)
    def leaf(self,p,s,t,a=1,gold=True):
        q=np.array([[-.55,0],[-.28,.14],[.07,.14],[.56,-.03],[.24,-.07],[-.17,-.13]])
        self.poly(rot(q*s*1.28,t)+p,B if gold else K,a*.95)
        self.poly(rot(q*s,t)+p,O if gold else J,a)
        self.poly(rot(q[[0,1,2,3]]*s,t)+p,F if gold else M,a)
    def output(self,fade):
        body=self.im.astype(np.float32)
        body[:,:,:3]*=body[:,:,3:4]/255
        body=cv2.resize(body,(self.w,self.h),interpolation=cv2.INTER_AREA)
        body[:,:,:3]*=255/np.maximum(1,body[:,:,3:4])
        body[:,:,3]*=clip(fade)
        h,w=self.h//2,self.w//2
        g=np.zeros((h,w,4),np.float32)
        for p,r,c,a in self.aura:
            x,y=p*[self.k/2,-self.k/2]+[w/2,h/2]
            r*=self.k/2
            x0=max(0,int(x-r)); x1=min(w,int(x+r)+1)
            y0=max(0,int(y-r)); y1=min(h,int(y+r)+1)
            if x1<=x0 or y1<=y0:continue
            yy,xx=np.mgrid[y0:y1,x0:x1]
            f=np.maximum(0,1-((xx-x)**2+(yy-y)**2)/(r*r))[:,:,None]**3*a
            tmp=g[y0:y1,x0:x1]
            tmp[:,:,:3]+=f*np.array(rgb(c))
            tmp[:,:,3:4]+=f
        g[:,:,:3]/=np.maximum(.0001,g[:,:,3:4])
        g[:,:,3]=np.minimum(.68,g[:,:,3])*clip(fade)*255
        return tuple(Image.fromarray(np.uint8(np.clip(np.rint(q),0,255))) for q in (body,g))
def mist(b,p,r,c,a,n=18):
    for q in p[::max(1,len(p)//n)]:b.glow(q,r,c,a)
def drift(b,t,r,n,gold=False,phase=0):
    rng=random.Random(113)
    for i in range(n):
        j=clip((t-rng.uniform(-.32,.32))/.76); a=(1-j*j)**.5
        u=rng.random()*T; scale=rng.uniform(.084,.285)
        loc=unit(u+phase+.48*j)*r*(rng.uniform(.58,.94)+.19*j)+pt(.0,-.12*j*j)
        if i%4==1:b.leaf(loc,scale*1.44,u+phase+1+j*5,a,gold or i%5>1)
        else:b.star(loc,scale*(1-j*.66),a,Y if gold or i%2 else M,u+1.6+phase+.5*j,.34)
def blade(b,t,name):
    # 白练从剑格抽出，反手上挑时保留来向
    rev=name=='SwordReturn'
    u=out(clip(t/.64)); k=-1 if rev else 1
    head=1.37+u*.56
    curve=path(pt(-.58,.02),pt(.54,-1.57),pt(1.27,-.56),pt(head,.76))
    if rev:curve=path(pt(-.31,-.42),pt(.44,-1.29),pt(1.58,-.68),pt(head,.96))
    curve[:,1]*=k
    s=int(54*clip((t-.12)/.88)**1.3)
    p=curve[s:int(60+u*21)]
    w=(.31 if rev else .28)*(1-t**1.45)
    mist(b,p,.54,'00eadb',.073*(1-t))
    b.line(p*[.86,.71]+pt(-.04,-.06*k),w*1.54,'1e9b98',.39*(1-t),.5,.24)
    b.slash(p,w,1,False,-.12)
    b.line(p[:-4]*[1,.77]+pt(.03,.10*k),.039,F,.84*(1-t),.25)
    b.line(curve[s:61]*[1.06,1.13],.05,M,.76*(1-t),.3)
    if t<.43:
        q=curve[54]
        b.glow(q,.58,M,.52*(1-t/.43))
        b.star(q,.42*(1-t/.43),1,W,.9*k)
    rng=random.Random(21)
    for i in range(13):
        j=rng.randint(34,65)
        q=curve[j]+unit(.3+k*rng.random()*2)*(.18+t*.67)
        b.star(q,rng.uniform(.045,.16)*(1-.5*t),1-t*.8,Y if i%3==0 else W,k*1.25)
def saber(b,t):
    g=1-t**1.45
    phase=out(t)*2.94
    # 半径 3.35，只收笔不扩圈。外缘首帧完整，重锋沿环赶上短锋
    for j in range(3):
        u=j*T/3+phase*.18
        b.line(arc(3.33,u,u+T/3+.02),.108*g,B,.9*g)
        b.line(arc(3.33,u,u+T/3+.02),.053*g,F,.97*g)
    for i in range(2):
        end=phase+pi*i+.17
        start=end-(3.37 if i==0 else 2.76)*(1-.62*t*t)
        rr=3.03 if i==0 else 3.12
        w=(.53 if i==0 else .34)*g
        p=arc(rr,end,start)
        mist(b,p,.80,'ff9718',.185*g)
        b.line(arc(rr-.34,end-.15,start),w*1.88,A,.39*g,-.45,.18)
        b.slash(p,w,.98,True,-.29)
        b.line(arc(rr-.59,end-.28,start+.66),w*.14,Y,g,-.43,.11)
        b.line(arc(rr-.74,end-.45,start+.44),w*.087,O,g,-.3,.16)
        for j in range(8):
            a=end-.08-j*.37
            p=arc(rr-.25-j%4*.13,a,a-.32)
            b.line(p,w*.16,F if j%2 else B,g*.86,-.45,.17)
        if t<.56:b.star(unit(end-.45)*rr,.43*g,1,F,end+1.52)
    drift(b,t,3.02,36,True,phase*.65)
def switch(b,t):
    for j in [0,1]:
        k=1-2*j
        p=path(pt(-.89,.51*k),pt(-.34,.56*k),pt(.12,-.39*k),pt(1.0,-.30*k))
        p=p[int(37*t):int(65+15*out(t))]
        b.slash(p,.14*(1-t**1.6),1,j==1,.25)
        mist(b,p,.35,O if j else M,.06)
    b.star(pt(.01,0),.45*(1-t),1,F,.05,.82)
    b.glow(pt(0,0),.76,Y,.64*(1-t))

def air(b,t,name):
    adv=out(t); g=1-t*t
    if name=='Trail':
        # 落笔留在起点，线头止于人物后背
        for i,y in enumerate([.0,.26,-.2,.49,-.48]):
            s=.53 if i==1 else .06
            p=path(pt(-1.96+s,y*.4),pt(-1.28,y+.32),pt(.11,y-.34),pt(1.86-i*.16,y*.44))
            p=p[int(40*t**1.2):int(78-11*t)]
            if i==0:
                b.slash(p,.2*g,.9*g)
                mist(b,p,.39,'00dad9',.126*g)
            else:b.line(p,(.08 if i==2 else .047)*g,F if i==1 else M,.78*g,.46,.19)
        for i in range(12):
            pos=pt(b.r.uniform(-1.63,1.48)+.25*t,b.r.uniform(-.49,.49)*(.68+t*.76))
            b.leaf(pos,.16*g,.4-t*2,.85*g,i%3==0)
    if name=='Turn':
        p=path(pt(-.59,1.55),pt(-1.74,-.94),pt(-.94,-1.45),pt(1.85,.42))
        p=p[int(46*t):int(60+20*adv)]
        mist(b,p,.58,'69ffcb',.13*g)
        b.slash(p,.32*g,g,False,-.08)
        b.line(p*[.75,.77]+pt(.18,.1),.073*g,F,g,.55)
        b.line(p*[1.08,1.21]+pt(.06,-.09),.056*g,J,g,.15)
        b.star(pt(-.9,-.19),.49*(1-t),1,F,-.31)
        for i in range(10):
            u=1+i*.37
            b.leaf(pt(-.83,-.28)+unit(u)*(.16+adv*b.r.uniform(.31,.92)),b.r.uniform(.09,.27)*g,u-adv*2,g,i%3==0)
    if name in ('Leap','Land'):
        for i in range(3):
            a=2.15*i+adv*.3
            r=(.44+adv*.82 if name=='Land' else .37+adv*.48)
            p=arc(r,a,a+1.95-.36*t)
            b.line(p,.146*g,K,.8*g,.3,.24)
            b.line(p,.088*g,M,.93*g,.36)
            mist(b,p,.48,J,.09*g)
            b.line(arc(.75*r,a+.52,a+1.99),.031,F,g)
        if name=='Leap':
            for i,y in enumerate((-.75,.61,.15)):
                p=path(pt(.36,0),pt(-.7,y*.18),pt(-.65,y),pt(-1.34-.45*adv,y))
                b.slash(p[0+int(47*t):],.18*g,.9*g,i==2,-.21)
        for i in range(18):
            u=b.r.uniform(2.15,4.15) if name=='Leap' else i*T/18
            s=unit(u)*(.4+adv*b.r.uniform(.42,1.26))
            if i%3==0:b.leaf(s,.3*g,u+t*3,g,i%2==0)
            else:b.star(s,.165*g,g,W,u,.32)
def marker(b,t,name):
    if name=='Thread':
        # 敌招来源至锁定点。局部 +X 一单位，随两点间距伸缩
        for i in range(3):
            u=(i+t)/3
            spot=pt((u-.5)*.91,0)
            q=np.array([[.038,0],[-.042,.095],[-.014,0],[-.042,-.095]])
            b.poly(q*1.52+spot,D,.93)
            b.poly(q+spot,R,1)
            b.glow(spot,.105,R,.46)
        b.line(np.linspace(pt(-.5,0),pt(.5,0),37),.037,Y,.84)
        return
    if name=='Threat':
        v=(1-cos(t*T))*.5
        p=pt(0,-.058*v)
        # 漆红倒悬的令签，朝下咬合，预警角色归属
        q=np.array([[0,-.28],[-.23,.015],[-.25,.24],[0,.11],[.25,.24],[.23,.015]])
        b.poly(p+q*1.21,D)
        b.poly(p+q,R)
        b.poly(p+q*.66+pt(0,-.025),B)
        b.poly(p+[[0,.16],[.066,.06],[0,-.105],[-.066,.06]],F)
        b.glow(p,.5,R,.39+.22*v)
        return
    if name=='Landing':
        pulse=.5-.5*cos(T*t)
        for j in range(2):
            a=pi*j
            for w,c in ((.132,K),(.063,W)):
                b.line(arc(.52,a+.26,a+pi-.26),w,c)
            b.line(arc(.65+.064*pulse,a+.68,a+pi-.66),.057,M,.86,.4)
            b.glow(unit(a)*.48,.45,J,.48)
            # 两片玉柳夹住空心菱
            p=pt(.55-.11*pulse,0)
            q=np.array([[0,.235],[-.22,0],[.04,-.22],[-.04,0]])
            b.poly(rot(q*1.44+p,a),D)
            b.poly(rot(q+p,a),M)
        q=np.array([[0,.23],[-.15,0],[0,-.23],[.15,0]])
        b.poly(q*1.24,D);b.poly(q,F);b.poly(q*.53,K);b.glow(pt(0,0),.51,M,.54)
        return
    # 画的是 mark 的边界，收紧内纹，绝不缩小有效外沿。
    elite=name=='BossWarning'; m=6 if elite else 4
    for j in range(m):
        a=T*j/m+pi*.25; z=T/m
        p=arc(1,a+.038,a+z-.038)
        q=arc(.89,a+z-.034,a+.034)
        b.poly(np.vstack((p,q)),D,.95)
        b.poly(np.vstack((arc(.984,a+.04,a+z-.04),arc(.918,a+z-.04,a+.04))),R)
        b.line(arc(.961,a+.12,a+z-.09),.04,F,.78+.22*t,-.34)
        b.poly(np.vstack((arc(.89,a+.04,a+z-.04),arc(.66,a+z-.07,a+.07))),V,.21+.08*t)
        b.line(arc(.81,a+.06,a+.23+(z-.3)*t),.034,Y,.75+.25*t,.31)
        mist(b,p,.27,R,.066+.061*t,14)
        # inward teeth with dark keyline
        v=.64+.13*(1-t)
        q=np.array([[.99,.113],[v,0],[.99,-.113],[.918,0]])
        b.poly(rot((q-[.89,0])*1.32+[.89,0],a),D)
        b.poly(rot(q,a),R)
        b.poly(rot([[.96,.067],[v+.022,0],[.96,-.067],[.916,0]],a),F)
        if elite:
            for s in [-1,1]:
                b.poly(rot(np.array([[.9,.13],[.73,.13],[.86,.225]])*[1,s],a),D)
                b.poly(rot(np.array([[.88,.143],[.75,.143],[.86,.2]])*[1,s],a),Y)
        b.glow(unit(a)*.86,.25,'ff350d',.31+.26*t)
def impact(b,t,name):
    small=name=='Touch'; broken=name=='Break'
    g=1-t*t; s=out(t)
    col=O if small else R if not broken else Y
    b.glow(pt(0,0),(.54 if small else 1.1)*(1-.26*t),col,.67*(1-t))
    # 普通点触不画飞断或环。破势只有两半炸开的墨玉。
    if broken:
        for j in range(2):
            a=.53+pi*j
            v=unit(a)*(.125+.57*s)
            p=arc(.47+.14*s,a-1.24,a+1.18,1.24,70,v)
            b.line(p,.28*g,D,.99,.2,.32)
            b.line(p,.18*g,O,.96,.23,.26)
            b.line(p,.073*g,F,1,.31)
            for k in (-1,1):
                q=p[0] if k==-1 else p[-1]
                b.star(q,.21*g,g,M,a-.2)
        for j in range(13):
            a=j*2.41
            r=.34+s*b.r.uniform(.45,1.39)
            p=unit(a)*r+pt(0,-.25*t*t)
            size=b.r.uniform(.13,.49)*g
            q=np.array([[-.56,0],[-.34,.34],[.59,.02],[.04,-.21]])*size
            v=rot(q,a+t*2.4)
            b.poly(p+v*1.36,D)
            b.poly(p+v,M if j%2 else O)
            b.poly(p+v[[0,1,2]],F)
    length=.6 if small else 1.34 if broken else .94
    theta=.51 if small else 2.12 if broken else -.65
    for i in range(6 if small else 11):
        a=theta+b.r.uniform(-1.28,1.28)+pi*(i%2)
        e=unit(a); v=e*length*b.r.uniform(.31,.78)
        p=np.linspace(v*(.16+1.06*s),v*(.7+s*.73),21)
        b.line(p,.055*g if small else .081*g,col,.99,-.61)
        b.line(p,.024*g,F,.98,-.47)
        b.glow(p[-1],length*.18,col,.48*g)
    if t<.62:
        l=length*(1-(t/.62)**1.2)
        p=pt(0,0)
        b.star(p,l*1.14,1,B,theta,.54)
        b.star(p,l,1,col,theta,.49)
        b.star(p,l*.66,1,F,theta,.42)
        b.star(p,l*.42,1,W,-.19+theta,.39)
def palm(b,t):
    for i in range(5):
        a=T*i/5+.24*t
        p=arc(.86+.13*out(t),a,a+1.18)
        b.line(p,.139*(1-t),B,.85,.22,.4)
        b.line(p,.079*(1-t),'ff9065',1-t,.4,.25)
        q=arc(.62+.14*t,a+.21,a+1.13)
        b.line(q,.056,'ffbf78',1-t,.4)
        mist(b,p,.28,'ff4616',.095*(1-t))
        for j in range(3):
            u=a+j*.29
            b.line(np.linspace(unit(u)*(.34+.52*t),unit(u+.18)*.98,25),.044,'ff834f',.7*(1-t),.65)

def gale(b,t,name):
    pull=name=='Gather'; strong=name=='Huifeng'; k=1-t**2
    rng=random.Random(44)
    progress=out(t)
    n=2 if pull or not strong else 3
    # 小满从外往里绞。大招改为展开的反螺旋，有重笔的白浪，松散的柳叶
    radius=3.31 if pull else 5.03 if strong else 4.09
    rr=radius*(1-.79*t if pull else .64+.36*progress)
    phase=(2.42 if pull else 3.23)*progress
    for j in range(n):
        a=T*j/n+phase
        u=np.linspace(0,1,139)
        w=a+u*(3.7 if pull else 2.98 if strong else 3.43)
        r=rr*((1-.78*u) if pull else (.27+.71*u))
        p=np.stack([r*np.cos(w),r*np.sin(w)],1)
        p=p[int(60*t*t):]
        width=(.218 if pull else .52 if strong else .38)*k
        gold=not pull and (j==2 or not strong and j==1)
        b.line(p*[.9,.88],width*1.94,A if gold else P,(.24 if pull else .53)*k,.4,.15)
        mist(b,p,.6 if pull else 1.03,O if gold else '17eeca',.074 if pull else .18*k)
        b.slash(p,width,.84 if pull else 1,gold,-.22 if pull else .22)
        b.line(p[15:]*.76,.064*k,Y if gold else M,.78*k,.43,.15)
        b.line(p[3:-13]*1.14,.051*k,F,.82*k,.61,.15)
        for h in range(9):
            ii=rng.randint(6,len(p)-18)
            pos=p[ii]*(1+rng.uniform(-.24,.09))
            ang=atan2(*(p[ii+1]-p[ii])[::-1])
            b.leaf(pos,rng.uniform(.18,.43)*k,ang+.36*sin(t*T+h),.89*k,h%3==1 or gold)
        if strong:
            # 旋尖向外挑起的碎浪
            for h in range(9):
                ii=len(p)-6-h*3
                ang=atan2(*(p[ii+1]-p[ii])[::-1])
                q=p[ii]
                d=rng.uniform(.31,.69)*k
                q1=q+unit(ang-.97)*d
                q2=q1+unit(ang-.43)*d*.89
                b.line(path(q,q1,q2,q2+unit(ang+.26)*d*.24,23),.1*k,F if h%3 else M,.92*k,-.56,.32)
    if name=='Reed':
        p=path(pt(-3.75,-.82),pt(-1.5,-.24),pt(.08,.15),pt(3.47,1.77))
        for j in range(6):
            start=p[7+j*12]
            sign=1 if j%2 else -1
            q=path(start,start+pt(.81,sign*.62),start+pt(1.25,sign*.71),start+pt(1.43,sign*.78+.47))
            b.line(q,.207*k,K,.89*k,-.31)
            b.line(q,.12*k,M if sign>0 else Y,k,-.31)
        b.line(p,.105*k,F,k,-.28)
        b.line(p+[0,-.13],.061*k,J,k,.18)
    if not pull:
        for j in range(2):
            a=j*pi+phase*1.13
            p=arc(rr*.97,a,a+2.56)
            b.line(p,.22*k,K,.62*k,.61,.46)
            b.line(p,.104*k,M if strong else F,.92*k,.47,.24)
        drift(b,t,rr,34 if strong else 21,False,phase*.68)
    else:
        for j in range(3):
            a=j*T/3+t*2.3
            p=arc(.45+.16*sin(t*pi),a,a+1.86)
            b.line(p,.15,K,.89*k)
            b.line(p,.077,W,.97*k)
            b.glow(p[71],.46,M,.55*k)
        drift(b,t,rr*.84,12,False,phase*.72)

def swallow(b,x,y,size,wing,alpha):
    # 燕翅掠过月牙，保留剪尾、喉斑、翼指三层手绘轮廓
    p=pt(x,y)
    def pts(v):
        q=np.array(v,dtype=float)
        q[:,1]*=1+wing*np.maximum(0,q[:,1])
        return rot(q*size,.13)+p
    body=[[.87,.08],[.65,.04],[.49,-.087],[.28,-.13],[-.08,-.11],[-.36,-.044],[-.73,-.24],[-1.23,-.37],[-.83,-.12],[-.61,.025],[-.85,.085],[-1.29,.13],[-.95,.205],[-.58,.189],[-.28,.107],[-.01,.13],[.39,.174],[.55,.22],[.68,.16],[.707,.111]]
    wing1=[[.27,.07],[.198,.39],[-.04,.658],[-.4,.796],[-.83,.828],[-1.13,.81],[-.83,.745],[-.55,.64],[-.81,.662],[-.478,.50],[-.69,.531],[-.316,.34],[-.53,.347],[-.263,.17],[-.31,.072],[-.13,.039]]
    wing2=[[.12,.075],[.31,-.182],[.38,-.41],[.26,-.62],[-.13,-.765],[-.61,-.82],[-.27,-.71],[-.53,-.722],[-.17,-.58],[-.36,-.58],[-.115,-.46],[-.26,-.457],[-.027,-.31],[-.183,-.264],[-.21,-.12],[-.21,.063]]
    for shape in (wing2,wing1,body):
        q=pts(shape)
        b.poly(q+pt(0,.041*size),F,alpha)
        b.poly(q,D,alpha)
    b.poly(pts([[.22,.13],[.063,.372],[-.37,.63],[-.14,.41],[-.48,.51],[-.11,.27]]),P,alpha)
    b.poly(pts([[.41,.041],[.28,-.064],[-.204,-.026],[.1,.036]]),W,alpha)
    b.poly(pts([[.61,-.002],[.51,-.05],[.41,.018],[.55,.082]]),O,alpha)
    b.star(pts([[.564,.132]])[0],size*.037,alpha,F)
def coda(b,t):
    u=out(t); g=1-t*t
    p=path(pt(-2.94,-.61),pt(-.43,-.44),pt(.04,1.04),pt(2.83,.91),160)
    j=int(92*t**1.7); p=p[j:int(130+29*u)]
    b.line(p,.47*g,D,.81*g,.03,.21)
    b.line(p,.31*g,P,.82*g,.22,.34)
    b.line(p,.092*g,M,.97*g,.11,.28)
    b.line(p[12:]*[1,1.23],.043*g,Y,.99*g,.19,.13)
    for h in range(27):
        q=p[b.r.randrange(len(p))]+pt(-.1,b.r.uniform(-.33,.37))*(1+u)
        b.star(q,b.r.uniform(.04,.19)*g,g,[D,Y,J][h%3],.26,.47)
    ctr=pt(.85+.52*u,.64+.17*u)
    b.glow(ctr,1.12,Y,.58*g)
    for j in range(2):
        a=-.69+j*.45+t*.83
        q=arc(.65+j*.12,a,a+(4.61-j*1.66)*(1-.38*t),1,113,ctr)
        b.line(q,(.128-j*.078)*g,F,g,.59,.22)
    swallow(b,.79+1.31*(.68*u+.32*t),.68+t*.27,.90,.296-.76*t,g)
    for j in range(5):
        b.leaf(pt(-1.99+j*.47+.54*u,-.29+j*.17+sin(t*4+j)*.36),.3*g,j-.72+t*4,g,j%2==0)
# format name, duration, n, canvas pixels, PPU, layer, event. Atlas ordering top-left.
records=[
 ('Sword',.21,7,248,160,44,44,'plane'),('SwordReturn',.21,7,248,160,44,44,'plane'),
 ('Saber',.33,10,320,320,39,14,'plane'),('Switch',.16,5,144,108,56,45,'plane'),
 ('Leap',.25,8,192,156,38,9,'plane'),('Turn',.24,8,200,176,43,12,'plane'),
 ('Trail',.23,7,220,104,46,8,'trail'),('Land',.28,9,168,168,38,9,'plane'),
 ('Landing',.8,12,136,136,64,48,'loop'),
 ('Gather',.6,15,288,288,33,7,'plane'),('Reed',.58,16,320,320,28,11,'plane'),
 ('Huifeng',.58,16,384,384,28,11,'plane'),('Coda',.38,11,304,176,44,16,'face'),
 ('Touch',.12,4,112,112,53,46,'face'),('Break',.32,10,232,232,65,47,'face'),
 ('Hurt',.22,7,176,176,48,46,'face'),
 ('Warning',1,15,160,160,60,38,'hold'),('BossWarning',1,15,208,208,80,38,'hold'),
 ('Thread',.6,9,152,52,130,36,'linkLoop'),('Threat',1,12,76,76,60,50,'faceLoop'),('Palm',.27,8,164,164,59,10,'plane')]
def make(rec,i):
    name,sec,N,w,h,k,order,kind=rec
    t=i/(N-1 if kind=='hold' else N)
    plate=Plate(w,h,46 if name=='Break' else k,71)
    if name.startswith('Sword'):blade(plate,t,name)
    elif name=='Saber':saber(plate,t)
    elif name=='Switch':switch(plate,t)
    elif name in ('Turn','Trail','Leap','Land'):air(plate,t,name)
    elif name in ('Landing','Warning','BossWarning','Threat','Thread'):marker(plate,t,name)
    elif name in ('Touch','Break','Hurt'):impact(plate,t,name)
    elif name=='Palm':palm(plate,t)
    elif name=='Coda':coda(plate,t)
    else:gale(plate,t,name)
    fade=1 if kind.lower().endswith('loop') or kind=='hold' else clip((1-t)/.31)
    return plate.output(fade)
def build(to):
    folder=Path(to);folder.mkdir(exist_ok=True,parents=True)
    items=[]
    for rec in records:
        name,sec,N,w,h,k,order,kind=rec
        frames=[make(rec,i) for i in range(N)]
        cols=math.ceil(math.sqrt(N*h/w));rows=math.ceil(N/cols)
        item=dict(name=name,duration=sec,count=N,width=w,height=h,ppu=k,order=order,kind=kind,cols=cols)
        items.append(item)
        for which,key in enumerate(('Ink','Light')):
            dw=w//(1+which); dh=h//(1+which)
            atlas=Image.new('RGBA',(cols*(dw+4),rows*(dh+4)))
            for i,frame in enumerate(frames):
                tile=frame[which]; x=i%cols*(dw+4)+2;y=i//cols*(dh+4)+2
                atlas.paste(tile,(x,y))
                a=np.array(tile)[:,:,3]
                edge=max(int(np.max(a[[0,-1]])),int(np.max(a[:,[0,-1]])))
                if edge>12:print('EDGE',name,key,i,edge)
                if a.max()<=2:print('EMPTY',name,key,i,a.max())
            atlas.save(folder/(name+'_'+key+'.png'),compress_level=6)
    (folder.parent/'Index.json').write_text(json.dumps(dict(items=items),indent=2),encoding='utf-8')
if __name__=='__main__':build(sys.argv[1])


