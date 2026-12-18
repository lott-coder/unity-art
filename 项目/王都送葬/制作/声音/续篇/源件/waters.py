from chapter import *
def drops(y,at,n,d,lo,hi,g,p=.0,spread=.19):
    for _ in range(n):
        f=np.exp(u(np.log(lo),np.log(hi)))
        dt=u(0,d);q=u(.026,.099)
        # A trapped bubble contracts after impact, raising its pitch
        r=ring(q,f,.0007,.159*q,-f*u(.13,.44),q*.22)+.37*air(q,f*.5,f*1.67,.00055,.005)
        put(y,at+dt,r,g*u(.23,1.12)*(1-.67*dt/d),np.clip(p+u(-spread,spread),-.95,.95))
def froth(y,t,d,g,p,detail=1):
    r=T(d)/d
    for hz,v,a,b in [(170,.88,.09,.16),(444,.61,.16,.23),(1276,.48*detail,.24,.29),(3830,.37*detail,.32,.21)]:
        x=noise(d,hz*.55,hz*1.8,3)*ease(r/a)*np.exp(-(r-a)/b)*ease((1-r)/.31)
        x*=.74+.51*noise(d,23,72)
        put(y,t,x,v*g,p)
def wooden(y,t,k,g,p=0):
    put(y,t,thud(.244,101*k,42),g,p)
    for i,f in enumerate([189,346,472,874,1064,1337]):
        put(y,t+u(0,.002),ring(.285,k*f,.00067,.053-i*.005,f*.054,.006),g*(.45-.054*i),p)
    put(y,t,air(.094,636,3990,.00036,.008),g*.74,p)
def loopout(name,y,level,wet=.24,rt=1.93):
    m=S*4;n=len(y)-m
    fade=ease(np.arange(m)/m*1.05)[:,None]
    y[:m]*=np.sqrt(fade);y[-m:]*=np.sqrt(1-fade)
    x=wrap_tail(y,n)
    x=cavity(np.concatenate([x[-m:],x]),rt,wet)[m:]
    write(name,x,-12,level,1.28,True,47)
def ground(y,scale=1):
    d=len(y)/S
    for f,g in [(143,1.0),(413,.52),(1810,.163)]:
        for p in [-.78,.11,.80]:
            x=noise(d,f*.41,f*1.58,3)
            x*=np.interp(np.arange(len(y))/S,np.arange(0,d+1.75,1.75),rng.uniform(.20,1,len(np.arange(0,d+1.75,1.75))))
            place(y,0,x,scale*g,p)
def ambience():
    y=begin('Underflow',36,True)
    ground(y,.66)
    for i in range(14):
        t=.27+i*2.187+u(-.39,.61);p=u(-.68,.68)
        froth(y,t,u(1.67,3.63),u(.17,.42),p,.48)
        drops(y,t,19,u(.55,2.51),432,2922,.087,p)
    for t in (4.82,14.57,23.19,28.73):
        put(y,t,drag(1.82,103,-.31),.096,u(-.74,.72))
        wooden(y,t+.39,.63,.119,u(-.56,.51))
    loopout('Underflow',y,-30.8)
    y=begin('DryChannel',30,True)
    ground(y,.36)
    for i in range(26):
        t=u(.1,26);p=u(-.83,.83)
        drops(y,t,4,.123,656,2612,.13,p,.06)
        put(y,t+.073,air(.31,580,1460,.046,.096),.078,p)
    for k in range(6):froth(y,k*4.07,2.8,.084,u(-.84,.84),.6)
    loopout('DryChannel',y,-34,.31,2.61)
    y=begin('SunChamber',33,True)
    ground(y,.68)
    for i in range(6):
        t=1.2+4.67*i
        put(y,t,ring(3.6,u(109,111),.84,1.5,-1.8,.91),.071,u(-.7,.7))
        put(y,t+.49,drag(2.26,74,-.119),.087,u(-.4,.4))
    loopout('SunChamber',y,-34.5,.37,3.78)
