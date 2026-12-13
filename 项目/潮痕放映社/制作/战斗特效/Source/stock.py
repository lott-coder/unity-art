"""Original print, contact frame, crest, gate and halation for the Tide series."""
from PIL import Image, ImageDraw
import numpy as np
from math import *
from pathlib import Path
from random import Random
rnd=Random(42)
S=4
atlas=Image.new("RGBA",(1024*S,1024*S),(255,255,255,0))
W='#ffffff'; INK='#112749'; SEA='#184872'; MINT='#66ffe2'; HOT='#ff4e28'; SUN='#ffbc43'; IV='#fff3c9'; DARK='#182447'
def panel(index):
    global d,x0,y0,w,h
    col=index%2
    x0=(512*col+8)*S; y0=(256*(index//2)+8)*S
    w=496*S;h=240*S
    d=ImageDraw.Draw(atlas)
def pt(x,y): return x0+x*w,y0+y*h
def rect(x,y,x1,y1,c,r=0):
    d.rounded_rectangle([pt(x,y),pt(x1,y1)],radius=r*S,fill=c)
def circ(x,y,r,c):
    d.ellipse([pt(x-r,y-r*w/h),pt(x+r,y+r*w/h)],fill=c)
def poly(c,*pts):
    d.polygon([pt(*p) for p in pts],fill=c)
def stroke(c,t,*pts):
    d.line([pt(*p) for p in pts],fill=c,width=int(t*S),joint='curve')
def holes(n,margin,span,start,end,dark=False):
    for j in range(n):
        x=margin+j*(1-2*margin)/n
        a=(1-2*margin)/n*span
        for y,b in [(start,end),(1-end,1-start)]:
            rect(x+.003,y+.008,x+a+.003,b+.008,'#382e44',2)
            rect(x,y,x+a,b,(255,255,255,0) if not dark else IV,2)
panel(0)
# Perforated emulsion. Two frames. Neutral print gets the colour of the mesh.
rect(0,0,1,1,W);rect(0,.025,1,.975,'#acacc7');rect(0,.05,1,.94,W)
rect(0,.21,1,.79,'#8e93ae')
for i in range(2):
    x=i*.5
    rect(x+.012,.228,x+.488,.772,'#f7faff',6)
    poly('#ffffff',(x+.018,.687),(x+.306,.228),(x+.462,.228),(x+.135,.767),(x+.018,.767))
    poly('#b8c0da',(x+.225,.76),(x+.48,.55),(x+.48,.76))
    stroke('#a3a5c2',2,(x+.05,.28),(x+.133,.28))
holes(10,.016,.59,.069,.179)
panel(1)
# Captured still. Dusk, reflected sun, a gull and two curling breakers.
rect(.016,.013,.984,.987,INK,14);rect(.022,.023,.978,.973,IV,11)
rect(.036,.044,.964,.956,'#e27734',7)
rect(.05,.19,.95,.81,INK,5)
for j in range(4):
    rect(.061,.207+.075*j,.939,.284+.075*j,['#f43b30','#ff6630','#ff9632','#ffba46'][j])
circ(.57,.439,.096,IV)
rect(.061,.49,.939,.79,SEA)
for i in range(7):
    y=.49+i*.042
    r=(.091-i*.009)*rnd.uniform(.6,1.4)
    x=.57+rnd.uniform(-.025,.025)
    poly(IV,(x-r,y),(x+r,y),(x+r-.02,y+.02),(x-r-.02,y+.02))
poly(INK,(.06,.791),(.06,.442),(.109,.474),(.18,.38),(.204,.46),(.34,.516),(.408,.56),(.307,.578),(.40,.607),(.338,.72),(.658,.791))
poly(INK,(.939,.427),(.847,.524),(.788,.55),(.731,.72),(.642,.791),(.939,.791))
poly(MINT,(.94,.533),(.80,.642),(.875,.618),(.733,.737),(.853,.683),(.939,.726))
poly(MINT,(.06,.67),(.228,.626),(.179,.669),(.384,.764),(.197,.717),(.226,.778),(.06,.753))
poly(INK,(.237,.32),(.341,.343),(.37,.385),(.42,.312),(.52,.272),(.419,.35),(.37,.46),(.317,.368))
holes(9,.064,.6,.071,.156)
panel(2)
# Contact frame with transparent centre and registration corners.
rect(.01,.01,.99,.99,INK,10);rect(.019,.025,.981,.975,W,9)
rect(.039,.193,.961,.807,INK,5);rect(.056,.223,.944,.777,(255,255,255,0),4)
holes(10,.045,.58,.055,.159)
for a in [1,-1]:
    for b in [1,-1]:
        x=.5-.39*a;y=.5-.197*b
        stroke(W,4,(x+.053*a,y),(x,y),(x,y+.079*b))
panel(3)
# Luminous core and halo. Atlas upper left inset also used as plain white.
yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j]
light=np.clip((np.exp(-6*(xx**2+yy**2))*.68+np.exp(-32*(xx**2+yy**2))*.32)*255,0,255)
tile=Image.new('RGBA',(w,h),W);tile.putalpha(Image.fromarray(light.astype(np.uint8)))
atlas.paste(tile,(x0,y0))
panel(4)
# Tide surface. Ink shelf to scattered ivory foam, elongated holes.
for j in range(90):
    t=j/89
    col=tuple(round(v) for v in (255-155*t,255-132*t,255-95*t,255*(1-t**1.35)))
    rect(0,t,1,t+.011,col)
for i in range(62):
    x=rnd.uniform(0,.97); y=rnd.uniform(.1,.88)
    a=min(.997-x,rnd.uniform(.01,.17))
    poly((255,255,255,rnd.randint(85,230)),(x,y),(x+a*.8,y-.051),(x+a,y-.01),(x+a*.24,y+.026))
for i in range(9):
    x=i/9
    poly(W,(x,.02),(x+.11,.021),(x+.07,.118),(x+.021,.076),(x+.01,.18))
panel(5)
# Burnt edge: uneven silhouette and etched registration scratches
for i in range(497):
    x=i/496;k=.1+.03*sin(x*17)+.05*sin(x*31)+rnd.uniform(0,.028)
    rect(x,k,x+.002,1-k,(251,247,250,210))
    rect(x,k,x+.002,k+.121,W)
    rect(x,1-k-.05,x+.002,1-k,(162,166,207,245))
for i in range(72):
    x=rnd.uniform(.02,.95);y=rnd.uniform(.2,.86)
    rect(x,y,min(x+rnd.random()*.12,.99),y+.005,(254,255,255,rnd.randint(0,150)))
panel(6)
# Arched window on an underwater theatre.
for i in range(4):
    x=i*.25
    rect(x+.011,.03,x+.239,.963,(245,255,255,226),28)
    rect(x+.023,.059,x+.227,.939,(239,249,255,57),23)
    rect(x+.028,.53,x+.221,.56,(255,255,255,220))
    rect(x+.12,.063,x+.13,.919,(255,255,255,212))
    poly((240,248,255,85),(x+.024,.48),(x+.205,.17),(x+.226,.24),(x+.226,.43),(x+.024,.755))
    rect(x+.057,.812,x+.098,.89,W,1);rect(x+.15,.812,x+.191,.89,W,1)
panel(7)
# Celluloid severed at a sprocket. Screen reflection in its centre.
poly(INK,(.02,.14),(.9,.02),(.972,.83),(.29,.97))
poly(W,(.05,.155),(.87,.062),(.931,.797),(.307,.93))
poly((255,255,255,0),(.261,.288),(.746,.203),(.801,.668),(.39,.756))
poly(W,(.346,.573),(.745,.283),(.749,.391),(.366,.66))
atlas.resize((1024,1024),Image.Resampling.LANCZOS).save(Path(__file__).parent/'Emulsion.png')

