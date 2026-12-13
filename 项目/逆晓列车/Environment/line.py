# Mechanical language shared across coaches, stations and trestles.
def edge(w,d):
    for s in LR:
        x=s*(w/2-.17)
        box((x,0,-.08),(.32,d-.24,.16),R,.1,r=.023,t=G)
        box((x,0,.003),(.036,d-.72,.009),G)
        for i in (-1,1):
            box((x-s*.19,i*d*.326,-.008),(.09,d*.26,.026),L,.03)
            for j in range(3):box((x-s*.087,i*(d*.5-.22-.21*j),.008),(.12,.115,.015),E,.02)
def insignia(x,y,z,r,id=COMPASS):
    cyl((x,y,z-.019),r,.04,I,48)
    ring((x,y,z+.004),r,.043,.016,G)
    disk((x,y,z+.006),r-.045,id)
def wagon():
    land('TrainRoof',6,16)
    box((0,0,-2.35),(5.73,15.68,3.82),R,.55,r=.25,t=W)
    box((0,0,-3.87),(5.86,15.36,.55),W,.48,r=.14,t=C)
    for s in LR:
        box((s*2.93,0,-2.06),(.22,14.93,1.62),E,.09,r=.05,t=C)
        for z in (-3.53,-3.35,-1.08,-.78):box((s*2.89,0,z),(.19,15.04,.077),G,.08)
        for j in range(-3,4):
            y=j*1.94
            box((s*3.03,y,-2.08),(.09,1.68,1.36),W,.03,r=.036,t=G)
            box((s*3.085,y,-2.08),(.035,1.50,1.16),YL if j%3 else H)
            for z in [-1.86,-1.93]:box((s*3.112,y,z),(.024,1.53,.035),WD)
            box((s*3.11,y-.29,-2.07),(.028,.036,1.21),WD)
            panel((s*2.872,y,-3.11),1.82,.36,WAVE,rot(90,0,90*s))
        for sign in LR:
            for j in [4.8,6.36]:
                cyl((s*1.36,sign*j,-4.24),.559,.52,I,18,side)
                cyl((s*1.66,sign*j,-4.24),.386,.14,C,16,side)
                cyl((s*1.76,sign*j,-4.24),.21,.16,S,10,side)
            box((s*1.88,sign*5.58,-4.2),(.23,2.36,.23),BR,.06)
        box((0,s*7.88,-2.35),(2.45,.2,3.38),B,.08,r=.068,t=G)
        for j in LR:
            box((j*.53,s*7.99,-2.33),(.98,.09,3.02),W,.03)
            box((j*.53,s*8.05,-1.76),(.63,.045,1.21),YL)
    part('Runway')
    edge(6,16)
    for s in LR:
        box((s*1.48,0,-.018),(.11,15.86,.045),G)
        for j in range(8):
            y=-7+j*2
            box((s*2.081,y,-.028),(.91,1.972,.056),B,.088,r=.022,t=P)
            if j in [1,6]:disk((s*2.07,y,.004),.41,FAN,n=24)
            else:
                for a in range(4):box((s*2.08,y-.32+.18*a,.002),(.53,.069,.012),I,.028,rot(z=-14*s))
        for j in range(3):
            y=s*(1.75+j*2.13)
            box((0,y,-.032),(2.76,2.103,.055),S,.16,r=.018,t=P)
            for k in LR:bolt((k*1.22,y-.724,-.013),.043)
        for j in range(2):chevron(0,s*6.99+.34*j,.014,.66,.12,L if j else E)
    insignia(0,0,.01,.91,CREST)
    end()
wagon()
land('Coupler',4,2)
edge(4,2)
for k in range(7):
    y=-.84+k*.28
    box((0,y,-.05),(3.18,.252,.098),P if k%2 else S,.051)
    box((0,y,-2.15),(2.41,.2,3.44),I if k%2 else B,.092)
