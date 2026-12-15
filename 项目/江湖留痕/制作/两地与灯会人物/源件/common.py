"""栖灯渡，像素动画逐拍原稿。所有坐标为本地像素，f 朝前、h 离地、s 朝自身侧方。"""
from math import sin,cos,radians,pi
names=dict(Hero='陆青崖',XiaoMan='小满',Shen='沈照',Lu='阿芦',Kin='寻亲人',Vendor='灯市摊主',Yan='燕九',Black='黑衣客',Feng='封七')
views=dict(S=0,SE=45,E=90,NE=135,N=180)
fight=('Hero','XiaoMan','Yan','Black','Feng')
def listcuts(c):
    # number, nominal seconds, loop, visual accent frames
    a=dict(Idle=(8,1.6,1,[]),Walk=(8,.64,1,[0,4]),Talk=(6,1.2,1,[2]))
    if c in fight:a.update(Run=(8,.354,1,[0,4]),Hit=(5,.27,0,[0]),Down=(8,.55,0,[4,7]))
    if c in ('Hero','XiaoMan'):a.update(Jump=(8,.44,0,[1,6]),Dash=(6,.28,0,[2]),Turn=(5,.22,0,[2]))
    if c=='Hero':
        for i in ('1','2','3',''):
            a['Sword'+i if i else 'ToSword']=(7,.21,0,[2])
            a['Saber'+i if i else 'ToSaber']=(9,.33,0,[3])
        a['Ultimate']=(14,.58,0,[5,9])
        a['ReadySword']=a['ReadySaber']=(8,1.6,1,[])
    if c=='XiaoMan':a['Gather']=(10,.6,0,[4,6])
    if c=='Shen':a['Lamp']=a['Hang']=(10,1.52,0,[6])
    if c=='Kin':a['Seek']=(8,1.6,0,[3])
    if c=='Lu':a['Oar']=(8,.45,0,[3])
    if c in ('Yan','Black','Feng'):
        a.update(Wind=(7,dict(Yan=.65,Black=.8,Feng=.94)[c],0,[6]),Attack=(6,.27,0,[0]),Break=(8,1.08,0,[0,3]))
        if c=='Black':a.update(WindStep=(7,.8,0,[6]),AttackStep=(6,.27,0,[0]))
    return a

