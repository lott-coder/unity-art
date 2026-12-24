"""Ink Arc • offline artwork and timing. No image generation in the player."""
from pathlib import Path
from math import sin,cos,tau,pi,exp,hypot,atan2,radians
import csv, random, sys, io
import skia as sk
import resvg_py
import numpy as np
from scipy.interpolate import PchipInterpolator
from PIL import Image, ImageFont, ImageDraw
SRC=Path(__file__).resolve().parent
DEST=SRC.parent/'透明帧'
W,H=960,1080
N=120
def sat(x):return min(1,max(0,x))
def ease(x):x=sat(x);return x*x*(3-2*x)
def bell(x):return sin(pi*sat(x))
def lerp(a,b,t):return a+(b-a)*t
def mix(p,q,t):return (lerp(p[0],q[0],t),lerp(p[1],q[1],t))
def C(hex,a=1):return round(255*sat(a))<<24|int(hex,16)
def paint(c,a=1):
    p=sk.Paint(AntiAlias=True)
    if type(c)==str:p.setColor(C(c,a))
    else:p.setShader(c);p.setAlphaf(sat(a))
    return p
def grad(start,end,colors):
    return sk.GradientShader.MakeLinear([start,end],[C(i) if type(i)==str else C(*i) for i in colors])
def canvas(w=W,h=H):
    s=sk.Surface(w,h);s.getCanvas().clear(0);return s,s.getCanvas()
def image(s):return Image.fromarray(s.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType))
def poly(c,pts,col,alpha=1):
    if alpha<=0:return
    path=sk.Path();path.addPoly(pts,True);c.drawPath(path,paint(col,alpha))
def halo(c,x,y,rx,ry,col,alpha):
    if alpha<=.001 or min(rx,ry)<=.01:return
    c.save();c.translate(x,y);c.scale(rx,ry)
    c.drawCircle(0,0,1,paint(sk.GradientShader.MakeRadial((0,0),1,[C(col,a*alpha) for a in (1,.58,.25,.07,0)],[0,.2,.45,.7,1])))
    c.restore()
def star(c,x,y,r,ratio,angle,col,a=1):
    if r<.1:return
    c.save();c.translate(x,y);c.rotate(angle);c.scale(r,r*ratio)
    poly(c,[(1,0),(.105,.08),(0,.95),(-.105,.08),(-1,0),(-.11,-.08),(0,-1),(.1,-.08)],col,a);c.restore()
def leaf(c,x,y,L,w,a,col,alpha):
    X,Y=cos(a),sin(a);u,v=L*X,L*Y
    poly(c,[(x+u*.55,y+v*.55),(x+u*.19-w*Y,y+v*.19+w*X),(x-u*.55,y-v*.55),(x+u*.1+w*Y,y+v*.1-w*X)],col,alpha)
def sweep(c,fun,wid,col,alpha=1,n=72):
    if alpha<=0:return
    a=[];b=[];old=fun(-1/n);p=fun(0)
    for i in range(n+1):
        t=i/n;q=fun(t+1/n);vx,vy=q[0]-old[0],q[1]-old[1]
        f=wid(t)/max(.0001,hypot(vx,vy))*.5
        a.append((p[0]+vy*f,p[1]-vx*f));b.append((p[0]-vy*f,p[1]+vx*f))
        old,p=p,q
    poly(c,a+b[::-1],col,alpha)
def track(keys):
    it=PchipInterpolator(*zip(*keys))
    return lambda t:float(it(t))
