"""Dry action transients, paper mechanics, water and auditorium."""
import deck as d
from deck import sec, n, ph, pulse, amp, exp, db, mix, noise, pink, room, blank, si, TAU, hz, taper, export, S, np
def U(a,b):return d.rand.uniform(a,b)
def ring(f,dur,ratios=(1,2.11,3.24,5.51),vol=(1,.44,.24,.1),tau=.3,attack=.0005):
    t=sec(dur)
    return sum(a*si(TAU*t*f*r+U(-.3,.3))*pulse(t,attack,tau/r**.48) for r,a in zip(ratios,vol) if r*f<16400)
def thump(f,dur,drop,dec=.018,grit=.12):
    t=sec(dur);v=si(ph(f+drop*exp(t,dec)+.06*f*exp(t,.12)))+.19*si(ph(2.06*f+drop*exp(t,dec)))
    return (v+grit*noise(t,170,2100)*exp(t,.028))*pulse(t,.00045,dur/4)
def click(f=1570,wood=1):
    t=sec(.058)
    return .63*ring(f,.058,(1,1.68,2.7),(.8,.44,.25),.008*wood)+noise(t,820,8600)*pulse(t,.00016,.0028)*.6
def droplet(f=800,dur=.17):
    t=sec(dur);a=ph(f*(1-.38*exp(t,.013)))
    return (si(a)+.22*si(2*a)+.35*noise(t,1200,7100)*exp(t,.01))*pulse(t,.0014,dur/6)
def swish(dur,lo,hi,when=.59,width=.46,air=.22):
    t=sec(dur);q=t/dur
    a=amp(q,0,0,when*.55,.24,when,1,when+.48*(1-when),.41,1,0)
    # Narrow band moves with pressure. Broad air at the edges.
    f=lo+(hi-lo)*np.clip(1-abs(q-when)*1.65,0,1)**1.6
    b=noise(t,110,1120)*si(ph(f))+air*noise(t,2000,11000)+.27*noise(t,lo*.7,lo*2)
    return d.stereo(b*a**1.6,width*si((q-when)*4.5))
def reel(dur,reverse=False,scale=1):
    b=blank(dur);t=sec(dur);q=t/dur
    r=q if reverse else 1-q
    spin=ph((11+47*r**1.42)*scale)
    passby=(.29*si(6*spin)+.19*si(12*spin)+.085*si(17*spin)+.14*si(4*spin))
    mix(b,0,passby+.36*noise(t,500,3200)*(.74+.26*si(spin)),.45)
    for k in np.flatnonzero(np.diff(np.floor(spin/TAU))):
        mix(b,k/S,click(U(730,1360)*scale,.78),U(.73,1.12),U(-.34,.34))
        mix(b,k/S+.005,click(2310*scale),.32,-.4)
    return taper(b,.004,min(.066,dur*.36))
def foam(dur,peak=.48,force=.16):
    t=sec(dur); q=t/dur; b=blank(dur)
    for i,(lo,hi,dt,v,p) in enumerate([(50,310,-.11,.9,0),(220,880,-.04,.76,.2),(580,2300,0,.6,-.16),(1400,6600,.055,.45,.37),(4000,13500,.115,.28,-.4)]):
        m=peak+dt
        e=amp(q,0,0,m*.25,.21,m*.69,.59,m,1,m+(1-m)*.28,.58,m+(1-m)*.58,.38,1,0)
        a1=1+.13*si(TAU*t*U(4,8)+i)+.12*si(TAU*t*U(10,18)+i)
        mix(b,0,noise(t,lo,hi)*a1*e,v,p)
    for i in range(int(72*dur)):
        pos=U(peak*.35,1)
        mix(b,pos*dur,droplet(U(490,4200),U(.019,.064)),force*(1-abs(pos-peak))*U(.5,2.5),U(-.86,.86))
    return taper(b,.01,.023)