for s in LR:
    beam((s*1.76,-.72,-.03),(s*1.76,.72,-.03),.13,C)
    for y in (-.66,.66):box((s*1.752,y,.33),(.13,.15,.66),R,.035)
    rag((s*1.75,-.71,.65),(s*1.75,.71,.65),.05,G,sag=.15)
chevron(0,-.24,.014,.51,.16,L)
end()
land('Skywalk',5,10,B)
edge(5,10)
for s in LR:
    box((s*1.35,0,-.021),(.07,9.85,.045),E)
    for i in range(5):
        y=-4+i*2
        for t in LR:
            beam((s*2.29,y+t,-.49),(s*2.29,y,-1.18),.161,C if i%2 else R)
            box((s*1.76,y+t*.42,-.048),(.61,.805,.094),S,.072,r=.027,t=P)
    box((s*2.25,0,-1.2),(.21,9.98,.23),W,.08)
for j in range(13):
    box((0,(j-6)*.764,-.036),(2.585,.731,.07),[WD, A,WD,BR][j%4],.044,r=.017,t=H)
    for s in LR:bolt((s*1.13,(j-6)*.764,-.015),.042,BR)
for y in [-4.11,2.86]:
    for k in range(3):chevron(0,y+.32*k,.013,.66-k*.095,.13,E if k==0 else L)
end()
land('ForkPad',7,6)
edge(7,6)
for s in LR:
    for t in LR:
        box((s*2.22,t*2,-.044),(1.5,1.48,.09),B,.248,r=.032,t=C)
        disk((s*2.22,t*2,.008),.621,FAN,n=32)
        cyl((s*2.22,t*2,-.874),.664,.499,R,12,top=.864)
        cyl((s*2.22,t*2,-1.17),.577,.13,L,12)
    for j in (0,1):chevron(s*(1.38+j*.44),.696+j*.364,.012,.594,.144,L,-s*45)
insignia(0,-.41,.012,1.231)
for s in LR:ring((0,-.41,.012),1.5,.072,.018,G,16,start=90*s-52,stop=90*s+52)
end()
begin('Guardrail')
hit((0,0,.536),(.15,5,1.072),'Railing')
for j in [-2.35,0,2.35]:
    box((0,j,.465),(.149,.166,1.03),R,.04)
    for z,h,w,c in [(.09,.19,.32,B),(.19,.069,.236,G),(.93,.076,.189,G),(1.038,.142,.213,C),(1.142,.069,.172,YL)]:
        box((0,j,z),(w,w,h),c,w*.205)
for h,w,c in [(1,.12,WD),(.45,.06,C),(.55,.033,L)]:box((0,0,h),(w,5,w),c)
for s in LR:
    beam((0,s*.08,.09),(0,s*.49,.457),.07,BR)
    beam((0,s*2.28,.09),(0,s*1.85,.457),.07,BR)
end()
def rail(broken):
    begin('BrokenRail' if broken else 'Rail','Night' if broken else 'Line')
    for i in range(8):
        y=-4.43+1.25*i
        if broken and i>=6:continue
        box((0,y,-.334),(4.48, .329,.269),WD,.081,rot(z=7 if broken and i==5 else 0),.034,A)
        for s in LR:
            box((s*1.377,y,-.192),(.66,.38,.094),BR,.05)
            for j in LR:bolt((s*1.377+.245*j,y,-.13),.08,C)
    for s in LR:
        for h,w,t,c in [(-.16,.33,.09,B),(-.093,.146,.116,S),(-.033,.23,.066,P)]:
            d=(7.34+s*.51) if broken else 10
            box((s*1.377,-5+d/2,h),(w,d,t),c)
            if broken:beam((s*1.377,d-5,h),(s*1.84,d-3.26,h-.83+s*.62),w,c,t)
        if broken:rag((s*.98,.84,-.37),(s*1.74,3.02,-1.62),.053,C,8,.81)
    end()