def level():
    y=begin('Swell',1.41,True)
    for p in [-.55,.4]:
        froth(y,.01,1.09,.74,p,.53)
        drops(y,.09,39,.96,375,1780,.21,p)
    put(y,.21,whoosh(1.096,151,.62,.73),.79)
    export(y,'Swell',-11.5,.19,.9)
    y=begin('RiverOmen',2.2,True)
    place(y,0,prior('Omen'),.92)
    place(y,.529,sample('Swell'),.46)
    sf.write(OUT/'RiverOmen.wav',y,S,subtype='PCM_16')
    # same front for the high platform, but only the low ford surges past the listener
    y=begin('Surge',3.16,True)
    place(y,0,prior('Quake'),.67)
    for at,p in [(0,-.38),(.056,.57),(.32,-.11)]:
        froth(y,at,1.61,.54,p,1)
        drops(y,at+.05,88,1.12,460,3140,.143,p,.28)
    put(y,.026,air(.68,61,226,.007,.167),.61)
    for p in [-.51,.37]:
        froth(y,.66,1.86,.35,p,.86)
        drops(y,.83,65,1.61,240,2656,.106,p)
    raw=cavity(y,1.57,.175)
    pre=write('Surge',raw,-5.4,None,1.85)
    test=ROOT/'对照';test.mkdir(exist_ok=True)
    (OUT/'Surge.wav').replace(test/'未让位.wav')
    # The water remains low in the first third of a second to leave room for the pursuit.
    t=T(3.16)
    y=pre-(lp(hp(pre,700,2),5700,2)*env(t,0,.07,.063,.98,.371,.98,.62,.05,1.2,.04,2.9,0)[:,None])
    y*=env(t,0,1,.055,1,.108,.48,.33,.48,.573,1)[:,None]
    sf.write(OUT/'Surge.wav',taper(y,.00025,.064),S,subtype='PCM_16')
    y=begin('HighWater',2.55,True)
    place(y,0,lp(pre,730),.57)
    froth(y,.264,1.76,.16,-.63,.61)
    put(y,.04,air(.54,46,109,.016,.182),.27,.17)
    export(y,'HighWater',-12,.37,2.18)
    y=begin('Coffins',3.26)
    for t,k in [(0,.82),(.216,.65),(.88,.72),(1.26,1.07)]:
        wooden(y,t,k,.71)
        put(y,t+.061,drag(.728,140*k,-.38),.37)
    y=lp(y,646)
    drops(y,.01,82,2.26,250,1289,.118)
    export(y,'Coffins',-12.5,.43,2.07)
    for i in range(4):
        name='Wade'+str(i+1)
        y=begin(name,.381)
        put(y,0,thud(.179,u(99,141),93),.93)
        froth(y,.004,u(.197,.258),1,0,1.16)
        drops(y,.017,32,.183,380,3750,.29)
        put(y,.078,air(.19,830,4750,.015,.044),.39)
        mail(y,.034,4,.138,.17,1403)
        export(y,name,-11.6,.15,.46,1.6)
    y=begin('FordRoll',.758)
    place(y,0,prior('Evade1'),.86)
    froth(y,0,.45,.42,0);froth(y,.223,.496,.51,0)
    drops(y,.184,39,.41,464,3800,.132)
    export(y,'FordRoll',-9,.15,.62)
def ferryman():
    y=begin('OarLift',.552)
    wooden(y,0,.91,.89);put(y,.04,drag(.473,364,.97),.7)
    put(y,.155,drag(.322,719,.43),.84)
    export(y,'OarLift',-8,.17)
    y=begin('OarChase',.302)
    wooden(y,0,1.32,.88)
    put(y,.022,drag(.236,1306,.46),1.22)
    wooden(y,.098,1.66,.94)
    put(y,.11,air(.154,1126,3724,.004,.038),.84)
    export(y,'OarChase',-6.3,.12,.41,2.3)
    y=begin('OarHit',.544)
    wooden(y,0,.68,1.14);put(y,.005,air(.16,201,2124,.002,.024),.85)
    froth(y,.017,.434,.67,0);drops(y,.043,41,.31,310,2300,.25)
    export(y,'OarHit',-7.2,.2)
    y=begin('FerrymanDown',2.93,True)
    wooden(y,0,.81,.96,-.19)
    put(y,.07,drag(.63,198,-.59),.66,-.26)
    wooden(y,.463,.59,.9,.16)
    froth(y,.411,1.97,.89,.22);drops(y,.522,94,1.33,359,3410,.21,.11,.55)
    note(y,.521,146.83,.44,2.18,-.39,.126)
    export(y,'FerrymanDown',-7.7,.26,1.9)
    y=begin('Sluice',1.53,True)
    steel(y,0,394,.87,.36,-.14)
    for i,t in enumerate([.11,.33,.518,.692,.84,.97,1.084,1.18]):
        wooden(y,t,.61+.035*i,.74,.28-.073*i);mail(y,t+.02,6,.12,.36,643)
    put(y,.125,drag(1.24,96,.42),.78)
    steel(y,1.129,218,1.27,.38,.02)
    export(y,'Sluice',-6.6,.21,1.12)
    y=begin('Ebb',5.74,True)
    for j,p in enumerate([-.37,.27,.48,-.71]):
        t=.03+j*.23
        froth(y,t,3.93,.81-j*.073,p,.75)
        drops(y,t+.31,142,3.81,296,2790,.17,p)
        put(y,t,whoosh(3.15,159,-.83,.37),.56,p)
    for i,t in enumerate([.745,1.39,1.59,2.21,3.417]):
        wooden(y,t,.79+u(-.19,.24),.46-i*.037,u(-.49,.57))
    export(y,'Ebb',-7.6,.23,2.1)
    y=begin('ChannelOpen',2.71,True)
    wooden(y,.002,.81,.66);put(y,.062,drag(.436,136,-.38),.6)
    drops(y,.01,33,.91,310,2530,.15)
    for i,f in enumerate((220,293.66,440)):note(y,.139+i*.14,f,.34,1.95,.21*i-.21,.068)
    export(y,'ChannelOpen',-9,.31,1.92)
if __name__=='__main__':level();ferryman();ambience()
