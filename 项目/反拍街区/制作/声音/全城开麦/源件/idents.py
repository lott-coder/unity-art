"""Dial, signature records and eight new location idents."""
from action import *
import score
records={
 'Overload':('Break',[53,60,65],.051),'Breakwater':('Break',[60,58,53],.042),
 'SlideBase':('Air',[63,68,72],.039),'Retune':('Air',[72,68,77],.048),
 'Sustain':('Air',[70,75,82],.063),'LowCut':('Echo',[72,58,63],.043),
 'ReturnTicket':('Echo',[68,75,80],.047),'Soundboard':('Break',[53,65,72],.065),
 'Amplifier':('Power',[65,72,77],.036),'Afterglow':('Power',[77,72,68],.048),
 'EncoreShow':('Power',[65,77,84],.057),'Barricade':('Break',[60,53,48],.053)}
def effects():
    for k,(group,notes,r) in records.items():
        q=Cue('Proc'+k,.214 if r<.052 else .251)
        if group=='Power':
            q.a(0,load('SuperReady')[:n(.111)],.74)
        else:q.a(0,load('Proc'+group)[:n(.112)]*env(ts(.112),.00005,.024)[:,None],.69)
        for i,m in enumerate(notes):
            q.a(i*r,score.patch('Glass' if group in ('Air','Power') else 'Pan',m,.123),.47,.29*(-1)**i)
        if k in ('Overload','Barricade'):q.a(.02,transient(.16,98,.042),.34)
        if k in ('Retune','LowCut'):q.a(.039,wheel(.105,-.97,.8),.416)
        if k in ('Soundboard','SlideBase'):q.a(.023,pole(.076,1.26,.35),.19)
        q.print(.374,1.58,.102,.37,103)
def map_ui():
    for k,notes in [('ChooseBeat',[(0,72),(.048,68),(.096,70),(.152,65)]),('ChooseMio',[(0,65),(.078,72),(.142,77)])]:
        q=Cue(k,.294)
        if k=='ChooseMio':
            q.a(0,pole(.092,.99),.45)
            q.a(.095,pole(.082,1.157,.54),.35,.37)
            q.a(.066,rubber(.089,595,1103),.15,-.35)
        else:
            q.a(.019,wheel(.143,1.38,-.47),.52,-.34)
            q.a(0,drums('Rim'),.42,.27)
        q.tones(notes,.135,.53,'Bell' if k=='ChooseMio' else 'Chop')
        q.x*=env(ts(.294),.00009,.088)[:,None];q.print(.475,1.63,.084,.14)
    q=Cue('MapScan',.142)
    q.a(.002,tuner(.097),.53,np.linspace(-.54,.51,n(.097)))
    q.a(0,swoop(.119,395,1091,.008,.084),.37)
    q.a(0,dust(.132),.34);q.print(.341,1.63,.035)
    q=Cue('MapLock',.399)
    q.a(0,drums('Rim'),.43);q.a(.013,transient(.18,103,.067),.54)
    q.a(.029,wheel(.115,.99,.18),.31,-.29)
    q.tones([(.008,63),(.064,70),(.109,75)],.211,.48,'Chop')
    q.print(.472,1.67,.096)
    # For the grant callback, not a timer. Needle is a separate visual contact.
    q=Cue('RareInstall',.717)
    q.a(0,transient(.257,82,.082),.72)
    q.a(.012,rasp(.109,2300,8180,.023),.21,.23)
    q.a(.031,wheel(.167,.71,1.59),.34,-.41)
    q.tones([(0,65),(.064,72),(.124,77),(.196,80),(.31,84)],.284,.53,'Bell',.43)
    q.a(.208,drums('Open'),.19,.26)
    q.a(.103,note(.49,523,.141),.26,-.07)
    q.print(.504,1.65,.132,.27)
places=['Harbor','Overpass','Rink','Dock','Mirror','Theater','Plaza','Summit']
def locations():
    for k in places:
        q=Cue(k,1.239 if k not in ('Rink','Mirror') else .941)
        q.a(0,dust(.932),.29,.13)
        if k=='Harbor':
            q.a(0,airy(1.19,220,1760),.152,-.25)
            for j,f in enumerate([120,178]):q.a(.046,note(.876,f,.395,.04,.37,.079),.44,.27*(-1)**j)
            q.a(.32,grit(.735,27),.163,.46)
        elif k=='Overpass':
            q.a(.021,airy(1.117,183,4040,0,2.1),.34,np.linspace(-.78,.81,n(1.117)))
            q.a(.112,swoop(.934,387,118,.213,.317,1.38),.389,np.linspace(-.66,.69,n(.934)))
            q.a(.345,rasp(.273,280,970,.053),.17,.19)
        elif k=='Rink':
            for j,t in enumerate([0,.282,.472,.608]):
                q.a(t,body(.172,111+j*9,.23),.76/(1+j*.32),.18*(-1)**j)
            q.a(.054,rubber(.213,1184,765),.33,-.34);q.a(.519,rubber(.178,724,1381),.29,.37)
        elif k=='Dock':
            for j,t in enumerate([.003,.093,.187,.36,.53,.729]):
                q.a(t,shell(.256,303 if j%2 else 205,.056),.29,-.31 if j<3 else .34)
                q.a(t,rasp(.139,910,4167,.028),.22,.18)
            q.a(.471,swoop(.579,115,76,.021,.237),.43)
        elif k=='Mirror':
            for j,t in enumerate((0,.108,.203,.286)):
                q.a(t,grit(.102,11),.26/(j+1)**.5,.51*(-1)**j)
                q.a(t,score.patch('Glass',72+j*3,.304),.48/(j+1)**.25,-.45*(-1)**j)
            q.a(.278,airy(.537,710,4890),.156)
        elif k=='Theater':
            q.a(.006,tuner(.331),.57,.21)
            for j,t in enumerate((.06,.286,.542)):
                q.a(t,swoop(.261,724,741*(1+j*.39),.034,.112),.27,-.36*(-1)**j)
                q.a(t+.12,dust(.3),.43,.28)
        elif k=='Plaza':
            for j,t in enumerate((0,.182,.375,.589)):
                m=[72,68,70,65][j]
                q.a(t,score.patch('Pan',m,.345),.59,-.49)
                q.a(t+.059,score.patch('Glass',m+12,.353),.41,.51)
                q.a(t,drums('Clap'),.25,.16)
        elif k=='Summit':
            q.a(.002,tuner(.178),.52,-.29)
            for j,t in enumerate([.019,.221,.373,.481]):
                q.a(t,score.patch('Reed',41-j,.132-j*.017),.42,.32*(-1)**j)
            q.a(.539,swoop(.451,931,57,.011,.157,1.34),.58)
            q.a(.657,airy(.49,1806,231),.14)
        q.print(.433,1.61,.137,.31,39)
if __name__=='__main__':effects();map_ui();locations()

