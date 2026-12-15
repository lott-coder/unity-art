"""雁回岭、听潮埠人物造型，续章动作分件。"""
from ink import *
def m(a,x,y):return (round(a[0]+x),round(a[1]+y))
def direction(angle):return sin(radians(angle)),cos(radians(angle))
def headdress(q,c,x,y,v,p):
    cap,trim,belt,b,f=pal[c]
    def oval(xx,yy,w,h,col):q.oval(x+xx,y+yy,w,h,col)
    def box(xx,yy,w,h,col):q.box(x+xx,y+yy,w,h,col)
    def vertex(pts):return [(x+a,y+b) for a,b in pts]
    def l(col,*pts,w=1):q.l(col,*vertex(pts),w=w)
    def poly(col,*pts):q.poly(col,*vertex(pts))
    def pt(xx,yy,col):q.dot(x+xx,y+yy,col)
    if c=='LuoYan':
        # 霜鬓、墨青幞头、垂下的护耳和长须
        oval(-2,-7,6,4,pine[1]);box(-7,-9,12,5,pine[2])
        box(-5,-12,8,4,pine[3]);l(pine[4],(-5,-12),(2,-12),(4,-9))
        poly(pine[3],(-8,-4),(-6,-7),(6,-6),(8,-3),(4,-4),(-6,-2))
        l(sun[4],(-8,-4),(1,-6),(7,-5));box(1,-7,3,3,ember[3]);pt(2,-6,sun[5])
        l(pine[1],(-7,-6),(-13,-4),(-15,-4),w=3);l(pine[4],(-8,-7),(-15,-5))
        l(silver[4],(-7,-2),(-7,5),(-5,8),w=2)
        if v<3:
            t=(0,3,4)[v]
            poly(silver[2],(t-5,4),(t,6),(t+4,4),(t+3,9),(t-1,13),(t-2,10),(t-4,8))
            l(silver[4],(t-4,5),(t-1,7),(t-1,11),w=2)
            l(silver[5],(t-5,6),(t-1,4),(t+2,5),(t+4,6))
            for xx in ((-4,3) if not v else (0,6) if v==1 else (5,)):
                l(silver[4],(xx-1,-1),(xx+1,0))
    if c=='Courier':
        oval(-3,-8,4,3,tea[1]);l(tea[4],(-6,-9),(-4,-10),(-1,-10))
        poly(sun[3],(-9,-3),(-5,-7),(6,-5),(8,-2),(0,-3),(-8,0))
        l(sun[5],(-8,-3),(-4,-5),(6,-4));l(ember[3],(-7,-1),(2,-3),(7,-2))
        box(-10,-4,4,4,ember[2]);l(ember[4],(-9,-2),(-14,2),(-15,6),w=2)
        l(sun[4],(-8,-1),(-12,4),(-12,8),w=2)
        pt(-9,-3,pearl)
        if v<3:l(tea[1],(-6,-1),(-5,3),(-6,5))
    if c=='Guard':
        # 青铁盔、赤缨和白铁护颊
        poly(night[1],(-10,-1),(-7,-9),(-2,-12),(3,-11),(7,-7),(9,-1))
        poly(lapis[3],(-8,-3),(-6,-8),(-1,-11),(4,-9),(6,-4))
        poly(lapis[4],(-7,-4),(-4,-9),(-2,-9),(-4,-4))
        l(silver[4],(-10,-1),(-3,-3),(4,-3),(10,-2),w=2)
        l(night[2],(-9,0),(-1,-2),(8,-1))
        l(sun[4],(1,-10),(2,-4));box(0,-12,3,3,sun[3])
        poly(ember[2],(1,-12),(-2,-16),(-6,-17),(-11,-15),(-13,-11),(-8,-13),(-7,-11),(-4,-13))
        l(ember[4],(1,-13),(-4,-16),(-9,-15),(-11,-13),w=2);pt(-5,-16,sun[5])
        for z in ([-8,6] if v in (0,4) else [-7]):
            box(z,0,3,7,night[2]);box(z,1,1,5,silver[3]);pt(z+1,5,sun[4])
        if v>=3:
            box(-6,-1,12,7,lapis[1]);l(lapis[3],(-6,1),(4,1));l(lapis[3],(-6,4),(4,4))
        else:
            t=(0,2,4)[v]
            l(tea[1],(t-4,5),(t,6),(t+3,4),w=2)
    if c in ('QuYao','Singer'):
        star=c=='QuYao'
        oval(-3,-7,5,5,hair[1]);oval(-3,-9,4,3,hair[2]);l(hair[4],(-6,-9),(-4,-11),(-1,-10))
        if star:
            l(sun[3],(-11,-9),(-2,-6),(8,-9),w=2)
            for j,z in enumerate([-10,-6,-2,2,6]):
                h=-11-2*(2-abs(j-2))
                poly(sun[3],(z,-8),(z-2,h+1),(z,h-2),(z+2,h+1),(z+2,-8))
                l(sun[5],(z,-9),(z,h));pt(z,h-1,veil[4])
            oval(-2,-10,3,3,lilac[3]);oval(-2,-10,1,1,white)
            l(veil[4],(-7,-7),(-13,-13),(-15,-18),(-13,-19),(-11,-18))
            l(sun[4],(-7,-8),(-12,-14),(-13,-17))
            oval(-12,-17,1,1,lilac[4])
            l(veil[3],(-4,-10),(3,-16),(9,-16),(12,-14))
            l(sun[4],(-5,-9),(3,-14),(10,-15))
            l(lilac[4],(-8,-5),(-11,-5),(-12,0),(-10,5),(-13,12),w=2)
            for j in (-10,-8):
                l(sun[3],(j,-6),(j,1));box(j,2,1,3,pearl);pt(j,5,veil[5])
        else:
            l(lilac[4],(-10,-8),(-6,-6),(2,-6),(6,-4),w=2)
            for j in (-9,-6,-7):
                oval(j,-8-(j%2)*2,2,2,lilac[3]);pt(j,-9-(j%2)*2,pearl)
            l(ember[3],(-8,-5),(-10,3),(-13,6),w=2)
            l(lilac[5],(-7,-5),(-9,4),(-12,8))
            box(-6,-7,2,2,pearl)
        if v<3:
            t=(0,2,4)[v]
            if v<2:pt(t,0,red)
            if c=='Singer' and p['a']=='Sing':box(t-1,4,2,2 if p['i']%3 else 1,wine)
            else:box(t-1,5,2,1,rouge)
            l(b[1],(-6,-1),(-6,5),(-4,9),w=2);pt(-5,5,pearl)
            for z in ((-4,3) if v==0 else (0,6) if v==1 else (5,)):
                l(lilac[3],(z-1,0),(z+1,0));pt(z-1,4,ember[4])