rail(False);rail(True)
def arena(boss):
    w=30 if boss else 20;half=w/2
    land('BossArena' if boss else 'Arena',w,w,B)
    box((0,0,-1.019),(w-1,w-1,1.088),W,1.16,r=.164,t=C)
    cyl((0,0,-1.709),half*.65,.543,S,16,top=half*.9)
    cyl((0,0,-2.188),half*.42,.554,BR,16,top=half*.6)
    for s in LR:
        for t in LR:
            x=s*(half-2.05);y=t*(half-2.05)
            cyl((x,y,-1.61),1.043,1.11,S,12,top=1.66)
            cyl((x,y,-2.21),.916,.117,L,12)
            panel((x,y,.006),2.08,2.08,DAWN if boss else CREST)
    part('Marquetry')
    for k in range(4):
        mat=rot(z=90*k)
        def strip(cx,cy,w,d,c,z=-.008,h=.024):
            box(mat@V((cx,cy,z)),(w,d,h),c,min(.09,d*.35),mat)
        for off,wid,c in [(.16,.286,R),(.377,.075,G),(.61,.041,E),(1.05,.037,C)]:strip(0,half-off,w-.79,wid,c)
        for sign in LR:
            strip(sign*half*.515,half-.79,half*.61,.109,L)
            for j in range(4):strip(sign*(half*.81+.39*j),half-.78,.25,.181,G)
            strip(sign*half*.395,half-1.21,half*.32,.056,G)
        for j in range(3):chevron(*(mat@V((0,half-2.65+j*.42,.016))),1.16-j*.168,.155,G if j<2 else L,90*k)
    r=half*.68
    cyl((0,0,-.036),r+.48,.068,S if boss else B,64)
    for rad,t,c in [(r+.51,.079,C),(r+.344,.05,T),(r,.125,G),(r-.17,.04,T),(r*.69,.038,P),(r*.62,.085,W),(r*.4,.054,C)]:
        ring((0,0,.004),rad,t,.012,c,80)
    for i in range(48):
        a=pi*i/24;ma=rot(z=7.5*i-90)
        box((cos(a)*(r-.58),sin(a)*(r-.58),.009),(.106,.584 if not i%3 else .238,.014),G if not i%3 else P,0,ma)
        if i%6==0:
            x,y=cos(a)*r*.468,sin(a)*r*.468
            prism((x,y,.008),[(-.418,0),(0,-.18*r),(.418,0),(0,.125*r)],.015,R if boss else S,ma)
        if i%12==3:
            for k in (0,1,2):
                ring((0,0,.012),r*.735+.191*k,.087,.012,C if k!=1 else G,11,start=7.5*i-12+k*2,stop=7.5*i+12-k*2)
    if boss:
        # The crown projects below and outside the playable square. No eye-level obstructions.
        for k in range(4):
            m=rot(z=90*k)
            for sign in LR:
                for j in range(5):
                    near=3.715+1.637*j
                    p=m@V((sign*near,half-.242,-.979))
                    box(p,(1.511,1.109,1.242),W,.157,m,.117,C)
                    beam(p+m@V((0,.312,-.216)),p+m@V((sign*.832,1.617+.311*(j%3),-2.384)),.486,G if j%2 else R,.309,b=.079)
                    box(p+m@V((0,.271,.617)),(1.122,.131,.124),YL,.043,m)
                if sign==1: continue
                for j in range(3):
                    ring((0,0,.018),r+1.03+.298*j,.114,.023,G if j!=1 else W,24,start=90*k+13+j*6,stop=90*k+73-j*4)
                for j in range(10):
                    a=90*k+45+(j-4.5)*6.2
                    j=int(abs(j-4.5))
                    y=r+1.96
                    m1=rot(z=a)
                    prism(m1@V((0,y,.016)),[(-.304,0),(.304,0),(.165,.748),(.034,1.471-j*.189),(-.154,.648)],.025,R if j%2 else C,m1)
        for k in range(16):
            m=rot(z=22.5*k)
            prism(m@V((0,3.542,.022)),[(-.223,0),(0,-1.032),(.223,0),(0,.359)],.014,T,m)


    insignia(0,0,.018,r*.242,DAWN if boss else COMPASS)
    end()
arena(False);arena(True)


