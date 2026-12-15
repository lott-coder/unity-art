"""续章动作原稿。以首案局部坐标、相位和手型为基础，保留独立时序。"""
from common import *
from common import pose as old
names=dict(Hero='陆青崖',LuoYan='罗雁',Courier='送信人',Guard='守关追兵',QuYao='曲遥',Singer='歌者',Kin='寻亲人',Black='黑衣客',Feng='封七',Shen='沈照')
def listcuts(c):
    daily=dict(Idle=(8,1.6,1,[]),Walk=(8,.64,1,[0,4]),Talk=(6,1.2,1,[2]))
    if c=='Hero':
        return dict(Spear=(11,.42,0,[4,5]),Dagger=(13,.48,0,[7,10]),ReadySpear=(8,1.6,1,[]),ReadyDagger=(8,1.6,1,[]),
                    WindStep=(8,.44,0,[1,3,6]),WaterStep=(8,.44,0,[1,4,6]),Learn=(9,1.35,0,[4]))
    if c=='Guard':
        daily.update(Run=(8,.42,1,[0,4]),Wind=(7,.80,0,[6]),Attack=(6,.27,0,[0]),Hit=(5,.27,0,[0]),Break=(8,1.08,0,[0,3]),Down=(8,.55,0,[4,7]),Pushed=(7,.38,0,[1]))
    if c=='Black':return dict(Pushed=(7,.38,0,[1]))
    if c=='Shen':return dict(TurnLamp=(12,1.8,0,[3,6,10]))
    if c=='Feng':return dict(FinalWind=(9,.94,0,[5,8]),FinalAttack=(7,.27,0,[0,1]))
    if c in ('LuoYan','QuYao'):daily['Teach']=(9,1.35,0,[4])
    if c=='LuoYan':daily.update(Wait=(8,1.8,1,[2,6]),Receive=(8,1.2,0,[3]))
    if c=='Courier':daily.update(Deliver=(8,1.2,0,[3]),Run=(8,.43,1,[0,4]))
    if c=='Singer':daily['Sing']=(10,1.8,1,[3,7])
    if c=='Kin':daily=dict(Wait=(8,1.8,1,[2,6]))
    if c in ('Kin','Singer','QuYao'):daily['Reunion']=(9,1.8,0,[4,7])
    return daily
