"""Offline source of the Cinder prop and a periodic RGBA turbulence field. Units are metres."""
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image
from math import sin,cos,pi
root=Path(__file__).resolve().parent
rng=np.random.default_rng(1879)
y,x=np.mgrid[0:512,0:512]/512
def field(n):
    return map_coordinates(rng.normal(size=(n,n)),[n*y,n*x],order=3,mode='grid-wrap')
def norm(a):
    return np.clip(.5+(a-a.mean())*.192/a.std(),0,1)
def turb():
    return norm(sum(field(i)*w for i,w in zip((7,14,28,56,112,224),(1,.54,.29,.15,.065,.021))))
f,g,h,j=turb(),turb(),turb(),turb()
def warp(c,d):
    return map_coordinates(c,[(y+d*(h-.5))*512,(x+d*(j-.5))*512],order=3,mode='grid-wrap')
Image.fromarray((np.clip(np.dstack([warp(f,.105),warp(g,.095),h,j]),0,1)*255+.5).astype('uint8')).save(root/'Flux.png')

# Local +Y spine, +X cutting edge. OBJ vt.u is material region, vt.v is a detail mask.
o=['# Ember. 0 spine 1 edge 2 gold 3 guard 4 grip 5 inlay 6 jewel 7 etched gold 8 band']
count=0
def panel(ps,idx,a=0):
    global count
    for p in ps:o.append('v %.8f %.8f %.8f'%tuple(p))
    for p in ps:o.append(f'vt {idx} {a}')
    o.append('f '+' '.join(f'{n}/{n}' for n in range(count+1,count+len(ps)+1)))
    count+=len(ps)
def sweep(rows,ids,name,cap=True):
    o.append('g '+name)
    n=len(rows[0])
    for s,t in zip(rows,rows[1:]):
        for k in range(n):
            h=(k+1)%n
            panel([s[k],t[k],t[h],s[h]],ids[k%len(ids)],k/n)
    if cap:panel(rows[0],ids[0]);panel(rows[-1][::-1],ids[0])
def lathe(tab,side,mat,name):
    rows=[[(cos(2*pi*i/side)*r,y,sin(2*pi*i/side)*r) for i in range(side)] for y,r in tab]
    sweep(rows,mat,name)
def bevel(x,y,z,w,h):
    return [(x+t*w,y,z+u*h) for t,u in [(1,0),(.67,.78),(.22,1),(-.22,1),(-.67,.78),(-1,0),(-.67,-.78),(-.22,-1),(.22,-1),(.67,-.78)]]
tab=[(.083,.046,.014),(.151,.049,.014),(.193,.039,.014),(.226,.045,.014),(.71,.037,.012),(.984,.031,.01),(1.064,.025,.009),(1.16,.00015,.0001)]
sweep([bevel(0,y,0,w,h) for y,w,h in tab],[1,0,3,0,1]*2,'blade')
# Raised bronze fuller, broken ember sigils, both sides
for s in (-1,1):
    for k,(lo,hi,w) in enumerate([(.185,.253,.009),(.266,.292,.006),(.304,.322,.005),(.337,.948,.0036),(.966,1.009,.0038)]):
        rows=[]
        for y,r in [(lo,.07),(lo+(hi-lo)*.26,1),(hi,.04)]:
            z=s*(np.interp(y,*np.array(tab).T[[0,2]])+.00065)
            rows.append(bevel(0,y,z,r*w,.0008))
        sweep(rows,[5 if k!=3 else 7],f'core{s}_{k}')
lathe([(-.245,.017),(-.224,.021),(-.13,.018),(.045,.022),(.084,.024)],12,[4],'leather')
for i in range(15):
    yy=-.219+i*.0181
    r=.0195+abs(yy+.125)*.023
    rows=[]
    for y,rad in [(-.006,r),(-.003,r+.0015),(.005,r+.0011),(.007,r)]:
        rows.append([(rad*cos(i*pi/6),yy+y+.006*cos(i*pi/6),rad*sin(i*pi/6)) for i in range(12)])
    sweep(rows,[8 if i%5 else 7],f'wrap{i}',False)
for i,y in enumerate([-.24,-.223,-.114,.046,.066]):
    lathe([(y-.006,.021),(y-.004,.025),(y+.004,.025),(y+.006,.021)],12,[2],f'collar{i}')
lathe([(-.327,.003),(-.314,.014),(-.284,.031),(-.26,.03),(-.245,.021)],8,[2,3],'finial')
lathe([(-.293,.026),(-.283,.033),(-.276,.033),(-.271,.029)],8,[2],'seal')
lathe([(.057,.025),(.078,.049),(.113,.055),(.158,.039),(.189,.014)],8,[2,3],'chape')
# Guard wings curve towards blade. Chamfered octagon cross sections, gold along the bevels.
for sign in (-1,1):
    for j,sp in enumerate([[(.012,.091,.037,.034),(.057,.09,.029,.026),(.096,.073,.022,.021),(.142,.068,.016,.014),(.175,.076,.013,.009),(.222,.121,.0008,.001)],
                          [(.023,.128,.016,.026),(.067,.13,.011,.016),(.106,.14,.009,.012),(.16,.178,.0008,.001)],
                          [(.017,.062,.015,.024),(.059,.043,.012,.015),(.093,.012,.0009,.001)]]):
        rows=[]
        for x,y,h,w in sp:
            rows.append([(sign*x,y+b*h,c*w) for b,c in [(1,.5),(.6,1),(-.66,1),(-1,.52),(-1,-.52),(-.66,-1),(.6,-1),(1,-.5)]])
        if sign<0:rows=rows[::-1]
        sweep(rows,[2,3 if j!=1 else 7,2,7]*2,f'wing{sign}_{j}')
    for j,(z,w,h,ix) in enumerate([(.041,.053,.079,2),(.049,.04,.061,3),(.056,.026,.042,6),(.028,.015,.02,6)]):
        y=.103 if j<3 else -.286
        r0=[(i*w,y+k*h,z*sign) for i,k in [(1,0),(0,1),(-1,0),(0,-1)]]
        r1=[(i*w*.65,y+k*h*.65,(z-.018)*sign) for i,k in [(1,0),(0,1),(-1,0),(0,-1)]]
        for i in range(4):
            panel([r0[i-1],r0[i],(0,y+.003,(z+.011)*sign)],ix)
            panel([r0[i-1],r1[i-1],r1[i],r0[i]],ix)
(root/'Ember.obj').write_text('\n'.join(o)+'\n',encoding='ascii')
print(count)
