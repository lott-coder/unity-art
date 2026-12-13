# Passenger and track equipment.
def post(h,w=1):
    lathe((0,0,0),[(0,.42),(.07,.46),(.13,.46),(.18,.39),(.21,.365),(.58,.286),(.64,.32),(.69,.28),(.78,.157),(h-.27,.134),(h-.18,.23),(h-.1,.24),(h-.05,.32),(h,.315)],[S,B,G,W,R,C,G,BR,SE,C,G,B,C],12,dx=w,dy=w)
    for i in range(4):
        a=i*pi/2;box((cos(a)*.149*w,sin(a)*.149*w,h*.5+.24),(.034,.035,h-1.1),G)
def timepiece(p,r,c=CLOCK):
    x,y,z=p
    cyl(p,r,.36,B,48,front)
    for s in LR:
        ring((x,y+s*.196,z),r*1.013,r*.093,.103,G,48,front)
        disk((x,y+s*.19,z),r*.943,c,front if s<0 else rot(90,0,180))
        for h,a,k in [(.51,-.72,R),(.77,1.61,I)]:
            beam((x,y+.243*s,z),(x+r*h*sin(a),y+.243*s,z+r*h*cos(a)),r*.071,k)
        cyl((x,y+.285*s,z),r*.094,.093,H,10,front)
begin('CheckpointClock','Signals')
post(1.887)
timepiece((0,0,2.482),.728)
for s in LR:
    for j,c in enumerate((G,E,F)):
        beam((s*.659,0,2.51-j*.116),(s*(1.192-j*.123),0,2.773-j*.189),.096,c,.176)
    orb((.214*s,0,3.206),(.085,.074,.105),G)
cyl((0,0,3.22),.161,.178,C,8);orb((0,0,3.414),(.142,.142,.166),L)
end()
begin('StationLamp','Signals')
post(2.274,.85)
for h,w,l,c in [(2.29,.612,.104,W),(2.39,.536,.112,G),(3.068,.701,.095,G),(3.146,.807,.103,R)]:
    box((0,0,h),(w,w,l),c,.08,r=.013,t=C)
for s in LR:
    for t in LR:box((s*.216,t*.216,2.74),(.038,.038,.64),BR)
lathe((0,0,3.17),[(0,.52),(.162,.241),(.208,.175),(.305,.082),(.47,.017)],[W,C,W,G],8)
for a,c in [('On',YL),('Off',GL)]:
    part(a,(0,0,2.73))
    box((0,0,2.733),(.445,.445,.589),c,.03)
    for s in LR:box((0,s*.23,2.732),(.038,.014,.626),BR)
    cyl((0,0,.432),.341,.062,L if a=='On' else SE,12)
end()
begin('SwitchLever','Signals')
box((0,0,.068),(.967,1.25,.136),B,.136,r=.037,t=G)
box((0,0,.224),(.71,.913,.298),R,.095,r=.039,t=F)
for s in LR:
    cyl((s*.249,0,.371),.324,.197,BR,20,side)
    cyl((s*.368,0,.371),.247,.059,G,20,side)
    cyl((s*.426,0,.371),.147,.076,S,12,side)
    for j in LR:bolt((s*.366,j*.444,.129))
    box((0,s*.539,.149),(.605,.085,.043),L if s<0 else YL)
part('Handle',(0,0,.371))
cyl((0,0,.371),.16,.504,I,16,side)
beam((0,0,.371),(0,-.415,1.272),.109,E)
beam((0,-.265,.947),(0,-.417,1.284),.131,G)
cyl((0,-.414,1.271),.128,.514,R,16,side)
for s in LR:
    cyl((s*.265,-.414,1.271),.134,.066,G,16,side)
    cyl((s*.309,-.414,1.271),.088,.038,L,16,side)
end()
begin('ShutterGate','Signals')
for s in LR:
    x=3.11*s
    box((x,0,2.61),(.566,.789,5.31),B,.123,r=.097,t=G)
    for z,w,h,c in [(.29,.921,.651,R),(.66,.813,.107,G),(4.81,.742,.41,WD),(5.22,.91,.326,G)]:
        box((x,0,z),(w,w,h),c,.119)
    for t in LR:box((x,t*.4,2.659),(.079,.045,3.41),YL)
box((0,0,5.54),(7.499,1.031,.51),R,.123,r=.093,t=G)
for s in LR:
    box((0,s*.465,5.41),(5.81,.131,.06),YL)
    panel((0,s*.569,5.648),1.27,1.27,CREST,front if s<0 else rot(90,0,180))
