"""第二体使用原角色 ID，独立 prefab ZeroCrown。"""
from crown_ink import *
from pathlib import Path
import json
root=Path(__file__).resolve().parent
def config(game):
    cfg=game/'Assets/Resources/Backbeat/Config'
    read=lambda k:json.loads((cfg/(k+'.json')).read_text(encoding='utf-8-sig'))
    data=json.loads((root/'timing.json').read_text(encoding='utf8'))
    x={r['id']:[r[k]for k in ('windup','active','recovery')]for r in read('tbhazard')if r['id'].startswith('Zero')}
    m={r['id']:r['value']for r in read('tbmix')}
    assert x==dict(ZeroRing=[55,12,62],ZeroCut=[52,10,58],ZeroRush=[47,19,66],ZeroMute=[72,10,55],ZeroCrash=[48,10,72])
    assert [m[k]for k in ['ZeroShift','ZeroFollow','ReverseDelay']]==[78,18,34]
    data.update(x);loadtimes(data)
    return dict(**x,**{k:m[k]for k in m if k.startswith(('Zero','Mute','Reverse'))})
def rig(up=(106,-225,-63,.82,.94),lo=(116,-114,58,.43,.94),spin=0,dy=0,w=1,light=1,grow=1,split=0,fall=0):
    return grow,spin,dy,w,light,up,lo,split,fall
def handrail(r,**kwargs):
    return tuple(kwargs.get(k,v) for k,v in zip('grow spin dy w light up lo split fall'.split(),r))
def pose(**kw):
    return setp(base(ZE),**kw)