def wardrobe(q,c,a,d,i,A,H,back,p):
    if c not in ('QuYao','Singer','LuoYan','Courier','Guard'):return
    r,t,u,b,f=pal[c]
    x,y=A;U,V=H;w=7 if c!='Guard' else 9
    L,P,B,D=q.l,q.poly,q.box,q.dot
    if c in ('QuYao','Singer'):
        q.new('披帛水袖',None)
        for side in (-1,1):
            end=side*(10+int(sin(p['time'])*2))+U
            P(r[2],(x+side*5,y+3),(x+side*10,y+6),(end+3*side,V+9),(end-4*side,V+7))
            L(r[4],(x+side*7,y+4),(end,V+6),(end+3*side,V+8),w=2)
            L(silk[5],(end+3*side,V+8),(end,V+9),(end-side*3,V+8))
            D(end,V+6,t[4])
        q.new('云肩与珠结',None)
        L(t[4],(x-8,y+1),(x-3,y+5),(x,y+6),(x+6,y+3),(x+8,y+1),w=2)
        L(pearl,(x-7,y+1),(x,y+5),(x+7,y+1))
        B(x-1,y+4,3,3,sun[3]);D(x,y+5,white)
        for j in (-7,-4,4,7):D(x+j,y+5-abs(j)//3,white)
        L(t[3],(U,V),(U-4,V+6),(U-2,V+10),w=2)
        D(U-2,V+8,pearl)
    if c=='Courier':
        q.new('红封邮囊')
        L(tea[1],(x+6,y+1),(U-6,V-3),w=4);L(sun[4],(x+6,y+1),(U-6,V-3))
        B(U-12,V-9,10,12,tea[2]);B(U-12,V-8,9,4,silk[3]);B(U-11,V-4,8,1,tea[1])
        B(U-9,V-5,3,4,ember[3]);D(U-8,V-4,sun[4])
        L(tea[2],(U-14,V-13),(U-14,V-3),w=3);B(U-15,V-14,3,2,sun[4])
    if c=='LuoYan':
        q.new('雁纹风领',None)
        P(silk[2],(x-12,y+2),(x-8,y-3),(x+7,y-4),(x+12,y+3),(x,y+8))
        for z in (-1,1):
            L(silk[4],(x,y+6),(x+z*5,y+1),(x+z*9,y-1),(x+z*11,y+2),w=3)
            L(silk[5],(x+z*5,y+2),(x+z*8,y))
            L(sun[3],(U+z*4,V+2),(U+z*6,V+6))
            D(U+z*7,V+5,pearl)
    if c=='Guard':
        q.new('雁门札甲',None)
        for j in range(3):
            uy=V-9+3*j
            L(night[1],(U-w+2,uy),(U,uy+1),(U+w-2,uy),w=3)
            L(lapis[3],(U-w+2,uy),(U,uy+1),(U+w-2,uy))
            for z in (-5,-2,2,5):D(U+z,uy,silver[4])
        B(U-1,V-2,3,2,sun[3])
        L(ember[4],(U,V),(U-5,V+6),w=2)
def special(q,c,a,d,i,hand,p,neck,test):
    yaw=views[d]
    if 'pole' in p:
        reach,h,tilt=p['pole']
        sx,cs=direction(yaw)
        dx=sx*cos(radians(tilt));dy=-sin(radians(tilt))+cs*.48
        if d in ('S','N'):
            dx=.59 if not test else .03
            dy=.57*cs-sin(radians(tilt))
        if dy<-.76:dy=-.76
        if dy>.5:dy=.5
        z=(X+round(reach*sx-7*cs),Y-round(h)+round(cs*reach*.5))
        p['vec']=(dx,dy);hand[:]=z,m(z,-17*dx,-17*dy)
    if 'short' in p:
        sx,cs=direction(yaw+p['yaw'])
        if abs(sx)<.74:
            hand[0]=m(hand[0],-10 if cs>0 else 10,0)
    if c in ('Courier','LuoYan','QuYao') and a in ('Deliver','Receive','Teach') and d in ('N','NE'):
        hand[:]=[m(x,11,3) for x in hand]
    if 'turn' in p:
        n=[0,.15,.43,.74,.92,1,1,1,1,.85,.44,0][i]
        width=[6,6,6,6,5,3,1,-3,-6,-6,-6,-6][i]
        mid=m(neck,(5+10*n)*(1 if d not in ('S','N') else .6),9-12*n)
        hand[:]=m(mid,-width,0),m(mid,width,-1)
        p['pivotLamp']=mid
    if a=='FinalWind' and i>=4 and d in ('NE','SE'):
        hand[0]=m(hand[0],-11,-4);hand[1]=m(hand[1],8,1)
    if a in ('WaterStep','WindStep') and 2<=i<=5:
        sx,cs=direction(yaw)
        if a=='WindStep':
            hand[0]=m(neck,(16-abs(i-3)*2)*(1 if cs>=0 else -1),[-5,-10,-8,-4][i-2])
            hand[1]=m(neck,-13*(1 if cs>=0 else -1),4)
        else:
            hand[0]=m(neck,-15,1)
            hand[1]=m(neck,10,9)
    if a=='Reunion' and d in ('SE','NE'):
        hand[0]=m(hand[0],-3,0);hand[1]=m(hand[1],3,-2)
    if a=='Wait' and i in (1,2,3):
        hand[0]=m(neck,12 if d!='S' else -9,-13 if i==2 else -10)
    if a in ('FinalWind','FinalAttack') and d in ('S','N'):
        span=(7+min(10,2*i)) if a=='FinalWind' else 10
        hand[:]=(X-span,hand[0][1]),(X+span,hand[1][1])
    if a=='Reunion' and d=='E':
        hand[0]=m(hand[0],3,0);hand[1]=m(hand[1],-4,1)
def gesture(q,c,a,d,i,hand,neck,p,anchors,back,test,under=False):
    if under!=back and ('pole' in p or 'short' in p):return
    if under and 'pole' not in p and 'short' not in p:return
    L,P,O,D,B=q.l,q.poly,q.oval,q.dot,q.box
    Z=hand[0]
    if 'pole' in p:
        q.new('长枪 · 绯缨')
        dx,dy=p['vec']
        def at(n,s=0):return m(Z,n*dx-dy*s,n*dy+dx*s)
        L(tea[1],at(-32),at(31),w=3);L(silk[4],at(-31,-1),at(29,-1))
        L(sun[3],at(-32,-1),at(-32,1),w=2)
        P(moon[3],at(27,0),at(31,-3),at(44,0),at(31,3))
        P(white,at(30,0),at(44,0),at(31,3))
        L(glint,at(30,-1),at(43,0))
        P(ember[2],at(30,-1),at(22,-1),at(16,5),at(22,4),at(26,2))
        L(ember[4],at(28),at(22,3),at(17,7),w=2)
        L(ember[3],at(28),at(24,6),at(20,8));O(*at(29,0),2,2,sun[3]);D(*at(29,-1),sun[5])
        anchors.update(tip=at(44),butt=at(-32))
        if not back:
            for pos in hand:
                O(*pos,2,2,skin[2]);B(pos[0]-1,pos[1]-1,3,2,skin[4]);D(*m(pos,-1,-1),skin[5])
    if 'short' in p:
        q.new('匕首 · 绀穗')
        rot=p['short'];theta=views[d]+p['yaw']
        xdir,cs=direction(theta)
        dx=xdir*cos(radians(rot));dy=-sin(radians(rot))+cs*.42*cos(radians(rot))
        if abs(dx)<.46:dx=(-1 if cs>=0 else 1)*.52
        def at(n,s=0):return m(Z,n*dx-dy*s,n*dy+dx*s)
        P(lapis[2],at(2,-2),at(8,-2),at(13,-4),at(10,0),at(3,2))
        L(white,at(3,2),at(10,0),at(13,-4),w=2);L(veil[4],at(4,-1),at(11,-2))
        L(sun[4],at(3,-2),at(3,2),w=2)
        L(lilac[3],at(-2),at(-6,2),at(-8,1),w=2)
        anchors['tip']=at(13,-4)
    if 'turn' in p:
        anchors['lamp']=p['pivotLamp']
    if a=='Wait' and c=='LuoYan':
        x,y=hand[1]
        q.new('候信 · 朱绳')
        L(ember[3],(x,y),(x+4,y+3),(x+4,y+9),w=2)
        O(x+4,y+6,2,2,sun[3]);D(x+4,y+5,pearl)
    if a=='Reunion':
        q.new('迎亲 · 展掌',None)
        for z,(x,y) in enumerate(hand):
            if back and abs(x-neck[0])<9:continue
            B(x-2,y-1,5,3,skin[3])
            for dx in (-2,0,2):
                L(skin[4],(x+dx,y),(x+dx,y-3+abs(dx)//2))
            D(x,y-2,skin[5])
    if c=='Courier' and a not in ('Run','Deliver') or p.get('letter'):
        q.new('家书 · 一枚朱印')
        x,y=Z
        if a=='Deliver' or a=='Receive':x,y=map(round,[(hand[0][0]+hand[1][0])/2,(hand[0][1]+hand[1][1])/2])
        B(x-5,y-6,11,7,linen[3]);B(x-5,y-6,11,6,pearl)
        L(silk[3],(x-5,y-6),(x,y-2),(x+5,y-6));B(x-1,y-4,3,3,rouge);D(x,y-4,red)
        anchors['letter']=(x,y-3)
    if c=='QuYao' and a in ('Teach','Idle','Talk'):
        q.new('绛纱折扇')
        x,y=Z;side=1 if x>=X else -1
        radii=[-18,0,19,39,60,79,101]
        fan=[(round(x+side*sin(radians(k))*12),round(y-cos(radians(k))*11)) for k in radii]
        P(lilac[2],Z,*fan);L(lilac[4],*fan,w=3);L(pearl,*fan)
        for j,point in enumerate(fan):
            if j%2==0:L(sun[3],Z,point)
        O(x,y,1,1,sun[4]);anchors['fan']=fan[3]
    if c=='Singer' and a=='Sing':
        q.new('流云长袖')
        x,y=hand[1];u,v=hand[0];sgn=1 if x>=neck[0] else -1
        w=int(4*sin(p['time']))
        P(silver[3],(x-2,y+1),(x+3,y),(x+sgn*7,y+8),(x+sgn*(12+w),y+11),(x+sgn*(9+w),y+16),(x,y+10))
        L(silver[5],(x+1,y+1),(x+sgn*5,y+8),(x+sgn*(11+w),y+12),w=3)
        L(veil[4],(x,y+3),(x+sgn*3,y+9),(x+sgn*(10+w),y+14))
    if c=='LuoYan' and a=='Teach':
        x,y=Z
        q.new('木简')
        B(x-3,y-5,7,6,silk[3]);B(x-3,y-4,7,3,silk[5]);B(x-1,y-5,2,6,rouge)
        anchors['book']=(x,y-2)
