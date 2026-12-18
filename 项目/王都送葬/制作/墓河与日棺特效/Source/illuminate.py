"""Original mask and flipbook bakes for the river. Python 3 + NumPy + Pillow.
Writes to an isolated art build, never directly to the game."""
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from numpy import sin,cos,exp,pi,abs,sqrt,arctan2,hypot
out=Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(429103)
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


def channel():
    # Wind-driven folds, light gathered in filaments and shredded bubble caps.
    n=256;x,y=coord(n);q=field(n,6,56,5);b=field(n,9,314,5);c=field(n,19,903,4)
    crop=soft((.982-np.maximum(abs(x),abs(y)))*10)
    def glaze(t):
        u=x+.035*sin(t*2*pi+x*3+y*7)+.032*cos(t*2*pi+y*10)
        v=y+.05*cos(t*2*pi+x*6+y*5)+.03*sin(t*2*pi-q)
        return sample(q,u,v),sample(b,u,v),sample(c,u,v)
    def depth(p):
        a,h,f=glaze(p*15/16)
        l=exp(-abs(a*.83+h*.12+.12*f)*9)
        w=exp(-abs(h*.68-.13*a)*19)
        light=sat(.66+.22*h+.24*f)*(.56*l+.4*w)+.04*sat(f)
        return img((light+.61*blur(light,2))*crop*soft((1-abs(x))*3.7),.8+.18*h,.87+.13*a,.95)
    atlas('Rill',n,depth)
    def eddy(p):
        a,h,f=glaze(p*15/16)
        u=y+.035*h+.014*f+.06*sin(x*7+p*2*pi)+.063*a
        thin=exp(-abs(u+.13)*21)*sat(1.1+a*.41+h*.29)
        foam=sat(1-abs(u)*2.42)*sat(.41+.26*f+.31*h)
        bubble=exp(-abs(f-.12*h)*6.4)*sat(1-abs(u)*1.95)
        return img((.78*thin+foam+.59*bubble)*crop*soft((1-abs(x))*3),.7+.29*thin,.89+.13*foam,1)
    atlas('Spray',n,eddy)
    def crest(p):
        # Thin tongues shear forward as the crest turns into foam.
        t=p*15/16
        a,h,f=glaze(t);z=.04+abs(x)*.21+sin(10*x+3.1*p)*.02
        u=y+z+.021*h+.044*f+.061*a
        lip=exp(-abs(u+.19)*26)*sat(1.4+a*.5)
        fall=exp(-abs(u+.19)*6.2)*sat(.9+.26*a+.27*f-.12*h)
        drops=sat((.66-u))*soft((h+.68*f-.95-.61*u)*2.1)*soft((u+.23)*5)
        rain=exp(-abs(f+.3*b)*4)*sat(1-abs(u)*2.65)
        return img((.78*lip+.55*fall+.91*drops+.51*rain)*soft((1-abs(x))*4)*crop, .68+.31*lip, .85+.15*drops,1)
    atlas('Breach',n,crest)
    def wake(p):
        # The pointed end follows the hull. +v points down the local track.
        a,h,f=glaze(p*15/16);width=.064+.34*(1-y)
        u=abs(x)+.024*a+.017*h-width
        border=exp(-abs(u)*25)*sat(.95+.37*h+.37*f)
        wall=soft((-u+.12)*3.41)*sat(.23+.29*h+.23*f)
        rings=exp(-abs(sin(15*(y+.9*abs(x))+.58*a+p*2*pi*15/16))*4)*sat(.6+.56*f)*soft(-u*10)
        return img((border+wall+.72*rings)*crop*soft((.97-abs(y))*3.6),.69+.32*border,.9,1)
    atlas('Ferry',n,wake)
