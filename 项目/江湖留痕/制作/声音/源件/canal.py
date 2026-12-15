"""Water, boat timber, passers-by, night stalls. Free-running stereo loops."""
from voices import *

def bed(t,lo,hi,rate):
    # Draw an extra second, blend forward over the seam.
    d=len(t)/SR
    u=tme(d+1)
    z=air(u,lo,hi)*(1+.35*wander(u,rate)+.082*wander(u,rate*8))
    y=z[:len(t)].copy(); fade=atk(tme(1),1)
    y[:SR]=y[:SR]*sqrt(fade)+z[len(t):]*sqrt(1-fade)
    return y
def creak(d,f=243,speed=28):
    # Irregular stick-slip motion exciting several panel modes.
    t=tme(d);q=sin(t*rand(4,8)); v=f*(1+q*.153+.029*wander(t,21))
    phase=np.cumsum((speed*(1+.412*q+.219*wander(t,18)))/SR)%1
    stress=(.29+.45*sin(pi*phase)**4)*(.85+.42*wander(t,77))
    z=stress*(osc(v)+.69*osc(v*1.96)+.38*osc(v*3.33)+.14*osc(v*4.87)+.41*air(t,210,1390))
    z+=.37*filt(stress,179,3.5)*12
    return z*atk(t,.087)*end(t,d*.402)*(1+.37*wander(t,11))
def layer(x,z,g):x+=z*g/rms(z)
def river(L,wreck):
    t=tme(L);x=stereo(L)
    for p in (-.78,.79):
        add(x,0,bed(t,96,475,1.26),.215,p)
        add(x,0,bed(t,378,1944,1.57),.099,p)
        add(x,0,bed(t,1700,5630,2.33),.026,p)
        for i in range(int(L*1.39)):
            j=rand(0,L)
            d=rand(.43,1.95); u=tme(d)
            wash=(air(u,193,840)*.66+air(u,600,3620)*.43)*sin(pi*u/d)**2*(1+.33*wander(u,17))
            add(x,j,wash,rand(.047,.459),p,True)
            for _ in range(int(rand(4,18))):
                at=j+rand(.32,.68)*d
                add(x,at,drop(np.exp(rand(5.8,7.86)),rand(.035,.145)),rand(.074,.247),p,True)
        for i in range(int(L*.377)):
            j=rand(0,L)
            add(x,j,splash(rand(.19,.61),rand(.76,1.12)),rand(.32,.97),p,True)
            add(x,j+.05,drop(rand(176,428)),rand(.21,.52),p,True)
    for i in range(int(L/1.87)):
        j=i*1.83+rand(-.4,.6); p=rand(-.81,.81)
        d=rand(.26,.82); u=tme(d)
        z=air(u,76,307)*atk(u,.054)*end(u,d*.87)
        add(x,j,z,rand(.38,.99),p,True)
        add(x,j+.076,splash(.69,.74),rand(.554,1.183),p,True)
    pulse=.86+.25*sin(t*2*pi*8/L)+.178*cos(t*2*pi*13/L)
    x*=pulse[:,None]
    return filterloop(x,62,3170 if wreck else 5800,True)
def paddle(d,s):
    u=tme(d)
    z=air(u,128,883)*.62+air(u,370,3040)*.37+air(u,1510,5910)*.16
    return z*atk(u,.093)*end(u,d*.93)*(.82+.3*wander(u,42))+.45*splash(d,s)*atk(u,.102)
def oars(L):
    x=stereo(L)
    for at,p,g in [(1.7,-.78,.7),(4.4,-.51,.96),(7.08,-.22,.92),(10.13,.14,.87),(13.15,.53,.55),
                  (20.24,.81,.42),(22.94,.71,.63),(25.61,.48,.75),(28.45,.14,.936),(31.1,-.24,.714),(34.35,-.68,.56)]:
        for dt,z,w in [(0,wood(rand(231,351)),.91),(.085,creak(.396,rand(276,453),54),.545),
            (.223,paddle(.725,.82),1.51),(.415,swish(.822,109,710,.46),.991),(.673,creak(.417,rand(195,294),31),.336),
            (1.07,wood(278),.55),(1.21,paddle(.475,1),.76)]:
            add(x,at+dt,z,g*w,p,True)
        for i in range(14):add(x,at+rand(1.26,1.85),drop(rand(508,1615)),rand(.065,.36)*g,p,True)
    return space(x,1.1,.364,.042,True)