def clang(pitch,dur):
    t=sec(dur)
    a=ring(pitch,dur,[1,1.51,2.631,3.42,4.53,5.54],[.67,.55,.76,.49,.35,.26],dur*.39)
    a+=.63*ring(pitch*1.009,dur,[1,2.61,5.08],[.91,.4,.25],dur*.25,.0013)
    a+=.48*ring(pitch*1.87,dur,[1,1.69,2.09,2.74],[.78,.53,.33,.35],dur*.38,.0007)
    return a+1.54*noise(t,1640,11600)*pulse(t,.0002,.007)
def buff(key,dur):
    d.seed(key)
    return blank(dur)
def finish(key,x,peak=-4,rev=.17,decay=.65,kind='Combat'):
    export('SFX/'+kind+'/'+key,room(x,decay,rev),None,peak)
def action():
    key='EnemyCharge'; b=buff(key,.83); t=sec(.77)
    a=ph(76+57*t**1.6+1.5*si(34*t));h=si(a)+.46*si(2*a)+.25*si(3*a)
    mix(b,0,(h+.3*noise(t,210,950))*amp(t,0,.08,.08,.35,.64,1,.76,0))
    mix(b,0,reel(.75,True,.6),.81); mix(b,0,swish(.756,205,1130,.81,.26,.07),.43)
    finish(key,b,-6)
    key='CueParry'; b=buff(key,.168)
    # A single high, dry glass chirp. No rewind, no metal splash.
    t=sec(.143); mix(b,0,(si(ph(1580+655*(1-exp(t,.009))))+.27*si(TAU*3550*t))*pulse(t,.00045,.042))
    mix(b,.001,click(2349),.64);mix(b,.034,ring(2940,.09,tau=.018),.4)
    finish(key,b,-4,.05,.26)
    key='CueDodge'; b=buff(key,.492)
    mix(b,0,foam(.45,.385,.35),.69);mix(b,.001,swish(.405,240,960,.42,.57,.14),.75)
    t=sec(.414);mix(b,0,(si(ph(132+200*exp(t,.1)))+.17*noise(t,170,580))*pulse(t,.015,.23),1.24)
    mix(b,.176,foam(.291,.2,.35),.49);finish(key,b,-3,.11)
    for key,f,dur in [('Parry',1082,.534),('ParryShortA',1120,.136),('ParryShortB',1278,.136),('ParryShortC',1455,.136),('ParryFinal',946,.763)]:
        b=buff(key,dur);short='Short' in key;last='Final' in key
        mix(b,0,clang(f,.103 if short else .33 if not last else .46))
        mix(b,.002,thump(145 if short else 99,.107 if short else .227,405),1.18)
        mix(b,.006,click(3390),.62,-.19)
        mix(b,.034 if short else .068,reel(.094 if short else .51 if last else .373,True,1.54 if short else 1.19),1.16 if short else 1.52)
        if last:
            mix(b,.021,clang(1427,.48),.48,.33);mix(b,.017,thump(60,.48,236),1.53)
            mix(b,.119,swish(.441,720,2900,.33),.52)
            mix(b,.442,click(768),.83);mix(b,.452,ring(881,.26,tau=.047),.51)
        elif not short:mix(b,.395,click(855),.57)
        finish(key,b,-1.9 if last else -3 if not short else -3.6,.07 if short else .18)
    key='Dodge';b=buff(key,.293)
    mix(b,0,swish(.247,1050,4170,.29,.91,.28));mix(b,.012,swish(.181,290,1310,.35,-.7,.04),.63)
    t=sec(.211); mix(b,.015,si(ph(530+1040*t))*pulse(t,.02,.075),.32)
    finish(key,b,-3.2,.11)
    key='Guard';b=buff(key,.318)
    mix(b,0,ring(318,.236,[1,1.59,2.06,3.43],[1,.72,.36,.58],.049),.85)
    mix(b,.003,thump(142,.19,345,grit=.28));mix(b,0,click(844,1.8),1.2)
    mix(b,.036,click(602,1.35),.72);mix(b,.073,ring(210,.146,tau=.042),.46)
    finish(key,b,-3,.17)
    key='Hurt';b=buff(key,.47);t=sec(.344)
    v=ph(79+210*exp(t,.046)+5*si(59*t))
    mix(b,0,1.3*np.tanh(1.9*si(v)+si(2.017*v)+.55*noise(t,114,1560))*pulse(t,.0007,.117))
    mix(b,.003,thump(68,.32,216,.021,.86),1.1)
    mix(b,.105,thump(52,.28,120,.04,.3),1.06)
    mix(b,.004,noise(t,680,4300)*pulse(t,.001,.032),.8)
    finish(key,b,-2.3,.11)
    for key,heavy in [('Whip',False),('WhipHeavy',True)]:
        b=buff(key,.608 if heavy else .309); k=.154 if heavy else .069
        mix(b,0,swish(k*1.77,155,1910 if heavy else 3190,.52,.83,.2),.81)
        mix(b,k,click(687 if heavy else 1370),1)
        t=sec(.19);mix(b,k,noise(t,410,8900)*pulse(t,.00028,.021),.85)
        mix(b,k,thump(74 if heavy else 179,.322 if heavy else .132,425,.012,.22),1.36)
        mix(b,k+.017,ring(245 if heavy else 520,.14,tau=.036),.39)
        if heavy:
            mix(b,.174,foam(.297,.22),.34);mix(b,.196,thump(55,.375,131),1.67)
            mix(b,.222,reel(.22),.64)
        finish(key,b,-2.45 if heavy else -3.8,.21)
    key='Stagger';b=buff(key,.86)
    mix(b,0,thump(63,.49,380,.022,.56),1.55)
    for k in [0,.014,.035,.069]:mix(b,k,click(U(350,870)),U(.68,1.64),U(-.54,.54))
    for i in range(58):
        k=U(0,1)**1.85; f=U(1250,3940)*(1-.53*k)
        mix(b,.016+k*.56,ring(f,U(.049,.173),[1,2.73,3.95],[.9,.53,.19],U(.01,.05)),U(.2,.72)*(1-k*.75),U(-.9,.9))
    mix(b,.032,swish(.473,880,3860,.23),.61)
    finish(key,b,-2.1,.3,.86)