for s in LR:
    x=s*1.456
    part('Left' if s<0 else 'Right',(x,0,2.612))
    box((x,0,2.597),(2.905,.23,5.179),W,.05,r=.046,t=G)
    for j in range(7):
        box((x,0,.426+.696*j),(2.681,.291,.636),R if j%2 else U,.043,r=.033,t=F)
    for j in LR:
        box((x+j*1.32,0,2.597),(.13,.39,5.104),C,.04)
        for k in range(3):
            for t in LR:
                beam((s*(.317+k*.406),j*.19,2.61),(s*(1.257+k*.406),j*.19,2.61+t*1.207),.116,G if k==0 else E,.068)
        box((s*.074,j*.206,2.597),(.083,.035,4.397),YL)
    hit((x,0,2.59),(2.911,.288,5.18),'Barrier',g.name)
end()
begin('SouvenirTicket','Signals')
box((0,0,1.18),(1.039,.065,.588),G,.019,r=.016,t=HOT)
for s in LR:
    panel((0,s*.035,1.18),1.014,.566,TICKET,rot(90,0,180) if s>0 else front)
    for j in LR:bolt((j*.436,s*.036,1.182),.027,C,front)
end()
begin('WindPad','Signals')
lathe((0,0,0),[(0,1.71),(.078,1.773),(.164,1.702),(.184,1.534)],[S,C,B],32)
for i in range(12):
    a=i*pi/6
    ring((0,0,.199),1.661,.095,.052,L if i%3 else G,6,start=i*30+2,stop=i*30+28)
    if i%3==0:
        for j in range(2):
            chevron(1.821*cos(a),1.821*sin(a),.049+j*.007,.36-j*.107,.118,M if j else L,i*30-90)
part('Rotor',(0,0,.192))
disk((0,0,.193),1.469,FAN)
ring((0,0,.201),.526,.046,.036,L)
end()
begin('LightBridge','Signals')
part('Span')
hit((0,0,-.13),(4,10,.26),'Floor','Span')
for s in LR:
    box((s*1.93,0,-.093),(.14,10,.18),L,.03)
    box((s*1.761,0,-.038),(.038,10,.088),Q)
for i in range(16):
    y=-4.688+i*.625
    box((0,y,-.081),(3.714,.583,.148),[SE,J,SE,DP][i%4],.126,r=.036,t=L)
    for s in LR:
        box((s*1.412,y,-.002),(.385,.045,.022),L if i%4 else Q,.014)
    if i%4 in (0,1):chevron(0,y-.211,.007,.813,.102,L if i%4 else Q)
end()
begin('FinishBell','Signals')
for s in LR:
    x=s*.842
    box((x,0,1.41),(.171,.287,2.85),R,.059)
    for z,c in [(.121,B),(.31,G),(2.21,C),(2.61,G),(2.81,W)]:box((x,0,z),(.335,.419,.166),c,.058)
    beam((x,0,2.151),(s*.288,0,2.658),.093,C)
    box((x,0,.056),(.45,.862,.111),S,.055)
box((0,0,2.676),(2.28,.33,.2),R,.055,r=.041,t=G)
for s in LR:beam((0,0,3.046),(s*1.333,0,2.759),.13,WD,.401)
orb((0,0,3.147),(.118,.118,.151),G)
part('Bell',(0,0,2.571))
lathe((0,0,0),[(1.397,.62),(1.462,.642),(1.51,.553),(1.628,.514),(1.678,.497),(2.08,.42),(2.257,.354),(2.371,.23),(2.4,.103),(2.575,.104)],[C,G,H,G,C,H,G,C,BR],28)
for z,r,c in [(1.548,.556,E),(1.786,.493,G),(2.088,.432,BR)]:ring((0,0,z),r,.067,.039,c,28)
orb((0,0,1.357),(.128,.128,.149),BR);cyl((0,0,.942),.031,.652,E,8)
lathe((0,0,.412),[(0,.109),(.171,.058),(.196,.083),(.277,.043)],[F,G,C],8)
for s in LR:disk((0,s*.494,1.944),.169,DAWN,front if s<0 else rot(90,0,180),24)
end()
# Inward shell. Longitude zero looks along local +Z in Unity.
for sky in ['Harbor','Cloud','Corona','Sunrise']:
    begin('Sky'+sky,'Firmament')
    part('Horizon',mat=material(sky,True))
    n=96;m=48
    vs=[];fs=[];uvs=[]
    for j in range(m+1):
        v=pi*(j/m-.5)
        for i in range(n+1):
            u=2*pi*(i/n-.5)
            vs.append((328*cos(v)*sin(u),328*cos(v)*cos(u),328*sin(v)))
    for j in range(m):
        for i in range(n):
            a=i+j*(n+1);b=a+n+1
            fs.append([a,a+1,b+1,b]);uvs.append([(i/n,j/m),((i+1)/n,j/m),((i+1)/n,(j+1)/m),(i/n,(j+1)/m)])
    g.add(vs,fs,-1,uvs=uvs);end()


