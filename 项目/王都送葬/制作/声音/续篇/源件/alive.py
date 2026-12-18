"""Breath, wordless response and shared laughter. No dialogue or recorded voices."""
from waters import *
V={'m':[(244,63,1),(1088,123,.13),(2240,121,.041),(3370,255,.016)],
   'a':[(746,98,1),(1194,126,.71),(2522,173,.25),(3350,289,.078)],
   'e':[(498,86,1),(1740,119,.43),(2460,122,.19),(3580,253,.078)],
   'i':[(316,71,1),(2130,119,.44),(2874,148,.16),(3430,188,.09)],
   'o':[(504,101,1),(864,87,.53),(2431,174,.139),(3164,246,.061)],
   'u':[(323,81,1),(831,106,.29),(2199,178,.067),(3282,184,.027)]}
def utter(d,start,end,f0,apex,f1,size=1,breathy=.18,open_at=.27):
    t=T(d);r=t/d
    vibrato=np.sin(t*2*np.pi*u(4.31,6.21)+u(0,6))
    pitch=env(r,0,f0,open_at,apex,.76,.34*apex+.66*f1,1,f1)
    pitch*=1+.009*vibrato+.027*noise(d,6,23)+.009*noise(d,24,110)
    phase=(np.cumsum(pitch)/S+u(.04,.48))%1
    # two phases of a glottal flow derivative followed by open vocal tract poles
    flow=np.where(phase<.49,np.sin(np.pi*phase/.49),np.where(phase<.73,-2.04*np.sin(np.pi*(phase-.49)/.24),0))
    voiced=np.diff(flow,prepend=0)
    excitation=norm(voiced)*ease(r/.09)*ease((1-r)/.25)
    excitation+=noise(d,440,7761)*breathy*(.69+.41*np.sin(phase*6.283))
    opening=ease((r-.029)/(open_at+.17))
    voice=np.zeros_like(r)
    for j,(fa,bw,ag) in enumerate(V[start]):
        fb,wb,bg=V[end][j]
        for k in range(5):
            w=k/4
            f=(fa*(1-w)+fb*w)*size
            a=(1-w)*ag+w*bg
            b,z=sg.iirpeak(f,f/(bw*(1-w)+wb*w),fs=S)
            tone=sg.lfilter(b,z,excitation)
            voice+=tone*a*np.maximum(1-4*np.abs(opening-w),0)
    voice*=.88+.22*noise(d,9,34)+.06*vibrato
    return taper(lp(hp(voice,88),6570),min(d*.232,.047),min(.097,d*.31))
def breath(y,at,d,g,p):
    x=noise(d,284,1847)+.35*noise(d,1838,5301)
    t=T(d)
    x*=(.83+.19*noise(d,8,28))*np.sin(np.pi*t/d)**1.43
    put(y,at,x,g,p)
def voices(y,at,g=1):
    # inhalation, questioning closed-mouth sound, lower reply, then three exhaled pulses
    breath(y,at,.597,.17*g,-.17)
    put(y,at+.39,utter(.456,'m','e',212,236,313,1.17,.22,.55),.48*g,-.19)
    put(y,at+1.103,utter(.507,'m','o',151,166,119,.99,.23,.63),.41*g,.17)
    breath(y,at+1.681,.301,.13*g,-.14)
    for t,f,p,l in [(1.996,310,-.14,.49),(2.162,326,-.1,.55),(2.361,274,-.12,.38),(2.559,255,-.16,.24)]:
        breath(y,at+t-.037,.19,.153*g,p)
        put(y,at+t,utter(.15,'e','a',f*.76,f*1.13,f*.73,1.14,.47),g*l,p)
    breath(y,at+2.71,.303,.11*g,.13)
    put(y,at+2.871,utter(.323,'o','a',119,153,122,.99,.37),.28*g,.18)
    put(y,at+3.207,utter(.266,'e','m',154,141,105,1,.32),.23*g,.23)
def murmur(y,at,n,g):
    for j in range(n):
        f=u(121,181) if j%2 else u(197,252);p=u(-.74,.74)
        dt=u(0,.54)
        for q in range(int(u(3,8))):
            d=u(.119,.347)
            a,b=rng.choice(list(V),2,replace=False)
            put(y,at+dt,utter(d,a,b,f*u(.83,1.13),f*u(.92,1.24),f*u(.68,1.06),.96 if j%2 else 1.1,.34),g*u(.46,1),p)
            dt+=d+u(-.008,.048)
