"""The lead is outside the two animated clips. Calls use seconds of animation time."""
from hills import *
def chord(f,at,notes,d,v,k='bow'):
    for i,n in enumerate(notes):f.tone(at+i*.016,k,n,v*(.93+.08*(i%2)),d,(-.51 if i%2 else .42)/(1+i*.1))
def lead():
    f=Fx('EndingAudio/Offer',2.7)
    f.tone(.04,'felt',50,.51,2.3)
    f.tone(.19,'harp',57,.38,1.81)
    chord(f,.21,[50,57,64],1.9,.154,'choir')
    f.tone(1.02,'qin',69,.3)
    f.tone(1.57,'qin',71,.265)
    f.brush(.82,1.87,291,2122,.177)
    f.print(-6,-24,.29,2.53)
def wake():
    # One-shot at EndingShot.Wake (4.18 s in the sequence)
    f=J('Wake',7.84)
    f.bend(.038,139,244,.115,1.296,.489)
    f.hit(.31,1140,.109,.37,m=.94)
    breathe(f,1.26,61,.347)
    for i in range(6):
        t=1.85+i*.116
        f.brush(t,1.02,2700,370,.136,0,.57)
        f.crack(t+.013,26,.73,510,2601,.059)
    f.air(2.211,235,1609,.222,.733,.069)
    f.beat(3.19,76,.481,.185,h=.5)
    f.brush(3.24,2.44,118,1324,.226)
    for dt in (.12,.23,.49,.83,1.12,1.52,1.78):
        f.hit(3.24+dt,u(128,336),.224,.167,u(-.67,.62))
    f.beat(5.43,59,.727,.37,h=.54)
    f.beat(5.875,94,.244,.172,h=.33)
    f.print(-7,-23,.266,2.7)
def rise():
    f=Fx('EndingAudio/Rise',10.1)
    # seed, eyelids, drift, compression, rise and three terraces
    f.tone(0,'qin',74,.496,.96)
    for i,n in enumerate([62,69,74,78,81,86]):f.tone(.18+i*.136,'harp',n,.36,.85,-.54+.191*i)
    chord(f,0,[38,57,62,66],1.325,.203)
    chord(f,1.43,[43,50,59,66],1.68,.205,'choir')
    for t,n,d in [(1.52,69,.29),(1.84,71,.33),(2.16,74,.91),(3.12,78,.29),(3.44,76,1.123)]:
        f.tone(t,'flute',n,.37,d)
        f.tone(t+.033,'harp',n-12,.3,d)
    chord(f,3.27,[40,52,59,64,71],1.124,.218)
    f.tone(4.56,'deep',37,.491)
    chord(f,4.665,[35,47,54,62,66],1.064,.235)
    chord(f,5.83,[31,50,55,59,67],1.056,.245)
    chord(f,6.94,[38,50,57,62,66,74],1.327,.237)
    f.tone(6.932,'deep',36,.653)
    for j,n in enumerate([47,54,59,62,66,71,67,69,71,74,79,81,86]):
        f.tone(4.67+j*.188,'silk',n,.291,.7,-.52+j*.086)
    for t,n in [(4.712,59),(5.278,62),(5.842,67),(6.406,69),(6.971,74)]:
        f.tone(t,'alto',n,.341,.612 if n!=74 else 1.075)
    for i,(n,k) in enumerate([(74,'qin'),(76,'flute'),(81,'glass')]):
        t=7.22+i*.71
        f.tone(t,k,n,.346,.558,-.62+i*.62)
        f.tone(t+.245,'harp',n+7,.259,.605,-.62+i*.62)
    chord(f,8.388,[33,52,57,62,64],1.471,.211)
    # pickup heard before the inserted gathering
    for j,(a,n,d) in enumerate([(8.16,69,.276),(8.46,71,.29),(8.76,74,.85),(9.66,78,.264),(9.96,76,.151)]):
        f.tone(a,'flute',n,.329,d)
        f.tone(a,'felt',n-12,.252,d)
    f.print(-4.8,-20.1,.272,2.86)
def gather():
    f=J('Together',4.8)
    chord(f,.001,[45,57,62,64],4.29,.102,'choir')
    for i,(k,n) in enumerate([('bamboo',69),('silk',71),('glass',76)]):
        at=i*1.6
        f.tone(at+.046,k,n,.307,.925,-.52+i*.52)
        f.tone(at+.462,'harp',n+7,.171,.76,-.52+i*.52)
        f.tone(at+.896,'felt',n-12,.211,.833)
        if i==0:
            f.hit(.073,1119,.164,.156,-.42,.94)
            f.liquid(.168,.731,.078,18)
        if i==1:f.brush(1.768,.876,1587,2880,.083,0,.5)
        if i==2:f.hit(3.592,1723,.07,.37,.46,.97)
    f.print(-7,-24,.262,2.37)
