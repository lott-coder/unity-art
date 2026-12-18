"""Original mask and flipbook bakes for the parish. Python 3 + NumPy + Pillow.
Writes to an isolated art build, never directly to the game."""
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from numpy import sin,cos,exp,pi,abs,sqrt,arctan2,hypot
out=Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(910123)
def sat(a):return np.clip(a,0,1)
def soft(a):
    x=sat(a);return x*x*(3-2*x)
def coord(n):
    r=(np.arange(n,dtype=np.float32)+.5)*2/n-1
    return np.meshgrid(r,-r)
def noise(n,k,s):
    return np.asarray(Image.fromarray(np.random.default_rng(s).standard_normal((k,k)).astype('f')).resize((n,n),Image.Resampling.BICUBIC))
def field(n,k,s,steps=6):return sum(noise(n,k<<i,s+i)*.51**i for i in range(steps))
def img(a,r=1,g=None,b=None):
    q=np.ones_like(a)
    return Image.fromarray((255*sat(np.stack([q*r,q*(r if g is None else g),q*(r if b is None else b),a],-1))+.5).astype('uint8'))
def save(n,i):i.save(out/(n+'.png'))
def blur(q,rad):return np.asarray(Image.fromarray(np.uint8(sat(q)*255)).filter(ImageFilter.GaussianBlur(rad)),dtype='f')/255
def bloom(q):return q+.48*blur(q,2)+.45*blur(q,6)+.38*blur(q,15)
def atlas(name,n,make):
    a=Image.new('RGBA',(4*n,4*n))
    for i in range(16):a.paste(make(i/15),((i%4)*n,(i//4)*n))
    save(name,a)
def sample(a,x,y):
    n=len(a);u=(x+1)*(n*.5)-.5;v=(1-y)*(n*.5)-.5
    i=np.floor(u).astype(int);j=np.floor(v).astype(int);u-=i;v-=j
    return ((1-v)*((1-u)*a[j%n,i%n]+u*a[j%n,(i+1)%n])+v*((1-u)*a[(j+1)%n,i%n]+u*a[(j+1)%n,(i+1)%n])).astype('f')
def fumes():
    n=256;x,y=coord(n);r=hypot(x,y);t=arctan2(y,x)
    f=field(n,7,23);g=field(n,9,35);h=field(n,14,111,5);j=field(n,5,109)
    def frame(p):
        # Flow around several counter-rotating eddies, then project weighted clumps.
        a=t+.12*j+.65*p*exp(-r*r*6)
        u=r*cos(a);v=r*sin(a)
        for xx,yy,k in ((-.24,.25,1),(.3,.23,-1),(-.25,-.33,-1),(.13,-.41,1)):
            d=(u-xx)**2+(v-yy)**2; w=(.45+2.45*p)*k*exp(-d*17)
            u,v=xx+(u-xx)*cos(w)-(v-yy)*sin(w),yy+(v-yy)*cos(w)+(u-xx)*sin(w)
        q=sample(f,u,v-.21*p);s=sample(g,u-.23*p,v);w=sample(h,u+.06*q,v+.06*s)
        u=u+.043*q;v=v+.048*s
        height=0
        for i in range(15):
            b=i*2.4;extent=.13+.45*(i/15)**.67
            height+=sat(1-((u-extent*cos(b))**2+(v-extent*sin(b))**2)/(.39-.009*i)**2)**1.35
        z=1-exp(-height*1.2)
        z=sat(z*(.8+.17*q+.105*s+.08*w)-p**2*.32+.11*q)
        alpha=soft((.98-r)*6)*soft(z*1.6)*sat(1.2-.4*p)
        light=.55+.23*y+.22*(z-np.roll(z,10,0))+.11*(z-np.roll(z,-6,1))+.09*w+.045*q+.05*s
        return img(alpha,light*1.1,light*1.02,light*.92)
    atlas('Marl',n,frame)
    def flame(p):
        tt=2*pi*p
        u=x+(y+.68)*(.086*sin(7*y-tt)+.071*sin(11*y-tt*2+.32)+.046*q)
        vy=y-.07*sin(tt)
        smoke=sample(g,u+.07*cos(tt),y+.12*sin(tt))
        z=hypot(u*(2.5+1.55*vy),vy+.18)+.067*smoke+.025*h
        a=sat((.73-z)*9)+.34*exp(-2*z*z)
        I=soft((.72-z)*1.9)
        return img(a*soft((.97-r)*10),1,.34+.63*I,.12+.75*I**2)
    q=noise(n,11,9);atlas('Wick',128,lambda p:flame(p*15/16).resize((128,128),Image.Resampling.LANCZOS))
def metal():
    x,y=coord(128);r=hypot(x,y);a=arctan2(y,x)
    save('Glow',img((.62*exp(-r*5)+.41*exp(-r*r*26))*soft((1-r)*4)))
    save('Flint',img(sat((.49-.084*sin(3*a+.8)-.04*sin(5*a)-r)*15)+.44*exp(-6*r*r)))
    q=abs(x)+abs(y)*1.16+.27*x-.15*sin(3*a+.3)-.06*sin(6*a)
    l=.41+.21*sat((x+y)*18)+.18*sin(4*a+.2)+.075*field(128,7,61,4)
    save('Spall',img(soft((.63-q)*36),l))
    save('Trace',img(.14*exp(-11*y*y)+.9*exp(-95*y*y)))
    x,y=coord(512);r=hypot(x,y);a=arctan2(y,x)
    f=field(512,12,504);g=field(512,7,9);h=field(512,31,801,4)
    taper=soft((1-r)*7)
    def ray(x,y,d,length):
        return exp(-abs(y)/d*(1+5*abs(x)))*sat(1-abs(x)/length)**.9
    prong=ray(x,y,.031,1)+.28*ray(y,x,.034,.36)+.43*exp(-80*r*r)
    for A in [.08,-.105,.37,-.58,2.24]:
        prong+=.6*ray(x*cos(A)+y*sin(A),y*cos(A)-x*sin(A),.012,rng.uniform(.27,.8))
    save('Glint',img(bloom(prong)*taper))
    # Celestial lens: imperfect half-light, diffraction, black cut-out under the corona.
    warp=r+.012*f+.008*h
    rim=.023*sin(13*a+.3)+.025*cos(7*a)
    halo=exp(-abs(warp-.29-rim*.3)*36)*(1+.32*h+.32*cos(a+.3))
    fil=exp(-abs(warp-.31-rim)*12)*sat(.35+.28*g+.13*f)
    blade=ray(y,x,.047,1)+.71*ray(x,y,.032,.76)
    S=halo+fil+.27*exp(-r*3)+blade
    for i in range(32):
        A=pi*2*(i+rng.uniform(-.05,.05))/32
        S+=.7*exp(-abs(sin(a-A))*110)*sat((r-.29)*35)*sat((.69+.14*sin(i*1.8)-r)*3)
    save('Orison',img(bloom(S*soft((r-.235)*28))*taper))
    save('Umbra',img(soft((.298-r)*90),.034+.07*sat(f),.06+.04*sat(g),.102+.11*sat(h)))
    # One-sided chased Gothic arch with subsidiary ribs, tiny finial cuts and open base.
    X=abs(x);Y=y+.17
    C=hypot(X+.365,Y);D=hypot(X+.334,Y-.012)
    m=soft((Y+.24)*4)*soft((.98-y)*12)
    rib=(exp(-abs(C-1.04)*92)+.55*exp(-abs(C-.988)*195)+.47*exp(-abs(C-.905)*136))*m
    b=arctan2(Y,X+.365);d=abs((b*29/pi+.5)%1-.5)
    ribs=soft((.12-d)*12)*soft((C-.985)*110)*soft((1.108-C)*85)*m
    top=ray(y-.65,x,.025,.35)
    chime=ray(x,y+.08,.027,.32)+ray(y+.08,x,.033,.61)
    save('Ogive',img(bloom(rib*(.88+.18*h)+ribs*.81+chime+top)*taper))
    # Forked iron glint. Heavy at the shield edge, open to one side.
    q=hypot(x+.52,y);w=.36-.41*abs(y)
    half=(exp(-abs(q-.68)*60)+.54*exp(-abs(q-.744)*126))*soft((x+.36)*4)*soft(3.2*w)
    save('Deflect',img(bloom(half+.18*exp(-abs(q-.63)*12)*soft((x+.36)*4))*taper))
    curve=y+.165-.51*(x-.02)**2
    tail=sat(.57+.67*x)
    edge=exp(-abs(curve+.0025*h)*125)+.57*exp(-abs(curve+.032+.004*f)*246)
    veil=soft(-curve*24)*exp(-abs(curve)*9)*sat(.62+.26*f+.07*g)
    save('Wake',img(bloom(edge*tail+.64*veil)*taper))
    # Sweep over time with wind-blown oxidized grain, no static decal at the end.
    xx,yy=coord(256);t=hypot(xx,yy);a=arctan2(yy,xx)
    def wash(p):
        q=sample(g,xx+.04*p,yy-.12*p);w=sample(h,xx-.068*p,yy+.03*p)
        u=t+.019*q+.009*w+.026*sin(5*a+.22*q+p*1.8)
        dust=sat((.76+.24*q+.15*w-.65*p))*exp(-abs(u-.67)*14)
        lip=exp(-abs(u-.735)*68)*sat(.86+.36*q+.33*w-.92*p)
        return img((dust+.84*lip)*soft((.96-t)*7))
    atlas('Hollow',256,wash)
def split():
    def draw(n):
        im=Image.new('L',(n,n));brush=ImageDraw.Draw(im)
        def cut(P,Q,w,depth=0):
            a,b=P;c,d=Q;l=hypot(c-a,d-b)
            if l<12:
                brush.line([a,b,c,d],fill=int(rng.integers(160,256)),width=max(1,int(w)))
                return
            e=(a+c)/2+rng.normal(0,l*.13);f=(b+d)/2+rng.normal(0,l*.14)
            cut(P,(e,f),w,depth);cut((e,f),Q,w*.84,depth)
            if depth<3 and l>24 and rng.random()<.49:
                end=e+(c-a)*.31+rng.uniform(-.5,.5)*l,f+(d-b)*.32+rng.uniform(-.43,.43)*l
                cut((e,f),end,w*.54,depth+1)
        for p in ((.08,.32,.86,.64),(.18,.64,.73,.36),(.38,.06,.51,.85),(.45,.56,.27,.81),(.61,.54,.91,.42)):
            cut((n*p[0],n*p[1]),(n*p[2],n*p[3]),8)
        return np.asarray(im,dtype='f')/255
    q=draw(1024);x,y=coord(1024)
    scatter=field(1024,76,316,4)
    mask=.81*blur(q,2)+.62*q+.38*blur(q,9)+.22*blur(q,27)*sat(scatter)
    save('Seam',img(mask*sat(1+.31*scatter)*soft((.96-hypot(x,y))*6)).resize((512,512),Image.Resampling.LANCZOS))
    # Off-axis umber spray, irregularly linked droplets. No round muzzle flash on cloth.
    n=512;x,y=coord(n);q=np.zeros_like(x);t=field(n,24,321)
    for i in range(54):
        px=rng.uniform(-.22,.85);py=rng.normal(0,.084+.17*abs(px));ang=py/(px+.55)+rng.uniform(-.2,.2)
        size=rng.uniform(.036,.157)*max(.25,1-px)
        u=(x-px)*cos(ang)+(y-py)*sin(ang);v=(y-py)*cos(ang)-(x-px)*sin(ang)
        q=np.maximum(q,soft((size-hypot(.76*u,3.37*v)+t*.012)*92))
    save('Sable',img(q*soft((.96-hypot(x,y))*8),.58+.25*t))
fumes();metal();split()


def stream():
    # Paired wicks of liquid and cinders lifting from the ground, attached to the same flow.
    n=256;x,y=coord(n);R=hypot(x,y)
    a=field(n,16,143,4);b=field(n,8,181,4)
    def frame(p):
        v=(y+1)*.5
        t=2*pi*(v*.93-p*.69)
        veil=0
        for i in range(3):
            u=t+i*2.094
            z=.73+.26*cos(u)
            lane=.51*sin(u)*(1.1-v*.71)+.022*sample(a,x,y-p*.7)
            dist=abs(x-lane)
            fray=sample(b,x+.015*sin(u),y-p*.87)
            form=exp(-dist/(.038*z))*sat(.68+fray*.41+.13*a)+.25*exp(-dist*12)
            veil=veil+form*z*soft((.93-abs(v-.35-p*.34)*1.83)*1.7)
        return img(bloom(veil)*soft((.96-R)*6))
    atlas('Libation',256,frame)
stream()
