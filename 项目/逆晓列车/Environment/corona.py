# Corona mechanisms. Dial rotates around the Z axis after Unity import.
begin('ReverseDial','Corona')
z=6.127
for s in LR:
    for i in range(4):
        ring((0,.493*s,z),6.942+.247*i,.057,.082,G if i%2 else C,27,front,start=i*83+21,stop=i*83+157)
    for j in range(12):
        a=j*pi/6
        orb((6.06*sin(a),s*.383,z+6.06*cos(a)),(.197,.137,.198),YL,10,4)
cyl((0,0,z),5.844,.484,BR,64,front)
ring((0,0,z),6.113,.427,.615,W,64,front)
ring((0,0,z),6.312,.101,.667,G,64,front)
for s in LR:
    disk((0,s*.251,z),5.748,CLOCK,front if s<0 else rot(90,0,180),64)
    ring((0,s*.272,z),5.726,.129,.094,YL,72,front)
part('Hands',(0,0,z))
for s in LR:
    for k,(a,h,c) in enumerate([(-.907,3.197,R),(1.778,4.917,J)]):
        m=rot(y=a*180/pi)@front
        ctr=V((0,s*(.361+.149*k),z))
        prism(ctr,[(-.074,-.787),(.079,-.787),(.244,h*.671),(0,h),(-.244,h*.671)],.114,c,m)
        beam(ctr,ctr+m@V((0,h*.918,0)),.081,G,.183)
    cyl((0,s*.555,z),.441,.328,C,20,front)
    cyl((0,s*.747,z),.233,.082,YL,16,front)
part('Escapement',(0,0,z))
for k in range(48):
    a=k*pi/24
    box((6.443*sin(a),0,z+6.443*cos(a)),(.337,.619,.588 if k%4 else 1.081),C if k%4 else G,.042,rot(y=7.5*k),.037,BR)
end()
def crestarch(r,z):
    for i in range(9):
        a=pi*i/8
        m=rot(y=90-22.5*i)
        p=V((r*cos(a),0,z+r*sin(a)))
        box(p,(.333,.828,.992),C,.072,m,.054,G)
        for s in LR:bolt(p+V((0,.413*s,0)),.118,YL,front)
begin('RibArch','Corona')
for j in range(3):
    y=(j-1)*1.831;r=5.592+.553*abs(j-1)
    for s in LR:
        for k in range(2):
            deg=(0 if s==1 else 91)+k*44
            ring((0,y,1.487),r,.343,.492,W if j!=1 else BR,16,front,start=deg+2,stop=deg+43)
            ring((0,y,1.487),r-.032,.082,.587,G,16,front,start=deg+2,stop=deg+43)
            ring((0,y,1.487),r-.291,.061,.491,YL,16,front,start=deg+2,stop=deg+43)
        lathe((s*(r-.169),y,1.548),[(-2.483,.088),(-1.177,.398),(-1.044,.284),(-.471,.248),(-.328,.366),(-.22,.347),(0,.243)],[C,G,R,E,G,BR],8)
crestarch(5.486,1.487)
for s in LR:
    beam((s*5.983,-1.81,1.49),(s*5.983,1.81,1.49),.089,BR)
    for j in range(4):
        beam((s*(3.971-.377*j),0,5.391+j*.341),(s*(5.416-.32*j),0,6.143+.622*j),.18,C if j%2 else G,.314)
end()
begin('SolarFurnace','Corona')
z=9.785
lathe((0,0,0),[(-4.428,.373),(-2.25,3.464),(-1.628,3.891),(-.625,5.43),(.5,5.686),(.752,5.999),(1.472,5.318),(2.63,3.746),(3.188,3.2)],[W,BR,S,B,G,W,BR,C],20)
for k in range(12):
    a=k*pi/6
    p=(4.575*sin(a),4.575*cos(a),.821)
    cyl(p,.368,2.043,C,10,top=.198)
    orb((p[0],p[1],1.892),(.249,)*3,YL,8,4)
for s in LR:
    for j in (0,1,2):
        ring((0,s*(.731+j*.597),z),6.116-j*.313,.214,.281,[G,W,C][j],80,front)
    for j in range(8):
        ring((0,s*1.182,z),4.938,.364,.284,E,12,front,start=j*45+2,stop=j*45+41)
        ring((0,s*1.181,z),4.481,.094,.329,FR,12,front,start=j*45+1,stop=j*45+43)
part('Crucible',(0,0,z))
orb((0,0,z),(3.792,3.792,3.792),YL,32,18)
for s in LR:
    cyl((0,s*3.517,z),1.612,.741,F,40,front)
    disk((0,s*3.895,z),1.554,DAWN,front if s<0 else rot(90,0,180))
for k in range(7):
    a=pi*k/7
    ring((0,0,z),4.043,.136,.102,H,48,rot(z=180*k/7)@front)
part('Heliostats',(0,0,z))
for j in range(24):
    m=rot(y=j*15)
    p=V((0,0,z))+m@V((0,0,6.318))
    h=2.986 if j%3==0 else 1.782
    prism(p,[(-.437,-.113),(-.261,-.669),(.548,-.253),(.531,.487),(.518,h),(-.23,1.197)],.44,W if j%2 else C,m@front)
    beam(p+m@V((.435,0,.344)),p+m@V((.492,0,h)),.125,YL,.602)
    box(p,(.303,.712,.824),G,.091,m)
end()
begin('HeavenGate','Corona')
# Sightline on-axis deliberately hollow, with tall doors folded to the sides.
for s in LR:
    x=s*6.468
    lathe((x,0,0),[(-4,.24),(-1.369,1.356),(-.316,1.438),(.09,1.497),(.627,1.621),(.914,1.432),(2.813,1.161),(3.159,1.259),(3.395,1.149),(10.188,.817),(10.531,1.246),(10.845,1.144),(11.418,.984),(13.399,.688),(14.664,.087)],[C,R,BR,B,G,W,C,G,R,T,C,BR,G,H],12)
    for t in LR:
        box((x,t*.986,6.553),(.686,.363,5.888),BR,.157,r=.09,t=G)
        box((x,t*1.18,6.527),(.103,.069,5.056),YL,.02)
    for j in range(5):
        z=8.918+.394*j
        beam((x,0,z),(s*(9.664+.861*j),0,z+1.098+j*.454),.414,G if j%2 else E,.649)
        beam((x,.12,z-.241),(s*(9.552+.834*j),.12,z+.824+j*.454),.146,W,.711)
    for j in range(3):
        xx=s*(8.312+1.147*j);h=6.042-j*.71
        beam((xx,0,h),(xx,0,10.913+j*.437),.066,G)
        lantern((xx,0,h),1.176,YL if not j%2 else FR)
for r,t,c in [(6.089,.103,YL),(6.35,.172,G),(6.74,.261,R),(7.31,.148,C),(7.842,.081,G)]:
    ring((0,0,4.77),r,t,.39,c,64,front,start=-13,stop=193)
crestarch(6.626,4.77)
for j in range(-8,9):
    m=rot(y=7.5*j)
    p=V((0,0,4.77))+m@V((0,0,7.281))
    h=2.656 if j%4==0 else 1.22 if j%2 else 1.781
    beam(p,p+m@V((0,0,h)),.109,G,.31)
    orb(p+m@V((0,0,h)),(.144,)*3,HOT,8,4)
timepiece((0,0,11.347),1.261,DAWN)
end()