def answer(f,at,travel,foot):
    chord(f,at,[33,52,57,62,64],.671,.17)
    # E suspended over the cut, then B, A, landing D at 10.95 seconds
    for t,n,d in [(0,76,.232),(.255,71,.264),(.549,69,.27),(.85,74,1.324)]:
        f.tone(at+t,'flute' if travel else 'felt',n,.419,d)
        f.tone(at+t,'alto',n-12,.292,d)
        f.tone(at+t,'silk',n,.243,d)
    chord(f,at+.821,[38,50,57,62,66,69],1.65,.235)
    f.tone(at+.842,'deep',38,.568)
    f.tone(at+.86,'glass',86,.235,1.78)
    for i,n in enumerate([50,57,62,66,69,74,78,81]):
        f.tone(at+.84+i*.115,'harp',n,.274,.95,-.56+.16*i)
    if foot:
        # sample of the first paw reaching ground minus GatherAt, then the other legs
        for a in sorted([min(17.86,10.03+j+k*3.09+.92)-10.1 for j in (.52,0,2.08,1.54) for k in range(3) if 10.03+j+k*3.09<=17.2]):
            f.beat(at+a,59,.747*(1-a*.048),.217,h=.56)
            f.air(at+a,94,550,.189,.42)
            f.crack(at+a,14,.232,328,1070,.103)
def branch(travel):
    f=Fx('EndingAudio/'+('Travel' if travel else 'Stay'),7.9)
    answer(f,0,travel,travel)
    chord(f,2.417,[31,50,55,59,62],1.44,.207)
    chord(f,3.93,[33,52,57,62,64],1.439,.196)
    chord(f,5.52,[38,50,57,62,66,74],1.757,.184,'choir' if not travel else 'bow')
    if travel:
        f.brush(1.72,5.81,381,2014,.092)
        for t,n,d in [(2.41,79,.67),(3.15,78,.234),(3.41,74,.49),(3.93,76,.77),(4.705,71,.51),(5.22,69,.26),(5.51,74,1.71)]:
            f.tone(t,'flute',n,.366,d)
            f.tone(t+.022,'qin',n-12,.295,d)
        for i,n in enumerate([55,59,62,67,71,74,57,62,64,69,71,76,62,69,74,78]):
            f.tone(2.41+i*.258,'silk',n,.194,.49,.38)
    else:
        breathe(f,4.38,55,.226)
        for i,n in enumerate([71,74,79,76,74,69,66,62]):
            f.tone(2.42+i*.514,'felt',n,.397,1.33,.32)
            f.tone(2.46+i*.514,'harp',n-12,.334,1.073,-.4)
        f.hit(5.628,1128,.092,.23,-.55,.93)
    f.print(-4.7,-19.9,.286,2.66)
def common():
    # The current two-source player requests the same key before either ending.
    # A second echo at +4.8s lets either cut rest on the same landing tone.
    f=J('Ending',25.5)
    for t,key in [(0,'Offer'),(2.7,'Rise')]:
        x=sf.read(OUT/'EndingAudio'/(key+'.wav'),dtype='float32')[0]
        f.put(x,t,1)
    c=Fx('middle',12.7)
    answer(c,0,True,False)
    chord(c,2.42,[31,50,55,59,62],1.14,.183)
    chord(c,3.62,[33,52,57,62,64],1.137,.181)
    for i,n in enumerate([69,71,74,78]):
        c.tone(2.862+[0,.3,.6,1.5][i],'qin',n,.369,.735)
    answer(c,4.8,False,False)
    chord(c,7.233,[38,50,57,66],1.898,.152,'choir')
    for i,n in enumerate([74,69,66,62]):
        c.tone(7.667+i*.669,'harp',n,.27,1.49,.31)
    chord(c,9.88,[38,57,62,66],2.08,.165)
    c.tone(10.16,'glass',81,.124,1.526)
    f.put(master(room(c.x,.268,2.273,False),-21,-5),12.8)
    f.print(-4.8,-20.7,0)
if __name__=='__main__':
    lead();rise();wake();gather();branch(True);branch(False);common()