def fold(p,r):return p,r
stand=pose(y=106,x=0,body=-4,gaze=6,l=(32,0,0),r=(-30,0,0),a=cue(33,-41,-53),b=hand(137,78,60),swing=17)
q0=(stand,rig())
sil=base(ZE)
# Each hand uses x, y, pitch, finger spread and size. The two pairs keep separate timing.
loadwide=rig((77,-216,-71,.36,.96),(95,-125,65,.08,1.02),-9,1,.88)
openwide=rig((111,-234,-17,.96,1.05),(122,-102,28,.9,1),2,-3,.99)
curtain=rig((119,-228,1,1,1.04),(129,-133,7,1,1),0,-6,.99)
curl=rig((84,-248,-61,.08,1.14),(104,-208,-78,.01,.99),-9,-26,.84)
raised=rig((68,-292,-87,0,1.31),(107,-244,-71,0,1.23),-1,-13,.92)
impact=rig((118,-29,82,0,1.29),(83,-24,88,0,1.1),9,20,.88,1,1,.37)
recoil=rig((118,-68,72,.19,1.11),(78,-51,62,.12,.92),-4,24,.93)
soft=rig((93,-146,57,.56,.93),(116,-86,73,.6,.89),9,20,.89)
off=rig((87,-97,70,.6,.95),(105,-53,100,.36,.94),27,29,.73,0,1,.52)
broken=rig((74,-128,79,.38,.85),(97,-72,82,.5,.95),24,22,.76,0,1,.49)
dead=rig((107,-23,171,.22,.78),(71,-18,165,.08,.62),58,47,.76,0,1,.54,1)
closed=rig((65,-142,-80,0,.78),(60,-121,83,.22,.73),0,0,.76,1,0)
a=pose(y=88,body=26,gaze=39,l=(38,-1,0),r=(-33,0,0),a=F(66,-49,-24),b=F(43,-43,-51),swing=-20)
b=pose(y=107,body=-13,gaze=-29,l=(40,0,0),r=(-37,0,0),a=hand(-22,-52,-48),b=hand(187,216,226),swing=36)
c=pose(y=104,body=6,gaze=6,l=(45,0,0),r=(-41,0,0),a=hand(11,-9,1),b=hand(175,170,180),swing=43)
d=pose(y=95,body=4,gaze=-11,l=(45,0,0),r=(-41,0,0),a=F(8,-47,-74),b=F(156,235,252),swing=35)
e=pose(y=69,body=38,gaze=40,l=(49,0,0),r=(-48,0,0),a=F(35,61,77),b=F(139,106,91),swing=38)
f=pose(y=81,body=33,gaze=45,l=(44,0,0),r=(-42,0,0),a=hand(64,42,47),b=hand(94,58,27),swing=-5)
g=pose(y=92,body=19,gaze=11,l=(33,0,0),r=(-40,0,0),a=cue(31,-23,-5),b=cue(53,-46,-81),swing=29)
def joinkeys(out):
    def new(name,n,ks,step=5,loop=False):animate(out,name,n,ks,step,loop)
    brace=pose(y=92,body=-28,gaze=-30,a=hand(48,12,21),b=hand(165,254,254),swing=31,hurt=1)
    squeeze=setp(a,y=73,gaze=49,body=44,swing=14,hurt=1)
    crest=setp(b,y=111,body=-13,gaze=-27,swing=37,a=hand(-48,-62,-51),b=hand(199,232,237))
    split1=handrail(closed,grow=.165,spin=-21,split=.9)
    split2=handrail(loadwide,grow=.42,spin=-31,split=1.08,dy=-14)
    new('ZeroShift',78,[(0,(brace,closed)),(5,(setp(brace,body=-12,gaze=-19,hurt=0),closed)),(12,(a,handrail(closed,grow=.06))),(19,(squeeze,split1)),(23,(setp(squeeze,y=78,gaze=7),split2)),(30,(b,handrail(curl,grow=.92,spin=-22,split=.97))),(35,(crest,handrail(raised,spin=6,split=.6))),(40,(setp(crest,body=-9,swing=53),handrail(raised,spin=11,split=.49))),(47,(c,handrail(openwide,spin=-5,split=.17))),(54,(setp(c,y=96,gaze=13,swing=-5),handrail(openwide,spin=-8,dy=17))),(62,(g,handrail(q0[1],spin=7,dy=8))),(71,q0),(77,q0)],4)
    low=setp(stand,y=102,gaze=13,swing=6,b=hand(136,70,59))
    hi=setp(stand,y=108,gaze=0,swing=34,a=cue(20,-44,-61))
    new('Idle',60,[(0,q0),(16,(low,handrail(q0[1],spin=3,dy=4,up=(105,-215,-59,.82,.94)))),(30,q0),(45,(hi,handrail(q0[1],spin=-4,dy=-7,lo=(115,-121,48,.32,.96)))),(60,q0)],7,True)
    new('Frenzy',36,[(0,(g,loadwide)),(9,(setp(g,y=86,swing=-4),handrail(loadwide,spin=-1,dy=6))),(22,(setp(g,gaze=-3,y=98),handrail(loadwide,spin=6,dy=-5,up=(104,-230,-59,.71,1)))),(36,(g,loadwide))],6,True)
    new('Armored',6,[(0,(shield(stand),handrail(q0[1],spin=-4))),(2,(shield(hi),q0[1])),(4,(low,q0[1])),(5,q0)])
    # Split second telegraphs. The shared Feint uses a vertical gathering motion at tick 0-17.
    wait=(setp(g,y=86,body=13,swing=-6),handrail(loadwide,spin=6,dy=13))
    nextbeat=(setp(g,x=-4,body=-6,y=96,gaze=-4),handrail(curl,dy=-9))
    reverse=(setp(g,x=4,y=83,body=-14,gaze=1,a=cue(26,-10,-13)),rig((86,-217,-15,.51,1),(104,-102,33,.34,.9),-14))
    new('Feint',34,[(0,wait),(7,(g,loadwide)),(15,nextbeat),(17,nextbeat),(24,reverse),(33,(setp(reverse[0],gaze=10),handrail(reverse[1],spin=-8)))],4)
    pull=setp(c,body=-3,gaze=-9,y=108,a=hand(8,-26,-15),b=hand(163,201,193))
    air=setp(c,y=98,body=14,gaze=11,swing=-9)
    new('ZeroMuteWindup',72,[(0,q0),(11,(a,loadwide)),(20,(setp(a,y=93,gaze=-6),handrail(loadwide,spin=7))),(34,(pull,openwide)),(55,(c,handrail(openwide,spin=-4))),(65,(setp(c,y=98,gaze=9),handrail(openwide,spin=-2,dy=5))),(71,(setp(c,a=F(15,-21,-18),b=F(149,200,167)),loadwide))],6)
    new('ZeroMuteActive',10,[(0,(setp(c,y=109,gaze=-9,body=-5),curtain)),(4,(c,curtain)),(9,(air,handrail(curtain,dy=8)))])
    new('ZeroMuteRecovery',55,[(0,(air,openwide)),(11,(f,soft)),(27,(setp(f,y=87,gaze=39),soft)),(45,(low,q0[1])),(54,q0)],7)
    raisedbody=setp(d,y=105,gaze=-20,body=-11,a=F(-24,-85,-91),b=F(211,257,254),swing=32)
    new('SecondZeroCrashWindup',48,[(0,nextbeat),(9,(d,curl)),(22,(raisedbody,raised)),(34,(setp(raisedbody,y=99,gaze=6),handrail(raised,spin=6,dy=2))),(42,(setp(raisedbody,y=92,gaze=19),handrail(raised,spin=-4))),(47,(setp(d,y=78,body=23,gaze=30),handrail(curl,dy=7,up=(105,-182,-5,0,1.24),lo=(117,-130,19,0,1.06))))],5)
    new('SecondZeroCrashActive',10,[(0,(e,impact)),(3,(setp(e,y=62,gaze=52,swing=55),impact)),(6,(setp(e,y=71,gaze=29),recoil)),(9,(e,handrail(impact,dy=13)))],4)
    new('ZeroCrashRecovery',72,[(0,(e,handrail(impact,dy=13))),(9,(setp(f,y=75,gaze=55),recoil)),(24,(f,soft)),(41,(setp(f,swing=11,gaze=33),handrail(soft,dy=15))),(61,(low,q0[1])),(71,q0)],7)
    new('Out',88,[(0,(brace,handrail(q0[1],spin=-5))),(7,(setp(brace,gaze=-47),handrail(raised,light=.4,split=.44))),(14,(a,broken)),(25,(setp(b,drop=1,hurt=1),handrail(openwide,spin=-18,light=.1,split=.74))),(30,(setp(b,swing=45,gaze=-51,drop=1),handrail(openwide,spin=-14,light=.1,split=1))),(39,(setp(f,drop=1.6,y=69,b=hand(78,45,28)),off)),(46,(setp(f,x=-13,y=53,body=48,gaze=60,a=hand(52,29,28),b=hand(55,9,-9),drop=1.7),handrail(off,fall=.59))),(52,(setp(f,x=-10,y=52,body=67,gaze=77,a=hand(44,10,55),b=hand(50,-14,-4),drop=2),dead)),(57,(setp(f,x=-9,y=56,body=62,gaze=71,a=hand(44,10,56),b=hand(50,-14,-4),drop=2),handrail(dead,fall=.96))),(66,(setp(f,x=-8,y=51,body=67,gaze=77,a=hand(44,10,55),b=hand(50,-14,-4),drop=2),dead)),(87,(setp(f,x=-8,y=51,body=67,gaze=77,a=hand(44,10,55),b=hand(50,-14,-4),drop=2),dead))],5)