# Pixel-space motion keys, clockwise in Y down, frame 0 at 60 fps.
angle=track([(0,-37),(6,-40),(17,-109),(19,-106),(22,-86),(25,-42),(29,18),(32,46),(34,54),(41,58),(54,31),(61,41),(67,67),(69,64),(73,33),(78,-45),(81,-80),(84,-96),(89,-101),(108,-34),(120,-37)])
gx=track([(0,394),(17,336),(19,341),(26,417),(32,448),(44,428),(57,355),(68,370),(76,440),(81,438),(89,390),(105,373),(120,394)])
gy=track([(0,604),(17,544),(20,528),(24,507),(29,545),(35,607),(45,622),(60,626),(68,618),(74,570),(81,538),(88,574),(104,623),(120,604)])
fx=track([(0,370),(6,350),(16,266),(19,290),(23,434),(27,632),(29,668),(32,668),(39,572),(54,355),(65,276),(69,302),(73,472),(78,674),(80,678),(85,631),(104,344),(120,370)])
fy=track([(0,580),(16,610),(23,569),(29,521),(33,523),(53,610),(66,660),(71,613),(78,484),(82,473),(89,501),(107,596),(120,580)])
fa=track([(0,-6),(17,-1),(23,-7),(28,-9),(34,-8),(50,-4),(66,4),(71,-9),(78,-16),(83,-16),(105,-4),(120,-6)])
def world(x,y,a,u,v):
    d=radians(a)
    return (x+cos(d)*u-sin(d)*v,y+sin(d)*u+cos(d)*v)
def edge(t,f=1):
    return world(gx(t),gy(t),angle(t),55+283*f,-24*f)
def pose(t):return fx(t),fy(t),fa(t),gx(t),gy(t),angle(t),*edge(t,0),*edge(t)
def blade(t,baseline=False):
    s,c=canvas()
    first=19 if t<60 else 69
    if t<=first or t>=first+29:return image(s)
    flip=1 if first==19 else -1
    end=first+15;now=min(t,end);age=t-now
    k=ease((t-first)/3)*(1-ease((age-1)/10))
    prev=max(first,t-12)
    # Sample corresponding blade points once per subframe, then use the
    # same time parameter on both sides of each cel-brush ribbon.
    samples=[]
    if prev<now:
        lag=1 if baseline else 0
        for i in range(181):
            at=lerp(prev,now,i/180)-lag
            samples.append((edge(at,0),edge(at),at+lag))
    def pair(u):
        q=sat(u)*180;i=min(179,int(q));a,b,h=samples[i];d,e,j=samples[i+1]
        return mix(a,d,q-i),mix(b,e,q-i),lerp(h,j,q-i)
    def sl(u,f):
        a,b,_=pair(u);return mix(a,b,f)
    def brush(start,stop,outer,width,col,op,shape=.7):
        if stop<=start:return
        pts=[];pts2=[]
        for i in range(95):
            u=i/94;z=lerp(start,stop,u)
            a,b,h=pair(z)
            lead=(1-ease((t-h)/12))*(.025+.975*ease(z/.63))
            val=width(u) if callable(width) else width
            fac=outer(u) if callable(outer) else outer
            drift=.04*(1-lead)**2
            w=val*lead**shape*(1-ease(age/6)*ease((z-.8)/.2))
            pts.append(mix(a,b,fac-drift));pts2.append(mix(a,b,fac-drift-w))
        poly(c,pts+pts2[::-1],col,k*op)
    if samples and k:
        for i in range(1,15):
            u=i/14;x,y=sl(u,.87)
            halo(c,x,y,184,184,'0579ff',k*u*.205)
        firstp,lastp=sl(0,.9),sl(1,.93)
        def gradB(cs):return grad(firstp,lastp,cs)
        torn=lambda z:1-.14*max(0,sin(z*21+.3))**6-.08*sin(8*z)
        brush(0,1,1,lambda z:1.02*torn(z),gradB([('3423aa',0),'3435bb','008ef6','05d1fb']),.28)
        brush(.02,1,.998,lambda z:.87*torn(z),gradB([('3737c5',.3),'0656dc','1284ee','05b3da']),.52)
        brush(.065,1,.996,lambda z:.49+.055*sin(z*16)+.16*z,gradB([('218bff',.4),'0099f3','00e2ed','5bfff7']),.78,.49)
        brush(.02,1,1,lambda z:.26+.11*z+.021*sin(z*15),gradB([('00a6ff',.25),'0ffcff','6cfff6','e7ffff']),.96,.6)
        brush(.016,1,1,lambda z:.053+.132*z,gradB([('55fcff',.2),'b3fff8','ffffff']),1,.45)
        # tapered striations and angular negatives, distinct from the continuous edge
        for a,b,r,w,dr,col,op in [
            (.08,.82,.77,.18,-.16,'0b47be',.75),(.27,.95,.60,.12,-.24,'05269b',.71),
            (.15,.71,.855,.047,-.09,'325fe0',.66),(.28,.63,.85,.034,-.033,'18a3fa',1),
            (.39,.89,.86,.09,-.14,'e3ffff',.86),(.21,.93,.975,.022,-.07,'ffffff',1),
            (.14,.73,.947,.051,-.11,'57fff7',.96),(.17,.87,.62,.027,-.34,'21f5ff',1),
            (.28,.79,.5,.065,-.32,'02bdec',.96),(.44,.93,.633,.065,-.32,'68ffff',.85),
            (.41,.94,.394,.035,-.32,'008df0',1),(.23,.56,.79,.026,-.085,'18e4ff',.96)]:
            brush(a,b,lambda z:r+dr*z,lambda z:w*bell(z)**.8,col,op,.42)
        # glancing narrow satellites stay clear of the tip
        for a,b,r,w,co in [(.0,.84,1.046,.011,'54efff'),(.34,.97,1.026,.014,'d3ffff'),(.19,.59,1.099,.006,'2fceff'),(.56,.88,1.055,.005,'afffff'),(.31,.8,.33,.015,'42ccff')]:
            brush(a,b,r,lambda z:w*bell(z)**.68,co,.98,.28)
        # Small chipped streaks fly away from worn edges
        rng=random.Random(678+first)
        for i in range(44):
            u=rng.uniform(.025,.93);r=rng.choice([rng.uniform(.47,.84),rng.uniform(1.02,1.15)])
            x,y=sl(u,r-.045*(1-u)**2)
            dx,dy=sl(u+.01,r)
            length=rng.uniform(3,38)*(u+.18)
            leaf(c,x,y,length,rng.uniform(.5,2.6),atan2(dy-y,dx-x),rng.choice(['6dffff','269aff','d4ffff']),k*(.34+u*.76))
        if not age:
            q=sl(1,1);b=sl(1,.17)
            sweep(c,lambda z:mix(b,q,z),lambda z:32*bell(z)**.65,'9cfff2',.54*k,20)
    # Detach after emission. Never pull these fragments back with the hilt.
    rng=random.Random(981+first)
    for i in range(68):
        born=first+rng.uniform(1,14.2);life=rng.uniform(4,13)
        r=rng.uniform(.84,1.068);v=rng.uniform(2,19);l=rng.uniform(.52,1.6);p=(t-born)/life
        if not 0<p<1:continue
        x,y=edge(born,r);d=radians(angle(born)+flip*64-5)
        x+=cos(d)*v*life*p;y+=sin(d)*v*life*p+21*p*p
        a=bell(p)**.59
        if i%6==0:star(c,x,y,10*a*l,.6,angle(born),'cbfffe',a)
        else:leaf(c,x,y,(5+v*1.22)*l*a,2.3*a*l,d,'81ffff' if i%2 else '04a7ff',a)
        if i%3==0:halo(c,x,y,18*a,18*a,'50ecff',a*.69)
    return image(s)