def birds(L,night):
    x=stereo(L)
    for j in range(12 if night else 8):
        at=rand(0,L);p=rand(-.79,.82)
        for i in range(int(rand(2,6))):
            d=rand(.064,.164)
            u=tme(d)
            if night:
                z=sin(2*pi*u*rand(3680,4230))*(.43+.39*sin(2*pi*u*57))**2
            else:
                z=osc(rand(1820,3110)+rand(320,1130)*sin(u/d*rand(2.4,5.99))+166*sin(2*pi*u*26))
            add(x,at,z*sin(pi*u/d)**1.7,rand(.36,.76),p,True)
            at+=d+rand(.038,.177)
    return space(x,1.52,.492,.063,True)
def stalls(L):
    x=stereo(L)
    for at,p in [(1.33,-.7),(7.21,.53),(14.23,-.56),(17.68,.59),(23.36,-.42),(33.91,.57),(37,-.65)]:
        for i in range(int(rand(2,6))):
            add(x,at+rand(.02,1.23),wood(rand(433,910)),rand(.29,.67),p,True)
        for i in range(3):add(x,at+1.47+rand(.02,.5),ring(.274,rand(817,1267),.053),rand(.23,.58),p,True)
        d=rand(.9,1.84);u=tme(d)
        z=air(u,908,5945)*sin(pi*u/d)**1.3*(1+.338*wander(u,79))
        add(x,at,z,.067,p,True)
    return space(x,.76,.292,.018,True)
def beams(L):
    x=stereo(L)
    for at,p,d,f in [(.76,-.27,1.12,153),(5.31,.61,.67,231),(9.43,.22,.53,372),(12.32,-.65,1.13,133),
                    (17.3,-.38,.82,223),(23.81,.26,1.86,126),(28.5,.68,.94,248),(34.1,-.48,.94,167)]:
        add(x,at,creak(d,f,rand(23,66)),rand(.69,1.04),p,True)
        add(x,at+d*.76,wood(rand(114,234),.325),rand(.57,1.07),p,True)
        add(x,at+d*.92,wood(rand(97,183),.243),.38,p,True)
    for i in range(33):
        h=rand(0,L);p=rand(-.78,.78)
        add(x,h,drop(rand(390,908),.155),rand(.19,.66),p,True)
        add(x,h+.04,splash(.143),.39,p,True)
    return space(x,2.88,.867,.054,True,2220)
def ambience(key):
    seed(key)
    day=key=='Day'; wreck=key=='Wreck'; L=36 if day else 38 if wreck else 40
    x=stereo(L)
    layer(x,river(L,wreck),.71 if day else .89)
    if wreck:
        t=tme(L)
        for p in (-.65,.65):
            z=bed(t,65,215,.24);y=filt(z,rand(79,89),7.6)+.48*filt(z,153,6.3)
            add(x,0,z,.184,p); add(x,.53,y*atk(t,.74)*end(t,.72),.64,p,True)
        layer(x,beams(L),.527)
    else:
        layer(x,market(L,2.72 if day else 3.99),.73 if day else .46)
        layer(x,birds(L,not day),.077 if day else .049)
        if day:layer(x,oars(L),.549)
        else:
            layer(x,stalls(L),.311)
            layer(x,singer(L),.48)
    save(key,x,-26.6 if wreck else -26,-10,True,lo=48,hi=7990,drive=1.87)
if __name__=='__main__':
    import sys
    for k in sys.argv[1:] or ['Day','Night','Wreck']:ambience(k)