def existing(name,p,t,n):
    # Deployed upper/lower hands follow torso recoil with separate amount of drag.
    rate=t/max(1,n-1); fl=p[8]; y=p[1]; lean=p[2]
    if name=="Flung" and t in (3,13,25) or name=="Crash" and t==12:p=setp(p,x=p[0]+5)
    if lean<-35 and p[7][0]>135:p=setp(p,b=hand(157,277+fl*.16,279))
    if name=='Walk':
        z=sin(2*pi*t/n);return setp(p,b=hand(141,85+9*z,62)),rig((106,-226-8*z,-49+7*z,.72,.89),(110,-112+11*z,47+9*z,.52,.87),4*z,fl*.42)
    if 'ZeroCut' in name:
        if 'Windup' in name:
            ra=rig((58,-270,-80,1,.87),(111,-214,-57,.69,.85),5,-22,.79)
            r=mix(q0[1],ra,bound(rate*2.75))
            return p,handrail(r,spin=r[1]+fl*.18)
        if 'Active' in name:
            return p,rig((71,-116,81,1,.92),(94,-84,85,.83,.91),15+rate*4,23,.72)
        return p,mix(soft,q0[1],bound((rate-.39)*1.65))
    if 'ZeroRush' in name:
        if 'Active' in name and t==0:p=setp(p,x=p[0]-5)
        chase=rig((68,-159,-20,.24,.78),(86,-95,12,.22,.82),-31,21,.84)
        if 'Windup'in name:
            ready=rig((86,-177,-38,.3,.85),(110,-96,31,.08,.86),-12,12,.85)
            return p,mix(ready,chase,bound(rate*1.36))
        if 'Active'in name:return p,handrail(chase,spin=-29+14*rate,dy=21+6*rate)
        return p,mix(chase,q0[1],bound((rate-.18)*1.22))
    if name in ('Break','Broken'):
        r=mix(q0[1],broken,bound(t/11) if name=='Break' else 1)
        return p,handrail(r,light=0,spin=r[1]+fl*.26,dy=r[2]+fl*.24)
    if name=='Down':
        r=mix(handrail(dead,fall=.79),broken,bound(rate*1.3))
        return p,handrail(r,light=0)
    if name in ('Flung','Collision','Crash','Launch','Spin','AirHit','AirHit2','Scoop','Smash','Fall','Rebound','Jump'):
        pitch=bound(lean/58,-1,1)
        return p,rig((101,-154+pitch*17,26+pitch*28,.34,.79),(90,-87-pitch*18,47,.3,.76),pitch*47+fl*.4,11,.71,0,1,.4)
    r=handrail(broken,dy=bound(fl*.3+11,-8,21),spin=lean*.7+7,up=(91,-163+lean*.4,33+fl*.27,.63,.88))
    return p,r
def build():
    out={};joinkeys(out)
    for name,(n,loop,keys)in poses(ZE).items():
        if name in out or 'ZeroRing'in name or 'SecondZeroCut'in name or name.endswith('Armor') or name=='Recovery':continue
        out[name]=n,loop,{t:existing(name,p,t,n)for t,p in keys.items()}
    out['Recovery']=out['ZeroMuteRecovery']
    out['ZeroCrashWindup']=out['SecondZeroCrashWindup']
    out['ZeroCrashActive']=out['SecondZeroCrashActive']
    for name,(n,loop,keys)in list(out.items()):
        if name.endswith(('Windup','Active','Feint')):
            out[name+'Armor']=n,False,{t:(shield(p),handrail(r,spin=r[1]+2,dy=r[2]+3))for t,(p,r)in keys.items()}
    assert out['ZeroShift'][2][77]==out['Idle'][2][0]
    return out