def gleam():
    s,c=canvas(180,180)
    halo(c,90,90,88,88,'22dfff',.59);halo(c,90,90,48,48,'57ffff',.86)
    star(c,90,90,37,.65,42,'5cfff9');star(c,90,90,66,.57,-4,'d0ffff')
    star(c,90,90,52,.5,-4,'ffffff');c.drawCircle(90,90,6,paint('ffffff'))
    return image(s)
def shine(t):
    p=t-(19 if t<60 else 69)
    return (0 if not 0<p<=15 else .43+.57*bell(p/16)**.72)

def punch(t,front):
    s,c=canvas()
    n=0 if t<60 else 1
    f=t-50*n
    if f<17 or f>50:return image(s)
    push=ease((f-17)/9);fade=1-ease((f-30)/12)
    on=push*fade;burst=sat((f-26)/18)
    a=fa(min(t,50*n+29))
    c.save();c.translate(fx(min(t,50*n+29)),fy(min(t,50*n+29)));c.rotate(a)
    v=f-28
    # pressure wave crosses the knuckles, breaks up and runs free
    head=-93+ease((f-17)/11)*148+max(v,0)*8.5
    rad=56+108*push+69*(1-(1-burst)**2)
    if not front:
        halo(c,head-170,0,540,rad*2.38,'db3314',on*.68)
        halo(c,head-47,0,295,rad*1.91,'ff711b',on*.74)
        halo(c,head-4,0,188,rad*1.34,'ffaf23',on*.79)
    # Flank vanes roll around the arm. Moving the crossing later exposes the cuff.
    def vane(A,B,C0,D,w,col,op,skew=.5):
        def pt(z):
            x=1-z
            return tuple(x**3*A[j]+3*x*x*z*B[j]+3*x*z*z*C0[j]+z**3*D[j] for j in (0,1))
        sweep(c,pt,lambda z:w*bell(z)**.83*(1+skew*(2*z-1))*(1-ease((f-30)/11)*(.5+.48*sin(24*z+w))),col,op)
    x=head;y=rad
    slip=8*v+max(0,v-2)**2*1.65
    if not front:
        for side in (-1,1):
            h=side*y*(1 if side==-1 else .88)
            off=1 if side==1 else 0
            ramp=grad((-740,0),(head,0),[('c83215',0),'ff4c1e','ff9e21','ffd361'])
            vane((x-853+slip,1.46*h),(x-500,.25*h),(x-118,1.88*h),(x+15,.12*h),68,ramp,on*.53)
            vane((x-712+slip,h*1.26),(x-462,.32*h),(x-192,h*1.7),(x-17,.3*h),32,'ffb928',on*.65)
            vane((x-734+slip,h*.44),(x-465,1.42*h),(x-201,.05*h),(x-39,.69*h),53,ramp,on*.63)
            vane((x-822+slip,h*1.28),(x-449,.19*h),(x-225,1.61*h),(x-70,.75*h),19,'fff3af',on)
            vane((x-603+slip,h*1.19),(x-410,.88*h),(x-218,1.8*h),(x-27,-.19*h),14,'ffd765',on)
            vane((x-685+slip,h*1.52),(x-411,.47*h),(x-224,1.56*h),(x-144,1.04*h),5,'fffacc',on)
            vane((x-381+slip,h*.9),(x-196,h*1.49),(x-74,.85*h),(x+21,h*.07),24,'ffffde',on)
            vane((x-493+slip,1.7*h),(x-420,.9*h),(x-246,1.36*h),(x-130,1.05*h),6,'ffd359',on)
        # outer shell of the pressure wave
    def roll(X,R,phase,amount):
        if amount<=0:return
        def arc(lo,hi,u,w,col,op,tip=.68):
            def P(z):
                theta=lerp(lo,hi,z)+phase
                r=1+.032*sin(3*theta+phase*3)+.027*sin(7*theta+v*.09)
                return (X+R*(.39*cos(theta)*r+u*cos(theta)-.10*sin(theta)), R*((1+u)*sin(theta)*r))
            rupture=ease((f-29)/9)
            sweep(c,P,lambda z:w*bell(z)**tip*(.68+.53*z)*max(0,1-rupture*(1.12+.78*sin(27*z+u*40)+.53*cos(9*z))),col,amount*op,126)
        if not front:
            arc(-2.96,2.83,0,49,'ff5514',.75)
            arc(-2.7,2.69,.018,46,'ff9b10',.92)
            arc(-2.15,2.54,.025,28,'ffda50',1)
            arc(-1.94,2.44,.047,22,'fffbd6',1)
            arc(-1.43,1.89,-.011,10,'fffef0',1)
            arc(-2.04,.86,.116,6,'fff7af',1)
            arc(-.85,1.87,.18,3,'ffdc61',.92)
            arc(-2.32,-.36,.195,3,'fff397',.82)
        else:
            arc(1.34,3.07,.028,22,'ff9e1b',.9)
            arc(1.33,2.91,.02,13,'fff9ae',1)
            arc(1.72,2.84,.086,3,'fffadb',.98)
            arc(3.34,4.85,.05,10,'ffd33c',.88)
            arc(3.5,5.02,.035,5,'ffffc9',1)
    roll(x-40,y,.2*sin(v*.15)+.13,on)
    if front:
        glide=(f-26)*.049
        for j in (1,-1):
            h=j*y*(1 if j==-1 else .88)
            branch=glide*j
            xa=x-82+slip*.4
            # foreground broad cutting strokes with a translucent outside
            path=[(xa-706+slip,h*(-.78+branch)),(xa-216,h*(.21+branch)),(xa-196,h*(1.27+branch)),(xa+26,h*.41)]
            if j==-1:path=[(xa-572+slip,h*(.21+branch)),(xa-215,h*(.82+branch)),(xa-148,h*1.33),(xa+35,h*.32)]
            vane(*path,41,'eb4d19',on*.56)
            vane(*path,25,grad((-620,0),(x-40,0),[('ff7812',0),'ff9a10','ffce40','fff6bd']),on*.94)
            vane(*path,9,'fffbd8',on)
            rail=[(X-30,Y+j*17) for X,Y in path]
            vane(*rail,3,'ffea8e',on)
        vane((x-586+slip,92),(x-350,68+slip),(x-234,-146),(x-68,-133),11,'ffad1b',on*.93)
        vane((x-543+slip,75),(x-315,37+slip),(x-235,-135),(x-74,-133),3,'fff9bd',on)
        # feathered cap, no hit cross or impact target
        for j in (-1,1):
            h=j*y*(1 if j==-1 else .88)
            vane((x-149,h*1.06),(x+10,h*.93),(x+62,h*.19),(x+11,h*.04),9,'fffed1',on)
            vane((x-56,h*.81),(x+30,h*.58),(x+20,h*.07),(x+7,h*.1),6,'ffffda',on)
        halo(c,x+23,0,104,150,'ffb129',.39*on)
    rng=random.Random(1093+12*n+front)
    # split flecks peel away from both sides; seed order fixed for frame seeking
    for i in range(94 if not front else 41):
        born=rng.uniform(17,32);life=rng.uniform(6,17);q=(f-born)/life
        Y=rng.choice([-1,1])*rng.uniform(.48,1.45);L=rng.uniform(13,134);width=rng.uniform(1,6)
        X=rng.uniform(-943,-173);speed=rng.uniform(19,42);co=rng.choice(['ff6422','ffaf13','ffc945','fff7c5','ffdb4f'])
        if not 0<q<1:continue
        xx=min(60,X+speed*life*(q-.15));yy=Y*(87+94*push)*(1+(q-.36)*.41)
        taper=bell(q)**.73
        leaf(c,xx,yy,taper*L,width*taper,Y*.09,co,taper*push)
        if i%6==0:halo(c,xx,yy,33,17,'ff9123',taper*push*.56)
    rng=random.Random(452+front)
    for i in range(57 if front else 80):
        birth=rng.uniform(23,33);life=rng.uniform(6,17);q=(f-birth)/life
        u=rng.uniform(-2.88,2.88);speed=rng.uniform(4,13);size=rng.uniform(.2,1.3);L=rng.uniform(12,61);col=rng.choice(['fff0a4','fffedd','ffb51f','ff8133'])
        if not 0<q<1:continue
        xx=(cos(u)*91-47)+q*life*speed*(.6+.58*cos(u))
        yy=sin(u)*(151+q*life*speed)+q*q*31
        k=bell(q)**.7;d=atan2(.85*sin(u),.8+.56*cos(u))
        if i%8==0:star(c,xx,yy,15*k*size,.55,13,col,k)
        else:leaf(c,xx,yy,L*k*size,4*k*size,d,col,k)
        if i%5==0:halo(c,xx,yy,20,20,'ff7222',k*.46)
    c.restore()
    return image(s)