def still():
    for name in ['QuietCity','LivingCity']:
        y=begin(name,35,True)
        ground(y,.23)
        if name=='QuietCity':
            for t,v,p in [(3.84,.108,-.43),(15.27,.081,.26),(24.38,.065,-.25)]:
                bell(y,t,146.83,v,5.46,p,.48,.97)
                put(y,t+.39,drag(2.31,105,-.03),.034,p)
            for i in range(4):grit(y,1.1+8*i,1.63,7,440,2102,.046)
        else:
            for t in [4.92,12.31,20.27,27.24]:murmur(y,t,3,.084)
            for i,t in enumerate([2.14,2.64,3.32,3.94,16.79,17.32,17.79,18.30]):
                place(y,t,lp(prior('Walk'+str(i%4+1)),1270),.47,.41-(i%4)*.24)
            for t in (8.56,9.04,10.27,24.92):wooden(y,t,1.08,.089,.37)
            breath(y,19.75,.41,.067,-.24)
        loopout(name,y,-34.5 if name=='QuietCity' else -31.25,.18,1.69)
def endings():
    y=begin('Alive',5.84,True)
    murmur(y,.93,3,.054)
    voices(y,.038,.89)
    breath(y,3.82,.57,.076,.03)
    murmur(y,3.46,2,.048)
    export(y,'Alive',-10.54,.14,.64,1.32,84)
    for stay in (True,False):
        k='EndStay' if stay else 'EndSea'
        y=begin(k,32,True)
        # first broken shackle in both choices. The city makes one last shift if it stops
        steel(y,.006,312,.203,.583,-.04)
        put(y,.071,drag(.429,152,-.37),.089)
        if stay:
            put(y,.201,thud(.69,50,124),.248,.01)
            put(y,.243,air(2.36,34,147,.011,.47),.169)
            grit(y,.297,1.86,62,127,2480,.038)
            for j,t in enumerate([.52,.773,1.182,1.681,2.35,3.04]):
                mail(y,t,9,.24,.066*(1-.133*j),585,.37-.14*j)
            bell(y,1.37,146.83,.237,8.66,0,.48,.39)
            # The stopped city has an empty middle. A stationary bronze wall returns the last sound.
            bell(y,14.12,220,.097,6.31,-.22,.98,.27)
            bell(y,14.439,220,.045,5.69,-.22,.98,.41)
            for delay,v,p in [(.12,.043,.78),(.41,.035,-.73),(.907,.027,.38),(1.473,.019,-.32)]:
                bell(y,14.12+delay,220,v,6.2,p,.98,.54)
            for t,p in [(21.85,-.56),(23.96,.62)]:grit(y,t,.39,7,330,1644,.007,p)
            bell(y,24.71,146.83,.026,6.62,.17,.48,.96)
            y=cavity(y,3.73,.38,.061,1.82)
        else:
            wooden(y,.233,.68,.251,.17)
            put(y,.127,drag(.932,84,-.18),.149,-.22)
            for t,v,p in [(.48,.222,-.41),(1.21,.156,.48),(3.08,.103,.26),(6.91,.064,-.22)]:
                froth(y,t,3.463,v,p,.83)
                drops(y,t+.184,97,2.86,285,2670,v*.23,p,.31)
            for t,d,f,v,p,cut in [(.61,6.85,146.83,.221,-.14,4320),(5.28,6.31,146.5,.131,.08,1800),
                                   (10.76,6.13,146.23,.07,.29,921),(16.884,6.48,146.05,.031,.49,561),
                                   (23.24,6.42,145.97,.009,.62,349)]:
                bellwave=np.zeros(sec(d))
                bell(bellwave,0,f,1,d,0,.48,.66)
                put(y,t,lp(bellwave,cut),v,p)
            y=cavity(y,2.84,.23,.036,1.13)
            # dry street foreground, no sea reverb
            for i,t in enumerate([15.922,16.475,17.069,17.698]):
                place(y,t,lp(prior('Walk'+str(i+1)),1290),.30,-.52+.118*i)
            place(y,18.39,sample('Alive'),.73)
            murmur(y,23.24,3,.026)
            wooden(y,24.718,1.21,.047,-.41)
            wooden(y,25.219,1.19,.043,-.39)
            breath(y,25.7,.53,.025,.31)
            put(y,26.39,utter(.51,'m','a',201,245,173,1.12,.23),.067,.28)
            murmur(y,26.799,2,.018)
            y=taper(y,.001,2.74)
        score,s=sf.read(ROOT/'结局分轨'/(k+'Music.wav'))
        assert s==S and len(score)==len(y)
        sf.write(ROOT/'结局分轨'/(k+'World.wav'),taper(y,.003,.417),S,subtype='FLOAT')
        music_level=env(T(32),0,.77,10.91,.77,12.28,0,14.1,0,14.64,.77) if stay else env(T(32),0,.71,17.8,.71,18.81,.41,22.86,.41,24.67,.64)
        write(k,taper(y,.003,.417)+score*music_level[:,None],-3.8,-21.6,1.27)
if __name__=='__main__':endings();still()
