"""Nonlexical singing and vocal crowd. Articulated source + filter. No recorded speech."""
from river import *
vowels={'a':(794,1243,2680),'o':(483,877,2540),'i':(287,2257,3020),'e':(561,1847,2540),
        'u':(346,742,2282),'n':(293,1392,2220),'y':(430,2110,2890),'h':(700,1120,2660)}
def voice(d,contour,tract,scale=1,song=False,strong=False):
    t=tme(d)
    v=sin(2*pi*rand(4.8,6.18)*t)*atk(t,.26)
    pitch=np.interp(t,*zip(*contour))*(1+(.014 if song else .009)*v+.007*wander(t,19)+rand(-.006,.006))
    phase=(np.cumsum(pitch*(1+.009*rng.normal(size=len(t))))/SR)%1
    z=np.where(phase<.385, .5-.5*cos(pi*phase/.385), np.where(phase<.56,.5+.5*cos(pi*(phase-.385)/.175),0))
    z=unit(np.diff(z,prepend=0))
    z+=.117*air(t,1900,6530)*(.5+phase)
    z+=.064*air(t,185,3100)
    y=0
    for at,vowel,strength in tract:
        f1,f2,f3=np.array(vowels[vowel])*scale
        q1=105 if not song else 135
        q2=152 if not song else 206
        # Softened upper resonance to set the crowd behind the waterline.
        u=1.12*filt(z,f1,f1/q1)+.576*filt(z,f2,f2/q2)+.2*filt(z,f3,f3/236)+.024*z
        w=[1 if p==at else 0 for p,_,_ in tract]
        y+=np.interp(t,[p for p,_,_ in tract],w)*strength*u
    y=hp(y,102)
    shape=atk(t,min(d*.181,.048 if song else .022))*end(t,min(d*.24,.119 if song else .045))
    return unit(y)*shape*(.932+.085*wander(t,13)+v*.056)
def chatter(x,length,at,p,f,g,num):
    scale=rand(.87,1.02) if f<157 else rand(1.012,1.175)
    for j in range(num):
        d=rand(.112,.264)+(j==num-1)*.093
        k=f*rand(.88,1.19)
        curve=[(0,k*rand(.8,1.1)),(.49*d,k*rand(.97,1.19)),(d,k*(rand(.71,.91) if j==num-1 else rand(.821,1.22)))]
        a=choose("aeiaou");v=choose("aoenuia")
        tone=voice(d,curve,[(0,choose('nieu'),.41),(d*.42,a,1),(d,v,.76)],scale)
        add(x,at,tone,g*rand(.66,1.12),p,True)
        if rand()<.48:
            t=tme(.055); add(x,at-.027,air(t,1510,5440)*sin(pi*t/.055),g*.341,p,True)
        at+=d+rand(-.031,.063)
def market(length,intensity):
    x=stereo(length)
    # Small groups overlap, with some nearby replies and breaths.
    for i in range(int(intensity*length)):
        f=choose([109,126,146,175,195,212])
        at=rand(0,length)
        chatter(x,length,at,rand(-.88,.88),f,rand(.17,.48),int(rand(3,10)))
    for i in range(int(length/7)):
        p=choose([-1,1])*rand(.39,.73)
        at=i*7+rand(.1,2.15)
        chatter(x,length,at,p,rand(135,184),.72,5)
        chatter(x,length,at+1.347,p*.59,rand(190,222),.68,4)
    return space(filterloop(x,194,2420,True),1.06,.621,.024,True,2180)
def singer(length):
    x=stereo(length)
    phrases=[
      (2.53,1.58,[(0,259),(.16,293),(.52,296),(.77,345),(.9,329),(1.07,293),(1.58,279)],
         [(0,'i',.48),(.18,'a',1),(.83,'a',.79),(1.39,'e',.88),(1.58,'i',.46)]),
      (4.12,1.87,[(0,276),(.19,257),(.58,267),(.67,231),(.81,221),(1.59,219),(1.87,194)],
         [(0,'y',.45),(.284,'a',1),(.77,'o',.83),(1.87,'u',.42)]),
      (8.52,1.12,[(0,175),(.17,219),(.53,222),(.78,260),(1.12,264)],
         [(0,'e',.53),(.22,'e',.88),(.59,'i',.66),(.82,'a',1),(1.12,'a',.73)]),
      (9.59,2.16,[(0,265),(.21,295),(.81,291),(1.02,317),(1.18,294),(1.61,262),(2.16,255)],
         [(0,'i',.35),(.19,'a',1),(1.53,'a',.83),(2.16,'n',.52)]),
      (11.86,1.26,[(0,223),(.27,191),(.41,205),(.76,221),(1.26,211)],
         [(0,'y',.54),(.2,'o',1),(.77,'o',.68),(1.26,'u',.43)]),
      (24.67,1.84,[(0,189),(.25,221),(.49,233),(.61,264),(.76,278),(1,294),(1.84,292)],
         [(0,'n',.42),(.37,'a',.97),(.649,'i',.54),(.96,'a',1),(1.84,'e',.57)]),
      (26.48,1.85,[(0,283),(.19,261),(.73,259),(.94,221),(1.85,215)],
         [(0,'e',.66),(.37,'i',.51),(.934,'a',1),(1.85,'n',.37)]),
      (29.1,2.86,[(0,201),(.24,197),(.53,218),(.97,193),(1.17,172),(1.49,151),(2.86,146)],
         [(0,'y',.47),(.22,'a',1),(.92,'e',.73),(1.39,'o',.91),(2.86,'u',.41)])]
    for at,d,c,v in phrases:
        z=voice(d,c,v,1.118,True)
        add(x,at,z,.53,.42,True);add(x,at+.218,z,.097,-.54,True)
    return space(filterloop(x,145,2060,True),2.72,1.05,.082,True,1560)
def call():
    seed('浅滩')
    x=stereo(2.8)
    for at in (0,.988):
        t=tme(.11)
        add(x,at,air(t,3210,7000)*sin(pi*t/.11),.22)
        add(x,at+.057,voice(.256,[(0,214),(.074,258),(.256,191)],[(0,'i',.69),(.064,'o',1),(.256,'u',.65)],.99))
        add(x,at+.289,voice(.361,[(0,165),(.157,266),(.361,218)],[(0,'n',.62),(.118,'i',1),(.361,'n',.76)],.99))
        if at:add(x,at+.621,voice(.665,[(0,205),(.138,236),(.344,218),(.665,159)],[(0,'a',1),(.665,'a',.47)],.99))
    save('Call',space(filterloop(x,195,2670,False),1.88,.826,.069,False,1510),-23,-8)
if __name__=='__main__':call()