def prop(name):
    return Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_path=str(SRC/(name+'.svg')),zoom=2,skip_system_fonts=True))).convert('RGBA')
def place(im,obj,o,p,a,z=1):
    cc,ss=cos(radians(a))/z,sin(radians(a))/z
    T=(cc,ss,o[0]-p[0]*cc-p[1]*ss,-ss,cc,o[1]+p[0]*ss-p[1]*cc)
    im.alpha_composite(obj.transform(im.size,Image.Transform.AFFINE,T,resample=Image.Resampling.BICUBIC))
def assemble(t,bg,fist,saber,baseline=False):
    im=bg.copy()
    im.alpha_composite(punch(t,False))
    place(im,fist,(1610,320),(fx(t),fy(t)),fa(t),.5)
    im.alpha_composite(punch(t,True))
    im.alpha_composite(blade(t,baseline),(W,0))
    place(im,saber,(292,144),(W+gx(t),gy(t)),angle(t),.5)
    if shine(t):place(im,gleam(),(90,90),(W+edge(t)[0],edge(t)[1]),angle(t),shine(t))
    return im
def proof(out,ts):
    bg=Image.open(DEST/'Stage.png').convert('RGBA') if (DEST/'Stage.png').exists() else Image.new('RGBA',(2*W,H),'#121b33')
    f,b=prop('Fist'),prop('Saber')
    for t in ts:
        im=assemble(t,bg,f,b)
        im.convert('RGB').save(out/('study%d.png'%t))
