"""山中十景。生活声部与地区底声独立循环。"""
from foley import *
def landscape(k,d):return Fx('Ambience/'+k,d,True)
def breeze(f,length,bases,g):
    for s in (-1,1):
        t=time(length+1)
        for lo,hi,a in bases:
            x=noise(t,lo,hi)*(1+.245*drift(t,.36)+.076*drift(t,2.1))
            f.put(x*env(t,1,1),-.5,g*a,.75*s)
def breathe(f,at,key=53,amt=1):
    # Slumber inflates to +Y at 1.5 s, trough at 4.5 s
    for dt,d,deep in [(-1.26,2.82,0),(1.69,2.86,1)]:
        t=time(d)
        z=t/t[-1]
        p=phi(key*(1+.08*np.sin(z*4.61)+.011*drift(t,7))*(1-.136*deep))
        chest=np.sin(p)+.54*np.sin(2*p)+.21*np.sin(3*p)+.12*np.sin(5*p)
        snore=.5+.23*deep*np.sin(19*p/78)
        throat=noise(t,97,373)*(.51+.29*deep)+noise(t,440,1110)*.129+noise(t,1100,3300)*.044
        amp=np.maximum(0,np.sin(np.pi*z))**1.7
        f.put((throat+chest*.57)*amp*snore,at+dt,amt,.04)
def town():
    f=landscape('Breath',24)
    breeze(f,24,[(67,198,.55),(340,820,.23),(1200,3700,.06)],.161)
    for j in range(4):breathe(f,j*6,49+u(-2,2),u(.84,1))
    f.print(-8,-26,.159,2.34)
    f=landscape('TeaStall',24)
    breeze(f,24,[(1640,4270,.44),(410,1280,.45)],.148)
    for i in range(157):f.bead(u(0,24),u(333,784),u(.035,.087),u(-.64,.39))
    for t in [1,13.41,19.23]:
        f.liquid(t+.19,u(.8,1.63),.154,67,.29)
        f.hit(t,1174,.34,.125,-.27,.84)
        f.hit(t+.15,868,.18,.217,.04,.88)
    for t in [3.1,15.72]:
        f.brush(t,2.3,1660,3760,.147)
        f.bend(t+.13,851,995,.053,1.7,.963,.22)
    for i in range(33):f.crack(u(0,24),8,.213,430,2870,.095)
    f.print(-10,-29,.11)
    f=landscape('KiteShop',24)
    breeze(f,24,[(440,1580,.28),(2100,4710,.18)],.119)
    for t in (.62,3.91,10.26,16.74,22.11):
        p=u(-.49,.49)
        for j in range(9):
            f.air(t+j*u(.065,.084),924,4300,u(.11,.22),.124,.022,p)
        f.brush(t-.177,1.44,432,2740,.115,p,.34)
        f.hit(t+.612,440,.231,.085,p)
        if t>4:f.tone(t+.47,'bamboo',int(u(62,69)),.115,.242,p)
    f.print(-10,-29,.15)
    f=landscape('Observatory',30)
    breeze(f,30,[(840,3510,.21),(270,760,.37)],.092)
    for t,n in zip([.83,1.74,7.56,12.4,13.17,14.08,21.78,27.55],[81,86,78,74,81,90,83,78]):
        f.tone(t,'glass',n,.13,1.93,u(-.72,.71))
        f.tone(t+.161,'bell',n-12,.046,2.145,.42)
        f.crack(t-.25,8,.167,573,1200,.054)
    f.print(-9,-30,.48,3.51)
def valleys():
    f=landscape('FrozenStream',27)
    breeze(f,27,[(138,527,.56),(870,2830,.31),(3220,6260,.13)],.224)
    for i in range(470):f.bead(u(0,27),u(424,1920),u(.036,.18),u(-.92,.92))
    for a in [.4,3.44,7.82,12.31,18.62,24.07]:
        f.liquid(a,u(.472,1.34),.188,49,u(-.59,.58))
        f.crack(a+.31,17,.41,1471,5101,.142)
        f.hit(a+.26,u(510,1210),.212,.127,-.19,.54)
    f.print(-8,-28,.206,1.82)
    f=landscape('Wheel',24)
    breeze(f,24,[(172,699,.55),(701,2630,.35)],.102)
    for i in range(24):
        a=i+u(-.041,.041)
        f.hit(a,u(142,172),.314,.142,-.31)
        f.hit(a+.128,338,.134,.057,-.31)
        f.liquid(a+.04,.699,.141,39,.32)
        if i%4==1:
            for j in range(15):
                f.hit(a+j*.034,229+83*np.sin(j*.23),.114,.043,-.46)
            f.air(a,317,962,.093,.68,.167,-.43)
    f.print(-9,-28,.21)
    f=landscape('PassWind',30)
    breeze(f,30,[(69,240,.86),(370,903,.29),(1280,5520,.081)],.24)
    for a in [.1,6.91,12.32,19.29,23.91,28]:
        f.brush(a,u(3.7,6.2),181,u(710,1090),.331,0,u(-.861,.85))
        f.bend(a,246,u(247,298),.072,3.7,1.76,u(-.7,.7))
    f.print(-9,-27,.22,2.24)
    f=landscape('TautLine',24)
    breeze(f,24,[(189,513,.43),(810,2133,.25)],.105)
    for a,n in zip([.12,3.47,8.55,12.1,16.83,20.54],[62,57,69,64,62,57]):
        h=hz(n);p=u(-.59,.59)
        f.bend(a,h*1.96,2.014*h,.086,1.33,.48,p)
        f.air(a,986,2941,.112,1.13,.392,p)
        f.tone(a+.61,'qin',n,.254,.382,p)
        f.crack(a+.52,9,.165,462,1346,.085)
    f.print(-11,-29,.141)
    f=landscape('IcePlain',32)
    breeze(f,32,[(62,138,.57),(410,1460,.145),(2500,5600,.035)],.289)
    for a in [1.3,6.72,15.15,22.97,28.81]:
        p=u(-.67,.67)
        f.bend(a,u(119,158),68,.218,1.87,.39,p)
        f.crack(a+.15,22,.55,670,3110,.26)
        f.hit(a+.17,u(231,679),.259,.29,p,.83)
        for i in range(1,4):f.hit(a+.17+i*.252,573,.133/i,.259,-p,.83)
        f.brush(a,2.19,1420,165,.092)
    f.print(-9,-27,.491,4.84)
    f=landscape('StarPool',24)
    breeze(f,24,[(190,670,.44),(862,2541,.24)],.121)
    for i,n in enumerate([74,81,86,78,76,71,81,78,74]):
        a=i*2.66+u(.0,.91)
        f.bead(a,hz(n),.145,u(-.65,.65))
        f.tone(a+.036,'glass',n,.122,2.32,u(-.51,.51))
        f.liquid(a,.75,.09,8)
    f.print(-10,-29,.51,4.32)
if __name__=='__main__':town();valleys()