def beam(b,start,notes,spread=.47):
    for i,(dt,note,g,tail) in enumerate(notes):
        pos=spread*si(i*4+.32)
        mix(b,start+dt,ring(hz(note),tail,[1,2.002,3.01,4.042],[1,.42,.17,.14],tail*.23,.003),g,pos)
        mix(b,start+dt+.013,ring(hz(note+.06),tail,tau=tail*.25,attack=.009),g*.37,-pos)
def film():
    key='Heal'; b=buff(key,1.31)
    for k in range(7):mix(b,.035*k,droplet(U(570,1300)*(1+k*.26)),.51,U(-.65,.65))
    beam(b,.018,[(0,71,.75,.54),(.104,76,.71,.65),(.195,78,.65,.65),(.284,85,.56,.79)])
    t=sec(.986)
    mix(b,0,(si(TAU*294*t)+si(TAU*370*t)+si(TAU*440*t))*pulse(t,.118,.23),.48)
    finish(key,b,-5,.36,1.26,'Film')
    for col,dur in [('RedSingle',.865),('BlueShield',1.236),('YellowAll',1.46)]:
        b=buff(col,dur);mix(b,0,click(996),.97,-.11);mix(b,.016,click(1497),.66,.13)
        mix(b,.008,reel(.147,True,1.1),.65)
        if col=='RedSingle':
            t=sec(.188);a=ph(175+1660*exp(t,.055))
            mix(b,.038,(si(a)+.41*si(2.04*a))*amp(t,0,0,.013,.64,.115,1,.181,0))
            mix(b,.156,thump(71,.405,394,.015,.38),1.73)
            mix(b,.164,swish(.316,610,4390,.097,.24),.93)
            mix(b,.19,clang(661,.284),.47)
        if col=='BlueShield':
            mix(b,.03,swish(.453,175,660,.48,.64,.047),.67)
            t=sec(.8); a=ph(183-93*exp(t,.057)+.88*si(29*t))
            mix(b,.042,(si(a)+.52*si(2*a)+.44*si(3*a))*pulse(t,.046,.32),1.32)
            for i in range(2):
                mix(b,.083+.106*i,ring(493+165*i,.807,(1,2.013,2.77,4.57),(1,.6,.3,.16),.251,.004),.66,-.37+.74*i)
                mix(b,.086+.106*i,droplet(812+277*i,.294),.73)
        if col=='YellowAll':
            mix(b,.024,swish(.442,328,2079,.53,.77,.14),.42)
            for j,k in enumerate([.109,.238,.363]):
                mix(b,k,thump(123-19*j,.32,225,.014,.28),1.19,(j-1)*.61)
                mix(b,k+.006,foam(.32,.24,.15),.31,(j-1)*.59)
                mix(b,k+.003,click(1256+294*j),.87,(j-1)*.65)
            beam(b,.094,[(0,62,.72,.59),(.124,69,.88,.63),(.249,76,.83,.82),(.279,78,.6,.87),(.31,81,.5,.82)],.75)
        finish(col,b,-3,.24,1.12,'Film')