def chased():
    x,y=coord(512);r=hypot(x,y);a=arctan2(y,x);f=field(512,11,97);g=field(512,31,418,4)
    edge=soft((.97-np.maximum(abs(x),abs(y)))*8)
    # Two pierced ribbons with a blunt end and an arrow-shaped chisel below.
    d=abs(x+.006*g+.002*f)
    shaft=soft((y+.48)*5)*soft((.8-y)*3)
    point=soft((y+.85-5.6*d)*23)*soft((-.37-y-2*d)*21)
    ring=exp(-abs(d+abs(y-.315)*.42-.116)*119)
    rib=(exp(-abs(d-.031)*165)*.7+exp(-d*42))*shaft
    nail=point*.92+.58*ring+rib+exp(-abs(d+.26*abs(y+.32)-.11)*153)
    save('Thorn',img(bloom(nail*sat(.76+.19*f))*edge))
    # Hollow, notched broken sun with two outward hooked arms.
    z=abs(x);R=hypot(z+.27,y*.79)
    u=abs(R-.61+.004*f)
    hooks=exp(-u*54)*soft((z+.04)*5)*soft((.93-abs(y))*3)
    barb=abs((a*17/pi+.5)%1-.5)
    teeth=exp(-barb*14)*soft((R-.64)*46)*soft((.77-R)*29)*soft((z+.018)*4)
    cross=abs(x)+.31*abs(y)
    gem=exp(-abs(cross-.177-.003*f)*95)+.6*exp(-abs(cross-.143)*165)
    blade=exp(-abs(y-.022*abs(x))*63)*soft((.91-z)*2.2)
    save('Vesper',img(bloom(hooks+.79*gem+teeth+.82*blade)*edge))
    # Unequal opposing curves at the feet. Interrupted hammered segments.
    gap=soft((abs(sin(a))-.46)*6)
    band=exp(-abs(r-.77)*83)+.52*exp(-abs(r-.72)*131)
    div=exp(-abs(sin(a*34))*5)*soft((r-.684)*62)*soft((.79-r)*61)
    save('Knot',img(bloom((gap*(band+.59*div))*sat(.86+.25*g))*edge))
    # Gilt seam broken into converging iron arcs at the pommel, varying by angle.
    t=(a/(2*pi)+.5)%1
    curve=.63+.125*t+.008*f+.0015*g
    k=r-curve
    light=(exp(-abs(k)*87)+.7*exp(-abs(k+.054)*142))*(t**.59)
    silk=exp(-abs(k+.083)*13)*sat(.45+.3*g+.15*f)
    veins=exp(-abs(k+.15+.03*sin(a*8)+.02*g)*33)*sat(.43+.31*f)
    save('Writ',img(bloom((light+silk+veins)*soft((1-t)*9)*soft(t*3))*edge))
    # Fine silver seam through a needle's split eye.
    u=abs(y-.068*sin(x*3.14)*exp(-4*x*x)+.003*f)
    v=abs(y+.068*sin(x*3.14)*exp(-4*x*x)+.003*g)
    needle=exp(-u*127)+.71*exp(-v*128)+.47*exp(-abs(v-.031)*169)*sat(.6+.32*g)
    save('Pierce',img(bloom(needle*soft((.96-z)*2.1))*edge))
    # Half circles expanding to a bell rim, tiny marks on the middle ribs.
    R=r+.002*g
    m=exp(-abs(R-.753)*78)+.56*exp(-abs(R-.721)*93)
    bar=exp(-abs(sin(48*a))*11)*soft((r-.66)*67)*soft((.73-r)*58)
    lobes=exp(-abs(R-.62-.061*cos(12*a))*97)
    save('Toll',img(bloom((m+.8*bar+.61*lobes)*sat(.6+.21*f+.14*g))*edge))
    # Three diminishing flared prongs of iron slag, leaving dark apertures.
    x,y=coord(128);a=arctan2(y,x);r=hypot(x,y)
    d=hypot(x*1.85,y*1.1)+.09*sin(a*4)+.12*cos(5*a)
    save('Fleck',img(soft((.62-d)*21)*(.65+.28*sin(a*2))+.29*exp(-7*d*d)))
channel();chased()
