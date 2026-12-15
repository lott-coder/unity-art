"""Vertical wind paths, bright deck theatre, and the last night of the festival."""
from return_home import *
def paper():
    seed('回信')
    x=stereo(.985)
    for at,d,g,p in [(0,.158,.5,-.11),(.089,.326,.81,.21),(.256,.217,.53,.13),(.633,.24,.55,-.28)]:
        add(x,at,sheet(d),g,p)
    add(x,.706,wood(427),.392)
    save('Paper',space(x,.42,.107,.021),-22.4,-9.5,lo=184,hi=11100)
    seed('回山铃')
    x=stereo(6.65)
    add(x,0,wood(278),.39)
    add(x,.025,bell(5.13),.54,.13)
    add(x,.026,bell(4.26,293.8),.223,.04)
    add(x,.027,ring(2.73,716,.41,(1,1.693,2.207,2.988,3.55),(.969,.68,.415,.34,.23)),.446)
    add(x,.032,ring(1.58,1525,.215),.287,-.1)
    add(x,.296,bell(3.68,590),.136,-.19)
    x=valley(x,[(.167,.31,-.71),(.48,.273,.77),(.972,.185,-.45),(1.36,.132,.32)])
    save('ReturnBell',space(x,3.99,.57,.042),-21.4,-7.2,lo=122,hi=8400)
def ridge(day):
    k='RidgeDay' if day else 'RidgeNight'; seed(k);L=34 if day else 39
    x=stereo(L); t=tme(L)
    wind=stereo(L)
    for p in (-.65,.68):
        u=bed(t,68,463,.59)
        gust=.54+.198*cos(2*pi*t*7/L+p)+.154*sin(2*pi*t*3/L)+.119*sin(2*pi*t*17/L)
        add(wind,0,(u+.343*bed(t,490,2140,.71)+.076*bed(t,2150,5300,1.27))*gust,.91,p)
        for i in range(7):
            d=rand(2.8,6.54);a=tme(d);start=i*L/7+rand(.1,1.57)
            shape=atk(a,d*.54)*end(a,d*.45)
            f=choose([221,293,391,439])*(1 if day else .66)
            z=air(a,120,1890);edge=unit(filt(z,f,14))+.36*unit(filt(z,f*1.518,20))
            add(wind,start,(z+.56*edge)*shape,.414 if day else .545,np.linspace(p,-p,len(a)),True)
    layer(x,filterloop(wind,56,4200,True),.87)
    creek=stereo(L)
    for i in range(82):
        add(creek,rand(0,L),splash(rand(.26,1.4),1.097),rand(.27,.73),rand(-.88,-.38),True)
    layer(x,filterloop(creek,415,5200,True),.241 if day else .13)
    mail=stereo(L)
    for at,p in [(1.3,.65),(4.8,-.48),(9.3,.31),(15.2,.59),(20.6,-.56),(28.42,.42),(33.6,-.357)]:
        for j in range(5):
            add(mail,at+j*.23+rand(-.08,.08),sheet(rand(.148,.389)),rand(.24,.99),p+rand(-.18,.18),True)
        add(mail,at+.932,wood(rand(314,555),.117),.46,p,True)
        add(mail,at+.75,creak(.74,rand(166,298),36),.205,p,True)
    layer(x,space(mail,1.48,.29,.014,True),.334 if day else .27)
    if day:layer(x,birds(L,False),.084)
    else:
        for i in range(6):
            u=tme(1.69);d=air(u,630,1510)
            add(x,rand(0,L),unit(filt(d,rand(510,1050),42))*sin(pi*u/1.69)**1.9,.187,rand(-.57,.57),True)
    save(k,x,-26.6 if day else -27,-11,True,lo=64,hi=8800,drive=1.57)
def boards(L,parade=False):
    # Theatre percussion rehearses only in short exchanges. Leave room for the solo song.
    z=stereo(L)
    for at,p in [(1.2,-.59),(8.78,.13),(18.5,.56),(28.9,-.49)]:
        pace=rand(.178,.216)
        for i in ([0,1,3,6,7,8,10,13] if parade else [0,1,3,5,5.5,6,9]):
            if i in [0,3,6,9,13]:
                add(z,at+i*pace,drum(129 if i in (3,6) else 97,.362),rand(.53,.81),p,True)
            if i in [3,9,13]:
                add(z,at+i*pace,gong(67 if i==9 else 62,1.38),.48,p*.63,True)
            else:
                add(z,at+i*pace,wood(rand(663,859),.118),rand(.432,.685),p,True)
                add(z,at+i*pace+.026,wood(rand(930,1140),.079),.243,p,True)
    return space(filterloop(z,103,4900,True),1.5,.57,.042,True)
def harbor(key):
    seed(key)
    festival=key=='Festival'; day=key=='PortDay'; L=42 if festival else (34 if day else 38)
    x=stereo(L)
    layer(x,water(L,False),.54 if festival else .91)
    layer(x,market(L,4.21 if festival else (2.41 if day else .84)),.814 if festival else (.51 if day else .278))
    if day or festival:layer(x,boards(L,festival),.428 if day else .373)
    else:
        # A sparse off-stage tuning gesture. Never give away the answering phrase.
        b=stereo(L)
        for at,p in [(1.83,-.46),(16.93,.667),(30.42,-.335)]:
            for i,k in [(0,50),(.6,57),(1.38,62),(1.62,62)]:
                add(b,at+i,pluck(k,1.24,'pi',.23),.4 if i==0 else .28,p,True)
            add(b,at+1.62,wood(716),.42,p,True)
        layer(x,space(b,2.36,.888,.078,True),.263)
    if festival:
        layer(x,stalls(L),.287)
        # Riverbank applause propagates to the opposite shore.
        claps=stereo(L)
        for at in (4.24,16.37,32.81):
            for j in range(105):
                d=rand(.043,.093);t=tme(d)
                y=(air(t,452,1968)+air(t,1210,5300)*.345)*atk(t,.0012)*exp(-t*rand(59,106))*end(t,.018)
                add(claps,at+rand(0,2.44),y,rand(.17,.81),rand(-.79,.79),True)
        layer(x,space(claps,1.75,.83,.041,True),.16)
    else:
        boats=stereo(L)
        for i in range(10):
            p=rand(-.813,.81);at=rand(0,L)
            add(boats,at,creak(rand(.46,1.27),rand(175,314),44),.44,p,True)
            add(boats,at+.42,wood(rand(129,185),.169),.67,p,True)
            add(boats,at+.57,paddle(.669,1),.79,p,True)
        layer(x,space(boats,1.36,.44,.035,True),.365)
    save(key,x,-26.1 if day or festival else -27,-10,True,lo=59,hi=8620,drive=1.8)
if __name__=='__main__':
    paper();ridge(True);ridge(False)
    for key in ['PortDay','PortNight','Festival']:harbor(key)

