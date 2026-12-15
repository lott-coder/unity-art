"""One independent clip per game event. No pre-roll before contact markers."""
from river import *

def thump(f,d=.16,k=2.6):
    t=tme(d);return (glide(t,f*k,f,.016)+air(t,90,580)*.21)*atk(t,.0012)*exp(-t*4.3/d)*end(t,.019)
def metal(f,d=.28):
    return ring(d,f,d*.22,(1,1.491,2.588,3.38,4.87,6.4),(1,.85,.45,.28,.25,.113))
def silk(d,f=600):
    t=tme(d);return (air(t,f,4100)+air(t,1700,6800)*.4)*atk(t,.002)*exp(-5*t/d)*(.32+.24*wander(t,140))*end(t,.018)
def printcue(key,d,parts,vol,pk,wet=.09,hi=9500,drive=1.25):
    x=stereo(d)
    for row in parts:add(x,*row)
    if wet:x=space(x,min(d*.62,.67),wet,.011)
    return save(key,x,vol,pk,hi=hi,drive=drive,short=True)

def action():
    seed('衣袂')
    for i,k in enumerate(('Light','Light2','Light3')):
        d=(.185,.175,.209)[i]; f=(455,562,372)[i]; p=(-.32,.41,-.47)[i]
        t=tme(d)
        edge=osc(np.interp(t/d,[0,.2,.47,1],[1180,1830,860,420])*(f/480))
        printcue(k,d,[(0,swish(d,215,2240,.238),.85,np.linspace(p,-p,len(t))),
                      (.008,edge*sin(pi*t/d)**1.6,.069,-p),(.021,metal(f*1.74,.142),.294,p),
                      (.009,silk(.07),.24,p),(.045,thump(141,.09),.3)],-23.4-i*.15,-10,.041,7400)
    t=tme(.337)
    printcue('Heavy',.354,[(0,swish(.316,92,1090,.292),1.25,np.linspace(.57,-.57,n(.316))),
          (.026,swish(.202,243,2070,.23),.45,-.18),(.029,metal(357,.216),.29),
          (.056,thump(70,.239),.78),(.105,silk(.17,390),.48,-.3),(.138,swish(.182,134,906,.36),.43,-.35)],-20.8,-8,.068,6400)
    printcue('Switch',.159,[(0,wood(1068,.053),.54),(.024,swish(.113,700,3900),.36),
         (.043,metal(1294,.101),.48),(.055,wood(754,.068),.35)],-24.1,-10,.039,8400)
    for i,k in enumerate(('Touch','Touch2','Touch3')):
        f=(158,139,180)[i]
        printcue(k,(.083,.089,.078)[i],[(0,wood(f*3.91,.051),.66),(.002,thump(f,.08),.96),
            (.003,silk(.047,410),.65),(.012,wood(f*2.13,.042),.48),(.019,thump(217,.049),.29)],-25.6,-11.8,0,5400)
    # Brace, abruptly cut, then open to a single falling fracture at the end of hitstop.
    first=stereo(.076)
    for row in [(0,metal(695,.16),.47),(0,wood(970,.057),.81),(.003,thump(90,.145),1.18),(.001,silk(.071),.69),
                (.015,metal(1067,.064),.26,-.11)]:add(first,*row)
    first*=end(tme(.076),.006)[:,None]
    out=stereo(.39)
    for row in [(0,wood(452,.104),.64),(.003,thump(62,.278),1.5),(.004,metal(437,.311),.54),(.012,swish(.155,120,980),.65)]:
        add(out,*row)
    for j in range(13):add(out,rand(.004,.135),wood(rand(720,2210),.067),rand(.05,.22),rand(-.74,.74))
    x=stereo(.495);add(x,0,first);add(x,.105,space(out,.348,.15,.02))
    save('Break',x,-16.6,-5.8,short=True,hi=8900)
    printcue('Hurt',.322,[(0,wood(321),.94),(.002,silk(.132,235),1.22),(.004,thump(73,.227,3.4),1.7),
        (.027,swish(.18,147,1330,.194),.64),(.041,thump(49,.244),.74),(.061,wood(270),.45)],-18.2,-6.4,.081,4800)
    t=tme(.176)
    alarm=metal(1180,.176)+.43*metal(1205,.176)
    envA=env(t,0,0,.004,1,.039,.53,.057,.05,.069,.11,.078,.91,.124,.45,.176,0)
    printcue('Warning',.215,[(0,alarm*envA,.58),(0,wood(1420,.057),.55),(.065,metal(1533,.145),.566),(.067,metal(1514,.139),.22),(.01,swish(.097,583,2800),.249),(.004,swish(.163,671,3022,.4),.24)],-17.9,-7.2,.067,6200)
    t=tme(.59)
    g=stereo(.699)
    for p in (-1,1):
        add(g,.008,swish(.59,245,1740,.735),.66,p*np.linspace(.87,0,len(t)))
        add(g,.061,swish(.41,376,3030,.86),.49,p*np.linspace(.49,.08,n(.41)))
    for i,f in enumerate((587,880,1175)):
        add(g,.009+i*.071,metal(f,.201),.39-i*.036,.28*(-1)**i)
    add(g,.436,wood(460),.9);add(g,.445,thump(99,.182),1.11)
    save('Gather',space(g,.475,.152),-20,-7.8)
    # Full-circle return. Onset has a pocket for the simultaneous local break.
    g=stereo(1.16); t=tme(.53)
    add(g,0,swish(.279,185,2740,.74),.78,.22)
    add(g,.025,metal(292,.306),.39);add(g,.102,swish(.53,109,2080,.347),.83,sin(2*pi*t/.48)*.69)
    add(g,.24,thump(55,.51,3.18),1.67);add(g,.24,metal(292,.78),.68);add(g,.245,wood(297,.13),.9)
    add(g,.257,silk(.394,503),1.02,.18)
    for j in range(4):add(g,.28+j*.056,metal(choose([587,880,1174]),.34),.17,rand(-.6,.6))
    add(g,.325,swish(.594,164,1260,.22),.52,-.41)
    save('Finish',space(g,.714,.24),-17.8,-5.6,hi=8500)
    printcue('Jump',.426,[(0,wood(330),.34),(.004,thump(123,.092),.53),(.012,swish(.29,295,1883,.242),.6,-.1),
           (.039,silk(.21,870),.44),(.075,swish(.32,631,2990,.31),.29,.21)],-21.7,-8.9,.105)
    printcue('Land',.203,[(0,thump(96,.161),.78),(0,wood(440,.073),.52),(.026,silk(.159,290),.62),
                (.042,wood(623),.3,.14),(.063,thump(185,.087),.24)],-22.3,-9.6,.075,6500)
    for j,name in enumerate(['Step','Step2','Step3']):
        printcue(name,.118,[(0,thump(156+j*14,.094),.6),(.001,wood(469-j*36,.067),.62),
                 (.017,silk(.09,360),.43),(.026,wood(rand(440,750),.062),.27)],-30,-16.1,.04,5800)
    printcue('Oar',.535,[(0,wood(298,.114),.62),(.031,wood(399),.37),(.052,swish(.319,180,760),.45),
                 (.066,splash(.44,.91),1.27,.16),(.171,thump(106),.66)],-23.4,-8.7,.11,6550)
    printcue('Menu',.165,[(0,wood(1164,.062),.68),(.01,ring(.141,880,.043),.48),(.016,wood(1683,.074),.21)],-24.7,-10.9,.067)
    printcue('Back',.189,[(0,wood(934,.071),.51),(.016,silk(.127),.28),(.038,wood(584,.096),.78),
                (.039,ring(.12,440,.043),.4)],-25.6,-11.1,.047)
if __name__=='__main__':action()