if __name__=='__main__' and sys.argv[1]=='test':proof(Path(sys.argv[2]),[int(i) for i in sys.argv[3:]])

def export_frame(t):
    dims=[]
    for name,img in (('Air',punch(t,False)),('Curl',punch(t,True)),('Arc',blade(t))):
        bounds=img.getbbox()
        if not bounds:continue
        x,y,r,b=bounds
        # Centre retained inside padding so a single fixed pivot survives trimming
        box=(max(0,min(x-3,478)),max(0,min(y-3,538)),min(W,max(r+3,482)),min(H,max(b+3,542)))
        art=img.crop(box);fname=f'{name}{t:03d}'
        art.save(DEST/name/(fname+'.png'),compress_level=4)
        dims.append([fname,box[0],box[1],art.width,art.height,480-box[0],box[3]-540,100])
    return dims
def export():
    import concurrent.futures
    for d in ['Air','Curl','Arc']:(DEST/d).mkdir(exist_ok=True,parents=True)
    props=[['Stage',0,0,1920,1080,960,540,100]]
    for name,x,y in (('Saber',292,144),('Fist',1610,320),('Glint',90,90)):
        obj=gleam() if name=='Glint' else prop(name)
        obj.save(DEST/(name+'.png'));props.append([name,0,0,obj.width,obj.height,x,y,100 if name=='Glint' else 200])
    with concurrent.futures.ProcessPoolExecutor(5) as pool:
        for res in pool.map(export_frame,range(17,101)):props.extend(res)
    for name,header,rows in [
        ('Sprites','name,left,top,width,height,pivotX,pivotY,ppu',props),
        ('Poses','frame,knuckleX,knuckleY,gloveDeg,gripX,gripY,bladeDeg,heelX,heelY,tipX,tipY,flare',([t,*[round(val,6) for val in pose(t)],round(shine(t),5)] for t in range(N+1)))]:
        with (DEST/(name+'.csv')).open('w',newline='',encoding='ascii') as f:
            f.write(header+'\n');csv.writer(f).writerows(rows)
    print('sprites',len(props),'rgba MiB',sum(i[3]*i[4] for i in props)*4/2**20)
    # Brush cross-section for native, free-moving Unity TrailRenderer.
    w,h=512,128;pix=np.zeros((h,w,4),dtype=np.uint8)
    for i in range(w):
        u=i/(w-1)
        for j in range(h):
            v=abs(j/(h-1)*2-1);s=v+.063*sin(u*11+v*4)+.025*sin(u*24)
            if s<.082:col='ffffff';a=1
            elif s<.19:col='a6fff9';a=1
            elif s<.41:col='18faff';a=.86
            elif s<.47:col='72fff6';a=.62
            elif s<.74:col='0c96ff';a=.57
            elif s<.84:col='178cff';a=.2
            elif s<.88:col='41c3ff';a=.6
            else:col='076fff';a=.18
            pix[j,i]=[*bytes.fromhex(col),int(255*a*sat((1-v)*7))]
    Image.fromarray(pix).save(DEST/'Brush.png')
if __name__=='__main__' and sys.argv[1]=='export':export()