def booth():
    for key,dur,notes in [
        ('Move',.098,[(0,78,.49,.073)]),
        ('Confirm',.36,[(0,74,.47,.17),(.063,81,.51,.245)]),
        ('Reject',.211,[(0,54,.68,.092),(.069,53,.61,.11)]),
        ('Back',.296,[(0,69,.47,.129),(.058,64,.49,.182)])]:
        b=buff(key,dur)
        mix(b,0,click(973 if key=='Back' else 1583),.69)
        mix(b,.006,click(701),.28)
        beam(b,.002,notes,.1)
        finish(key,b,-10 if key=='Move' else -8,.11,.39,'UI')
    key='Splice'; b=buff(key,.456)
    mix(b,0,swish(.106,1290,3720,.52),.41)
    mix(b,.042,click(1642),.73)
    mix(b,.085,clang(876,.095),.45)
    mix(b,.091,reel(.234,False,1.43),.89)
    mix(b,.263,click(584,1.83),1.14);mix(b,.271,click(1156),.84)
    finish(key,b,-5,.14,.51,'UI')
    for key,on in [('ProjectorOn',True),('ProjectorOff',False)]:
        b=buff(key,1.515 if on else 1.692)
        mix(b,0,click(426,1.62),1.65);mix(b,.026,click(1110,1.38),.95)
        mix(b,.002,thump(92,.176,227,.01,.29),.72)
        t=sec(1.415);q=t/t[-1];rate=1-exp(q,.19) if on else (1-q)**1.22
        a=ph(24*rate)
        z=(.39*si(a*2)+.51*si(a*4)+.16*si(a*7)+.13*si(a*12)+.21*noise(t,175,772))*rate**.4
        mix(b,.055,taper(z,.003,.074))
        for k in np.flatnonzero(np.diff(np.floor(a/TAU))):
            mix(b,k/S+.057,click(U(914,1210)),U(.49,.71))
            mix(b,k/S+.061,click(519),.47,-.28)
        if on:mix(b,.23,swish(.762,289,1174,.31,.32,.14),.41)
        else:mix(b,1.23,click(478,1.6),.75);mix(b,1.282,click(840),.46)
        finish(key,b,-6,.19,.9,'Cinema')
    key='BossTransition'; b=buff(key,2.48)
    mix(b,0,click(470),1.36)
    mix(b,0,reel(.72,True,.89),1.02)
    mix(b,.03,foam(.648,.72,.12),.63)
    mix(b,.85,thump(49,.91,177,.046,.29),2.03)
    mix(b,.85,clang(336,.83),.64)
    mix(b,.864,foam(1.333,.19,.4),.85)
    t=sec(1.29);a=ph(71+66*exp(t,.29))
    mix(b,.858,(si(a)+si(1.51*a)+.43*si(2*a))*pulse(t,.041,.41),.82)
    finish(key,b,-2.5,.38,1.45,'Cinema')