def pose(c,a,i):
    def v(*x):return x[i]
    base={'Guard':'Black','LuoYan':'Vendor','QuYao':'Vendor','Courier':'Hero','Singer':'Vendor'}.get(c,c)
    if a in ('Walk','Talk','Idle','Run','Wind','Attack','Hit','Break','Down'):
        z=old(base,a,i);z['c']=c
        if c=='Guard' and a in ('Wind','Attack'):
            if a=='Wind':
                t=[0,.3,.56,.78,.93,1,1][i]
                z.update(hands=((4-10*t,20+8*t,-7-t*4),(5+4*t,19+5*t,7)),yaw=round(t*-25),lean=2-t*2)
            else:z.update(hands=((v(19,18,15,11,8,5),v(24,22,19,18,17,17),-5),(2,23,7)))
        if c=='Courier' and a in ('Idle','Talk'):z.update(hands=(z['hands'][0],(5,21-z['sink'],5)))
        if c in ('QuYao','Singer','LuoYan') and a=='Idle':z.update(hands=((4,19-z['sink'],-6),(6,22-z['sink'],5)))
        return z
    z=old(base,'Idle',i%8)
    time=i/listcuts(c)[a][0]*2*pi;z.update(a=a,i=i,c=c,blink=False,time=time,sink=0,wave=2)
    def stage(down,tilt,weight,stance,yaw,hands,wind=3,look=0):
        z.update(sink=down,lean=tilt,shift=weight,feet=((stance,0,5),(-stance,0,-5)),yaw=yaw,hands=hands,wave=wind,gaze=look)
    if a in ('Spear','ReadySpear'):
        if a=='ReadySpear':
            stage(round(2+sin(time)),2,0,6,-6,((10,22,-5),(-4,18,5)),2)
            z.update(pole=(12,22-round(sin(time)),23))
        else:
            # 分离腰部前送、低重心冲刺和脚跟制动
            stage(v(2,4,6,6,5,5,6,7,5,3,2),v(2,0,-2,5,8,9,8,6,4,3,2),v(-1,-3,-4,0,5,6,5,4,2,1,0),
                v(6,8,10,12,14,14,13,12,10,8,6),v(-6,-18,-22,-9,4,4,9,13,8,2,-6),((10,20,-4),(-4,18,4)),v(3,4,5,10,13,13,11,9,7,5,3))
            z.update(pole=(v(12,8,5,13,22,23,21,17,16,14,12),v(22,23,20,21,21,20,19,17,18,20,22),v(23,15,2,5,1,-2,-6,-8,3,14,23)))
            if i in (3,4,5,6):
                z['feet']=((v(0,0,0,5,11,14,13,0,0,0,0),[4,3,1,0][i-3],4),(-12,[0,3,6,4][i-3],-4))
    elif a in ('Dagger','ReadyDagger'):
        if a=='ReadyDagger':
            stage(2+round(sin(time)),4,1,7,9,((8,18-round(sin(time)),-7),(9,24,8)),3)
            z['short']=-51
        else:
            # 从穿行方向转到反向。先回看，再转腰，两个不同高度的停顿
            yaw=v(9,0,-5,3,42,100,153,178,207,163,187,191,180)
            h=v(17,18,18,16,18,25,26,26,29,15,17,22,19)
            reach=v(7,-2,-6,-8,-6,2,8,20,14,4,20,14,8)
            stage(v(3,6,8,8,7,5,4,4,3,6,6,4,2),v(4,7,9,9,6,0,-2,-5,-4,-2,-6,-4,-3),
                v(0,0,2,3,3,1,-1,-4,-3,-2,-4,-2,0),v(7,9,11,11,10,8,8,11,10,8,11,9,7),
                yaw,((reach,h,-6),(v(8,11,14,16,9,3,-5,-9,-6,6,-7,0,9),v(23,22,20,20,24,25,21,21,25,25,21,23,24),8)),v(4,7,11,12,11,9,8,8,7,6,8,6,4),v(0,0,0,23,47,42,19,0,-8,6,0,0,0))
            z['short']=v(-56,-152,-173,-162,135,102,63,18,58,-90,-16,12,-52)
            if 1<=i<=5:z.update(feet=((8,[4,7,8,5,0][i-1],4),(-10,[0,3,5,3,1][i-1],-4)))
    elif a in ('WindStep','WaterStep'):
        z=old('Hero','Jump',i);z['a']=a
        if 2<=i<=5:
            if a=='WindStep':
                z.update(lean=[4,2,1,4][i-2],yaw=[-12,-16,-8,4][i-2],hands=((9,[34,39,37,30][i-2],-11),(-10,22,14)),
                    feet=((9,[10,14,13,8][i-2],5),(-6,[4,3,6,6][i-2],-4)),wave=7)
            else:
                z.update(lean=[7,9,9,6][i-2],sink=[3,5,6,4][i-2],wave=11,yaw=8,
                    hands=((-8,21,-13),(10,16,10)),feet=((12,[5,3,0,5][i-2],5),(-11,[3,6,8,6][i-2],-5)))
    elif a=='Pushed':
        stage(v(0,0,1,5,6,4,2),v(-4,-8,-8,-4,-1,1,2),v(-1,-3,-5,-5,-4,-2,0),v(5,6,8,9,9,7,5),
            v(0,-15,-22,-14,-8,0,0),((5,v(23,33,33,25,18,16,18),-12),(6,v(24,29,28,24,19,17,18),11)),5)
        z.update(blink=i<3,feet=((6,v(0,6,8,5,0,0,0),5),(-7,v(0,4,6,1,0,0,0),-4)))
    elif a=='FinalWind':
        stage(v(1,2,4,6,7,7,6,5,4),v(2,1,0,-2,-3,-3,-2,0,2),v(0,0,-1,-2,-3,-3,-2,-1,-1),
            v(6,6,7,8,10,11,11,12,12),v(0,-6,-15,-22,-26,-27,-25,-20,-16),
            ((v(3,6,9,6,0,-6,-10,-11,-12),v(18,23,27,26,25,23,23,25,28),v(-7,-6,-3,0,-4,-8,-12,-15,-16)),
            (v(5,6,8,8,9,11,13,14,15),v(19,22,19,15,13,13,14,16,17),v(7,5,2,-3,0,3,6,8,10))),i+2,14)
    elif a=='FinalAttack':
        stage(v(5,6,7,6,5,3,1),v(8,8,7,5,4,3,2),v(5,6,6,5,3,2,0),v(14,14,13,12,11,9,7),
            v(18,26,34,41,32,15,0),((v(22,21,18,14,11,8,5),v(28,27,25,22,20,18,18),-6),(-6,16,10)),9-i)
    elif a=='TurnLamp':
        stage(v(0,0,1,1,0,0,-1,-1,0,0,0,0),v(1,2,3,4,4,4,4,3,3,2,1,1),0,3,0,((10,24,-4),(10,22,4)),2)
        z['turn']=i
    elif a in ('Teach','Learn'):
        g=v(0,.23,.62,.9,1,1,.68,.29,0)
        if a=='Learn':
            stage(4*g,1+6*g,0,4,0,((5+6*g,17+3*g,-6+5*g),(4+7*g,18+3*g,6-5*g)),2);z['blink']=i in (3,4,5)
        else:
            stage(1-g,2+g,g,5,round(-14*g),((4+10*g,18+10*g,-6-2*g),(4-6*g,21+2*g,6)),3,9*g)
    elif a in ('Wait','Receive','Deliver','Reunion','Sing'):
        if a=='Wait':
            v1=v(0,1,2,2,1,0,0,0)
            stage(v1,2+v1,0,4,v(-8,-9,-10,-4,4,10,10,3),((4+2*v1,20+8*v1,-8),(4,20,6)),2,v(-10,-10,-11,1,4,10,11,0))
        elif a in ('Deliver','Receive'):
            g=v(0,.32,.74,1,1,.72,.31,0);h=v(0,0,.2,.4,1,1,1,1)
            stage(g*2,2+g*4,0,4,0,((6+8*g,19+4*g,-3),(6+8*g,18+4*g,3)),2)
            z['letter']=i<=3 if a=='Deliver' else i>=4
        elif a=='Reunion':
            g=v(0,.24,.63,.88,1,1,.9,.72,.61)
            stage(2*g,1+3*g,g*2,4+2*g,0,((4+9*g,18+10*g,-5-7*g),(5+8*g,18+10*g,5+7*g)),2);z['blink']=i in (5,6)
        else:
            w=sin(time);g=cos(time)
            stage(1-g,1+w,0,3,w*13,((7,29+w*2,-6),(6+w*6,22+g*6,12)),2)
            z['blink']=i in (4,5)
    return z