# hips sink, forward lean, forward weight, stance half length, main wrist forward and height, blade angle, body twist
stroke={
'Sword1': [(2,0,-2,6,0,21,84,-38),(4,1,-3,8,-2,23,18,-56),(5,6,4,12,21,23,1,14),(4,5,5,12,20,23,-3,22),(3,4,3,10,16,22,-8,18),(2,2,2,8,11,21,-19,8),(1,1,0,6,7,20,-29,0)],
'Sword2': [(3,1,-2,7,5,14,-43,28),(5,2,-2,9,10,10,-21,44),(3,4,4,11,19,21,22,-5),(1,4,4,10,16,30,50,-37),(0,3,2,9,10,33,81,-45),(1,2,1,7,8,28,36,-20),(1,1,0,6,7,20,-29,0)],
'Sword3': [(3,0,-3,7,0,32,106,-42),(5,2,-1,9,7,34,76,-23),(5,6,5,13,20,23,-19,18),(6,6,5,13,19,17,-28,34),(5,5,3,12,15,16,-30,22),(3,3,2,9,10,18,-30,8),(1,1,0,6,7,20,-29,0)],
'ToSword':[(4,1,-2,7,-6,15,-150,64),(5,0,-3,9,-3,18,-170,50),(4,6,5,12,20,21,9,-8),(3,5,4,12,18,24,16,-22),(2,4,3,10,16,26,17,-17),(1,3,1,8,10,24,0,-7),(1,1,0,6,7,20,-29,0)],
'Saber1':[(2,0,-2,6,-3,20,142,-70),(4,-1,-3,8,-6,24,151,-90),(5,1,-1,10,3,26,116,-65),(6,5,4,13,19,21,4,12),(6,6,5,13,17,18,-6,58),(5,5,4,12,11,18,-12,94),(4,4,3,11,7,18,-21,78),(3,3,1,8,7,19,-23,36),(1,1,0,6,7,20,-29,0)],
'Saber2':[(3,1,-1,7,-3,17,-146,66),(5,0,-2,9,-5,20,-161,96),(6,1,-2,10,3,18,-49,70),(5,5,4,13,19,21,10,0),(4,5,4,13,16,25,21,-53),(2,4,3,11,10,29,41,-89),(2,3,2,10,8,29,46,-57),(2,2,1,8,9,24,11,-32),(1,1,0,6,7,20,-29,0)],
'Saber3':[(4,0,-3,7,-3,26,148,-50),(5,-1,-3,9,-3,35,112,-42),(2,1,0,11,9,37,72,-50),(6,6,4,13,20,19,-14,9),(7,7,5,14,19,14,-20,32),(7,6,4,14,15,13,-15,58),(5,5,3,11,10,16,-23,47),(3,3,1,8,8,18,-23,25),(1,1,0,6,7,20,-29,0)],
'ToSaber':[(3,1,-2,7,7,24,73,65),(4,0,-2,8,-5,29,126,114),(5,1,0,10,-6,25,175,163),(6,5,4,13,19,21,3,343),(6,5,4,13,15,18,-9,385),(5,4,4,12,11,17,-13,426),(4,3,2,10,8,20,-20,407),(3,2,1,8,8,20,-23,383),(1,1,0,6,7,20,-29,360)],
'Ultimate':[(3,1,-1,6,5,21,67,0),(5,2,-2,8,2,28,94,-25),(7,1,-2,11,-5,28,142,-60),(5,0,-1,11,-6,29,136,-99),(1,2,1,10,7,34,61,-58),(3,5,4,13,20,26,14,0),(4,5,4,13,17,25,0,66),(3,3,2,11,14,23,4,158),(2,3,1,11,15,24,6,263),(5,6,5,14,20,20,-9,355),(6,6,5,14,17,17,-18,404),(5,4,3,12,11,19,-15,442),(3,2,2,9,9,21,-9,397),(1,1,0,6,7,20,-29,360)]
}
def pose(c,a,i):
    def k(*v):return v[i]
    def pair(x,h,s=5):return (x,h,-s),(x,h,s)
    time=i/listcuts(c)[a][0]*2*pi
    sink=0; lean=1; shift=0; spread=4; stance=3; yaw=0; blade=None; wave=0; blink=False; gaze=0
    feet=None; hands=None; jump=0; fall=0; prop=None; step=False
    if c=='Feng':stance=7;spread=6;lean=2
    if c=='Black':lean=3;stance=6;sink=2
    if c in ('Shen','Kin'):stance=2;spread=3
    if a in ('Idle','Talk'):
        sink+=k(0,0,-1,-1,-1,0,0,0) if a=='Idle' else k(0,-1,0,1,0,0)
        blink=i==(6 if a=='Idle' else 4)
        wave=1
        if a=='Talk':
            gaze=k(0,-4,0,7,5,0)
            hands=((k(3,6,10,10,7,4),k(18,22,25,24,22,18),-6),(4,18,5))
        if c=='Yan' and a=='Idle':hands=((5,22-sink,-7),(6,23-sink,7))
    elif a in ('Walk','Run'):
        step=True;run=a=='Run';wave=7 if run else 3
        lean+=4 if run else 1
        sink+=([1,3,1,-1]*2 if run else [0,1,0,-1]*2)[i]
        # leg touches 0, travels back on support, lifts at toe-off and recovers
        foot=[(7,0),(0,0),(-7,0),(-10,4),(-7,8),(-2,10),(5,7),(10,3)] if run else [(7,0),(4,0),(1,0),(-2,0),(-5,0),(-6,2),(-1,4),(4,2)]
        arm=[(-7,22),(-5,20),(3,19),(10,23),(13,26),(11,25),(5,23),(-3,21)] if run else [(-4,18),(-4,17),(1,16),(5,18),(8,20),(7,19),(4,17),(-1,17)]
        feet=(*foot[i],-3),(*foot[(i+4)%8],3)
        hands=(*arm[i],-6),(*arm[(i+4)%8],6)
        yaw=-cos(time-.5)*(16 if run else 9)
    elif a in ('Dash','Jump','Turn'):
        if a=='Jump':
            sink=k(4,1,0,0,0,0,6,2);lean=k(4,6,5,3,3,5,6,3);wave=k(2,5,8,9,8,6,6,3)
            feet=((k(6,8,10,9,7,9,10,6),k(0,5,10,12,9,4,0,0),-4),(k(-6,-8,-10,-8,-9,-8,-8,-6),k(0,0,4,8,8,5,0,0),3))
            hands=((k(-3,6,10,11,8,7,3,3),k(19,28,33,32,29,22,16,16),-8),(-6,20,9))
        elif a=='Dash':
            sink=k(4,6,7,6,4,2);lean=k(3,8,10,9,6,3);shift=k(-2,0,2,3,3,1);wave=k(4,8,11,11,9,5)
            feet=((k(5,5,7,9,11,8),k(0,3,5,3,0,0),-3),(-11,k(0,0,4,5,3,0),3))
            hands=((-6,18,-9),(k(7,11,16,15,10,6),k(22,20,20,18,18,18),5))
        else:
            sink=k(1,3,5,3,1);yaw=k(156,103,65,27,0);gaze=k(-42,-31,-20,-8,0);lean=k(3,2,2,4,5)
            wave=7;feet=((7,k(6,7,6,4,2),-5),(-6,k(5,4,3,3,4),5))
            hands=pair(3,22,12)
    elif a in ('ReadySword','ReadySaber'):
        sink=k(2,2,1,1,1,2,2,2);wave=2;stance=6;lean=2
        hands=((9,21-sink,-6),(0,20-sink,8))
        blade=(k(-25,-26,-26,-25,-24,-24,-24,-25),0,a[5:])
    elif a in stroke:
        sink,lean,shift,stance,w,h,angle,yaw=stroke[a][i]
        wave=8 if i<listcuts(c)[a][0]-2 else 4
        spin=a in ('Ultimate','ToSaber')
        wx=yaw if (spin and i in ((6,7,8) if a=='Ultimate' else (1,2))) else yaw*.32
        if wx>100 and yaw>=343:wx=(yaw-360)*.32
        blade=(angle,wx,('Saber' if ('Saber' in a)^(i==0 and a.startswith('To')) else 'Sword'))
        hands=((w,h,-4),(-5 if w>10 else 7,24-sink,9 if w>10 else 6))
        yaw=wx if spin and abs(wx)>50 else wx*1.4
        if a=='Ultimate' and 4<=i<=10:
            hands=(hands[0],(-10,25,12))
            if i in (4,5,6):
                sink,lean,shift=(2,2,1) if i==4 else (0,2,2)
                hands=((12,36 if i==5 else 32,-6),(-10,26,11))
                feet=((9,10 if i==5 else 7,4),(-7,0,-4))
                blade=(47 if i==5 else 51 if i==4 else 25,wx,'Sword')
    elif a=='Gather':
        sink=k(1,3,5,2,0,0,4,5,3,1);wave=5
        hands=pair(k(5,6,5,4,8,10,11,8,6,5),k(20,16,16,28,34,32,25,22,20,18),k(4,9,14,15,12,7,2,1,3,5))
        lean=k(1,2,3,0,-1,0,4,4,3,1);stance=7
    elif a in ('Wind','WindStep','Attack','AttackStep'):
        boss=c=='Feng';fist=c=='Yan'; high=a.endswith('Step')
        wave=4
        if a.startswith('Wind'):
            f=k(0,.22,.48,.72,.91,1,1)
            sink+=round((6 if boss else 4)*f);lean+=round((-2 if fist else 1)*f);shift=-round(f*3);stance+=round(4*f)
            yaw=round((-38 if high or fist else 22)*f)
            def stretch(x,h,s):return (round(3+(x-3)*f),round(18+(h-18)*f),round((6+(abs(s)-6)*f)*(1 if s>0 else -1)))
            if boss:hands=(stretch(-3,42,-14),stretch(7,37,13))
            elif fist:hands=(stretch(-5,31,-10),stretch(12,23,5))
            elif high:hands=(stretch(-11,33,-14),stretch(9,38,10));feet=((8,10*f,5),(-5,0,-4))
            else:hands=(stretch(-7,34,-8),stretch(10,16,8))
            gaze=-yaw*.7
        else:
            sink+=k(5,6,5,3,2,1);lean+=k(6,6,5,3,2,1);shift=k(5,5,4,3,2,1);stance=k(13,13,11,9,8,6);wave=7-i
            yaw=k(15,22,23,18,10,3)
            w=k(21,20,16,11,7,5)
            if boss:hands=pair(w,k(16,12,12,15,17,18),7)
            elif fist:hands=((w,k(25,24,23,20,19,18),-3),(6,23,6))
            elif high:hands=((w,20,-4),(-7,23,10));feet=((12,k(4,2,0,0,0,0),-4),(-9,0,4))
            else:hands=((w,k(15,13,15,18,18,18),-4),(4,24,9))
    elif a=='Hit':
        shift=k(-3,-3,-2,-1,0);lean=k(-5,-4,-1,1,1);blink=i<2;wave=3
        sink+=k(0,2,3,1,0);hands=pair(6,k(25,24,20,19,18),6)
    elif a in ('Break','Down'):
        blink=True;wave=3;down=a=='Down';stance=8
        shift=k(-4,-5,-4,-3,-2,-2,-1,0);lean=k(-8,-6,-2,4,6,6,4,2)
        sink=k(0,3,7,10,10,10,9,6);fall=k(0,0,0,2,4,4,3,1)
        hands=pair(k(1,-3,3,9,10,10,9,6),k(32,26,12,5,4,4,7,10),k(14,14,12,8,8,7,7,6))
        if down and i>=3:
            fall=[4,9,12,13,13][i-3];lean=[7,10,11,12,12][i-3];shift=-4
            hands=((12,3,-7),(7,2,6));feet=((1,0,-4),(-11,1,4))
    elif a in ('Lamp','Hang'):
        sink=k(1,2,2,1,0,-1,-1,0,1,1);wave=2;lean=k(1,2,2,2,3,4,4,3,2,1)
        hands=((k(5,6,9,10,11,11,11,12,11,10),k(19,19,21,24,28,32,36,35,32,28),-7),(8,k(18,17,16,19,21,24,26,25,22,20),5))
    elif a=='Seek':
        hands=((k(4,7,8,9,9,8,7,4),k(18,24,32,36,36,34,24,18),-5),(6,23,4))
        gaze=k(0,5,10,17,0,-17,-8,0);lean=3
    elif a=='Oar':
        lean=k(1,-1,1,5,6,5,3,1);sink=k(1,3,4,5,5,3,2,1);stance=9
        hands=((k(4,-2,4,12,13,11,8,4),k(24,30,31,23,18,19,21,24),-6),(6,18,5))
    if not feet:feet=((stance,0,spread),(-stance,0,-spread))
    if not hands:hands=((3,17-sink,-6),(1,18-sink,6))
    if c=='Shen' and a not in ('Lamp','Hang'):hands=((6,19-sink,-8),hands[1])
    if c=='Lu' and a!='Oar':hands=((5,23-sink,-8),hands[1])
    if c=='Kin' and a!='Seek':hands=(hands[0],(6,22-sink,4))
    return locals()