def continuous(dur,low,high,drift,freq):
    t=sec(dur);b=blank(dur)
    for pan in [-.76,.76,0]:
        x=pink(sec(dur+1),low,high)
        r=sec(1)
        x[:S]=x[:S]*si(r*TAU/4)+x[-S:]*np.cos(r*TAU/4)
        drift_env=sum(si(TAU*m*t/dur+U(0,6.28)) for m in freq)
        mix(b,0,x[:-S]*(1+drift*drift_env),.56,pan)
    return b
def soundscape():
    key='SeaWind';d.seed(key); dur=36
    sea=continuous(dur,75,3700,.13,[1,3,6,9])
    sea+=continuous(dur,330,9200,.18,[2,7,8])*.2
    for i,(pos,length) in enumerate([(1.71,7.4),(7.14,5.6),(12.6,9),(18.3,8.16),(26.2,7.5),(31,6.36)]):
        wave=foam(length,U(.24,.41),.12)
        wave[:,i%2]*=.76
        mix(sea,pos,wave,U(.85,1.67),wrap=True)
    # Air singing through the harbour rail.
    for p in [-.65,.76]:
        t=sec(10); mix(sea,8+14*p,si(ph(U(386,428)+7*si(t*.67)+2*si(t*4)))*si(t*np.pi/10)**3,.075,p,True)
    export('Ambience/'+key,sea,-31,loop=True)
    key='FloodedHall';d.seed(key);dur=32
    b=continuous(dur,57,534,.14,[1,3,5])*.45
    b+=continuous(dur,120,2590,.09,[2,9,13])*.075
    wet=blank(dur)
    for ts in [1.1,5.44,5.71,10.82,17.39,18.21,22.91,28.5,30.3]:
        p=U(-.85,.85); f=U(480,1230)
        mix(wet,ts,droplet(f,.245),U(.86,2.27),p,True)
        mix(wet,ts+.031,droplet(f*1.58),.56,p,True)
        mix(wet,ts+.085,droplet(f*.53),.52,-p,True)
    for j in range(9):mix(wet,U(0,dur),foam(U(1.5,4.72),.26,.51),U(.095,.28),wrap=True)
    b+=room(wet,3.24,1.08,True,3200,.056)
    export('Ambience/'+key,b,-33,loop=True)
    key='BoothRoom';d.seed(key);dur=24;t=sec(dur)
    b=continuous(dur,89,2300,.068,[2,3,7])
    b+=continuous(dur,58,236,.054,[1,7])*.65
    mix(b,0,si(TAU*100*t)*(.48+.08*si(TAU*t/6))+.105*si(TAU*200*t),.77,-.32)
    mix(b,0,si(TAU*73*t+.74*si(TAU*t/8))+.15*si(TAU*219*t),.51,.42)
    for k in [4.29,13.64,20.114]:mix(b,k,foam(U(4,6),.47,.061),.41,wrap=True)
    export('Ambience/'+key,b,-36,loop=True)
    key='ProjectorRun';d.seed(key);dur=8;t=sec(dur);a=24*TAU*t+.018*si(TAU*t)
    b=continuous(dur,56,2820,.046,[1,3,9])*.139
    mix(b,0,.31*si(a*2)+.46*si(a*4)+.084*si(a*7)+.046*si(a*12),.72)
    for i in range(24*dur):
        k=i/24+U(-.00078,.00078)
        mix(b,k,click(U(845,1230)),U(.34,.61),U(-.25,.25),True)
        mix(b,k+.0051,click(U(485,554),1.38),.42,-.29,True)
        mix(b,k+.018,click(1622),U(.065,.21),.35,True)
    export('Ambience/'+key,room(b,.47,.19,True),-31.8,loop=True)
if __name__=='__main__':
    action(); film(); booth(); soundscape()

