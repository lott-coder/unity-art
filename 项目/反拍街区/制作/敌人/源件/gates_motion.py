"""Two standalone headliners. Angles and landmarks in 60 Hz simulation ticks."""
from gates_ink import *
import moves,impact,city_motion,json
A1=baton; P=palm
schedule={'SurgeRoll':(54,56,60),'SurgeFlood':(62,12,68),'PrismPair':(55,9,54),'PrismRow':(52,9,58),'PrismColumn':(50,9,66)}
follow=18
def load(project):
    global follow
    cfg=project/'Assets/Resources/Backbeat/Config'
    def read(key):return {r['id']:r for r in json.loads((cfg/(key+'.json')).read_text(encoding='utf-8-sig'))}
    h=read('tbhazard')
    for k in schedule:
        data=h[k]
        t=tuple(data[x] for x in ('windup','active','recovery'))
        assert t==schedule[k],(k,t)
    follow=int(read('tbmix')['GateFollow']['value'])
    return dict(schedule,GateFollow=follow)
def eased(dst,key,n,marks,step=5,loop=False):
    animate(dst,key,n,marks,step,loop)
def brace(q):
    x,y,l,g,left,right,a,b,fl,loss,h=q[:11]
    return strain(setp(q,x=x-3,y=y-2,body=l-5,gaze=g-12,swing=fl-9,hurt=1),.045,.97,-2,4,.76)
def common(k,out):
    drum=k==SG
    q=start(k)
    x,y,lean,tilt,l,r,a,b,*_=q
    def shift(arm,da,db,dc):return (arm[0]+da,arm[1]+db,arm[2]+dc,*arm[3:])
    def p(**changes):return setp(q,**changes)
    def add(name,n,items,step=5,loop=False):eased(out,name,n,items,step,loop)
    soft=p(body=lean+5,gaze=tilt+6,y=y-6,a=shift(a,9,6,7),b=shift(b,3,9,-8),swing=2)
    rise=p(body=lean-2,gaze=tilt-4,y=y+2,a=shift(a,-3,-5,-3),b=shift(b,-4,-4,3),swing=-18)
    add('Idle',60,[(0,q),(10,soft),(21,rise),(33,q),(42,soft),(51,rise),(60,q)],6,True)
    if drum:
        fierce=p(body=17,gaze=-7,y=81,a=A1(33,-16,-67),b=A1(152,192,239),swing=13)
        poised=setp(fierce,y=75,body=24,gaze=4,a=A1(57,3,-43),b=A1(156,156,212),swing=29)
    else:
        fierce=p(body=7,gaze=-6,y=96,a=A1(27,-36,-20,.98),b=P(165,196,202,'two'),swing=34)
        poised=setp(fierce,body=14,y=91,gaze=3,a=A1(43,-29,-10,.85),b=P(143,186,181,'two'),swing=12)
    add('Frenzy',36,[(0,fierce),(9,poised),(16,fierce),(26,setp(poised,swing=-9)),(36,fierce)],5,True)
    n=49 if drum else 40
    steps=[]
    for j in range(13):
        t=j/12
        def foot(s):
            s%=1;d=43 if drum else 35
            if s<.5:return (d*(1-4*s),-1,0)
            v=(s-.5)*2
            return (-d*cos(pi*v),-1-(17 if drum else 21)*sin(pi*v),13*sin(tau*v)+5*sin(pi*v))
        z=cos(t*tau)
        steps.append((round(n*t),p(y=y-3-4*sin(2*t*tau+.2),body=lean+5-4*z,gaze=tilt+4*z,l=foot(t),r=foot(t+.5),
                a=shift(a,17*z,8*z,-8*z),b=shift(b,-14*z,-16*z,-4*z),swing=14*z)))
    add('Walk',n,steps,5,True)
    add('Armored',6,[(0,brace(q)),(2,brace(rise)),(4,soft),(5,q)])
    # Adapt contact rhythms, maintaining distinct hand grips and weight.
    model=BA if drum else DJ
    src=moves.create(model);src.update(impact.r(model))
    moved={}
    city_motion.collision(model,moved)
    src.update(moved)
    neutral0=neutral(model)
    for name in 'Jump Launch Spin Fall Hurt HurtJab HurtElbow HurtKick HurtRush HurtHeavy Scoop AirHit AirHit2 Smash Rebound Down Flung Collision Crash'.split():
        cnt,loop,keys=src[name]
        def fit(pose):
            x0,y0,lean0,gaze,lf,rt,u,w,fl,loss,h=pose[:11]
            flat=y0<66 and lean0<-38
            up=name in ('Launch','Spin','Fall','AirHit','AirHit2','Scoop','Jump','Flung','Collision','Crash','Rebound','Smash')
            def grip(hand,near):
                a,b,c,typ=hand
                if drum:
                    if flat and near:return A1(23,-5,-3)
                    ang=(184 if near else -23) if not flat else (188 if near else -20)
                    if up:ang+=fl*.43+(.32*lean0 if near else .23*lean0)
                    if near and up and lean0<-42:ang=max(185,ang)
                    if not flat and not up:ang+=gaze*.48
                    return A1(a,b,ang)
                if near:return P(a,b,c,typ)
                return A1(a,b,(-25+fl*.6 if not flat else -42),.12 if up else 0)
            sy=y/neutral0[1]
            if flat:y0+=11 if drum else 9
            else:y0*=sy
            if name=='Down' and not flat and y0<65:y0+=6
            dx=0
            if drum and flat:dx=9
            if drum and name in ('Flung','Crash') and lean0<-66:dx=16
            if drum and name=='Spin' and lean0<-75:dx=9
            if not drum and name=='Smash':dx=6
            return setp(pose,x=x0+dx,y=y0,a=grip(u,False),b=grip(w,True),l=(lf[0],lf[1]*sy,lf[2]),r=(rt[0],rt[1]*sy,rt[2]),drop=1,hurt=1)
        out[name]=(cnt,loop,{t:fit(v) for t,v in keys.items()})
    if drum:
        burst=p(x=-7,y=84,body=-28,gaze=-37,a=A1(5,-20,-27),b=A1(175,209,238),swing=-40,hurt=1,drop=.52)
        bad=p(x=-7,y=66,body=35,gaze=53,a=A1(46,33,-20),b=A1(126,84,175),swing=-16,hurt=1,drop=1)
        low=setp(bad,y=60,body=42,gaze=61,swing=0)
        last=p(y=76,body=-8,gaze=-21,a=A1(12,-34,-70),b=A1(162,194,241),drop=.83,hurt=1)
        knee=setp(bad,y=54,body=32,l=(50,-4,-7),r=(-46,-14,21))
        floor=setp(knee,x=1,y=44,body=55,gaze=76,a=A1(41,42,-16),b=A1(151,89,186),drop=1.53)
    else:
        burst=p(x=-11,y=91,body=-31,gaze=-43,a=A1(18,-5,-12,.32),b=P(164,204,211),swing=-51,hurt=1,drop=.6)
        bad=p(x=-7,y=82,body=33,gaze=39,a=A1(62,67,8,.09),b=P(84,22,-10),swing=-21,hurt=1,drop=1)
        low=setp(bad,x=-12,y=76,body=41,gaze=52,a=A1(76,71,12,.06),swing=6)
        last=p(y=104,body=-18,gaze=-32,a=A1(-26,-76,-65,.7),b=P(164,223,230),drop=.84,hurt=1,swing=22)
        knee=setp(low,y=57,body=26,l=(48,-6,-8),r=(-32,-14,34),a=A1(49,54,0,.15))
        floor=setp(knee,x=-11,y=40,body=58,gaze=78,a=A1(52,23,4,0),b=P(70,18,2),drop=1.7,swing=-20)
    add('Break',54,[(0,burst),(5,setp(burst,body=-14,gaze=-19,swing=17,drop=.87)),(12,setp(bad,body=9,gaze=21)),(19,bad),(26,low),(39,bad),(53,low)])
    add('Broken',34,[(0,bad),(13,low),(26,bad),(34,bad)],6,True)
    add('Out',76,[(0,burst),(9,setp(burst,gaze=-10,body=-16)),(16,bad),(25,last),(32,setp(last,gaze=-35,y=last[1]+2)),(41,knee),(48,floor),(53,setp(floor,y=floor[1]+4,gaze=59)),(61,floor),(75,floor)])
    return fierce

def attacks(k,out,fierce):
    q=start(k);drum=k==SG
    def p(**opts):return setp(q,**opts)
    def anim(name,n,seq,step=6):eased(out,name,n,seq,step)
    if drum:
        wait=p(y=69,body=26,gaze=-6,a=A1(57,11,-68),b=A1(120,146,245),swing=23)
        call=p(y=83,body=-8,gaze=-19,a=A1(22,-53,-106),b=A1(156,222,297),swing=-21)
    else:
        wait=p(y=81,x=-8,body=23,gaze=2,a=A1(47,6,-58,.15),b=P(94,1,-47,'two'),swing=41)
        call=p(y=103,body=-9,gaze=-13,a=A1(33,-59,-76,.07),b=P(142,203,220,'two'),swing=-17)
    anim('Feint',follow,[(0,wait),(6,call),(14,setp(call,gaze=8,swing=3)),(follow-1,setp(call,y=call[1]-6))],4)
    for name in (('SurgeRoll','SurgeFlood') if drum else ('PrismPair','PrismRow','PrismColumn')):
        n,d,rec=schedule[name]
        if name=='SurgeRoll':
            mark=p(y=72,body=16,gaze=11,a=A1(60,-18,-58),b=A1(145,143,223),swing=19)
            lock=p(y=82,body=3,gaze=-15,a=A1(3,-62,-51),b=A1(178,221,244),swing=-17)
            load=p(y=93,body=-8,gaze=7,a=A1(-18,-82,-64),b=A1(203,251,247),swing=8)
            start0=setp(load,y=86,body=16,gaze=25,a=A1(2,-39,-27),b=A1(177,208,205),swing=45)
            hit=p(y=57,body=35,gaze=38,a=A1(48,27,19),b=A1(138,150,152),swing=44,l=(53,-1,0),r=(-56,-1,0))
            press=setp(hit,body=29,gaze=23,y=64,a=A1(55,21,29),b=A1(127,154,144),swing=-4)
            over=setp(press,y=71,body=15,gaze=2,a=A1(62,11,21),b=A1(119,156,156),swing=6)
            release=p(y=66,body=29,gaze=38,a=A1(74,14,1),b=A1(124,116,176),swing=-12)
        elif name=='SurgeFlood':
            mark=p(y=75,gaze=14,body=17,a=A1(51,27,-15),b=A1(119,137,181),swing=7)
            lock=p(y=71,body=3,gaze=-12,a=A1(47,-43,-100),b=A1(121,208,288),swing=4)
            load=p(y=62,body=1,gaze=-24,a=A1(54,-17,-85),b=A1(132,182,271),swing=-19)
            start0=setp(load,y=71,gaze=-28,body=-5,a=A1(23,-48,-82),b=A1(155,219,264))
            hit=p(y=93,body=-8,gaze=-28,a=A1(-32,-69,-99),b=A1(205,251,282),swing=-42)
            press=setp(hit,body=-4,y=96,a=A1(-39,-81,-93),b=A1(213,262,268),gaze=-13,swing=-9)
            over=setp(hit,y=86,body=9,gaze=-7,a=A1(-5,-53,-70),b=A1(182,243,248),swing=15)
            release=p(y=69,body=32,gaze=38,a=A1(70,16,4),b=A1(113,135,167),swing=-25)
        elif name=='PrismPair':
            mark=p(y=99,body=2,gaze=-3,a=A1(32,-2,-12,.25),b=P(83,7,-28,'two'),swing=10)
            lock=p(y=109,body=-6,gaze=8,a=A1(-22,-46,-16,.64),b=P(189,227,221,'two'),swing=24)
            load=p(y=111,body=0,gaze=23,a=A1(-34,-61,-32,.76),b=P(196,235,232,'two'),r=(-17,-14,25),swing=12)
            start0=setp(load,body=12,y=99,gaze=27,a=A1(5,-28,-5,.72),b=P(168,200,190,'two'))
            hit=p(y=69,body=24,gaze=29,a=A1(45,34,19,.35),b=P(140,140,132,'two'),swing=39,l=(53,-1,0),r=(-47,-2,0))
            press=setp(hit,x=4,y=74,body=19,gaze=22,a=A1(53,32,20,.19),swing=15)
            over=setp(press,y=80,body=14,gaze=34,b=P(132,153,159,'two'),swing=-2)
            release=p(y=74,body=36,gaze=41,a=A1(83,51,0,.08),b=P(93,37,35),swing=-16)
        elif name=='PrismRow':
            mark=p(y=86,body=16,gaze=3,a=A1(48,17,-10,.34),b=P(131,53,21,'cue'),swing=32)
            lock=p(y=79,x=-12,body=-6,gaze=-8,a=A1(17,-13,-9,.9),b=P(154,177,190,'cue'),swing=8)
            load=p(y=71,x=-19,body=-12,gaze=1,a=A1(4,-7,3,.98),b=P(173,183,172,'cue'),swing=-21,r=(-53,0,0))
            start0=setp(load,y=66,body=11,a=A1(9,-5,1,.8),b=P(182,181,182,'cue'))
            hit=p(y=62,x=13,body=33,gaze=0,a=A1(5,-9,0,.17),b=P(188,192,185,'reach'),swing=48,l=(55,0,0),r=(-58,-6,11))
            press=setp(hit,y=66,body=28,a=A1(1,-1,2,.13),swing=30)
            over=setp(hit,y=69,body=19,a=A1(12,-6,0,.22),b=P(174,190,194),swing=13)
            release=p(y=74,x=7,body=34,gaze=32,a=A1(67,18,9,.1),b=P(131,92,63),swing=-21)
        else:
            mark=p(y=100,body=6,gaze=-15,a=A1(24,-44,-72,.11),b=P(111,15,24,'cue'),swing=21)
            lock=p(y=110,body=-9,gaze=-19,a=A1(-22,-81,-94,.35),b=P(74,63,55,'cue'),r=(-29,-10,16),swing=10)
            load=p(y=114,body=-5,gaze=5,a=A1(-38,-96,-90,.23),b=P(75,77,73,'cue'),l=(20,-1,0),r=(-24,-20,31),swing=-18)
            start0=setp(load,y=97,body=15,a=A1(-13,-53,-73,.25),gaze=32,swing=32)
            hit=p(y=77,x=3,body=28,gaze=44,a=A1(2,24,88,.03),b=P(222,265,264),swing=32,l=(43,-1,0),r=(-37,-13,21))
            press=setp(hit,body=30,y=78,a=A1(2,25,86,.09),b=P(207,247,244),swing=0)
            over=setp(press,y=81,a=A1(9,21,80,.12),b=P(186,227,233),swing=-22)
            release=p(y=72,body=45,gaze=54,a=A1(59,46,8,.07),b=P(127,74,54),swing=-25)
        tail=setp(release,body=18,y=release[1]+9,gaze=16,swing=9)
        anim(name+'Windup',n,[(0,mark),(round(.32*n),lock),(round(.67*n),load),(n-6,setp(load,swing=load[8]+12,gaze=load[3]+4)),(n-1,start0)])
        active=[(0,hit),(d//2,press),(d-1,over)]
        if d>30:active=[(0,hit),(6,press),(18,over),(32,setp(over,y=67,gaze=14,swing=-12)),(d-1,over)]
        anim(name+'Active',d,active,7)
        anim(name+'Recovery',rec,[(0,over),(10,release),(20,setp(release,swing=17,gaze=52)),(rec-18,tail),(rec-7,q),(rec-1,q)],7)
        if name in ('SurgeFlood','PrismColumn'):
            anim('Second'+name+'Windup',n,[(0,call),(round(.25*n),setp(lock,body=lock[2]+6,swing=17)),(round(.57*n),setp(load,gaze=-9,swing=31)),(n-7,load),(n-1,start0)])
            anim('Second'+name+'Active',d,[(0,setp(hit,swing=hit[8]-14,gaze=hit[3]-6)),*active[1:]],7)
    out['Recovery']=out[('SurgeRoll' if drum else 'PrismPair')+'Recovery']
    for name,(n,loop,keys) in list(out.items()):
        if name.endswith(('Windup','Active','Feint')):
            out[name+'Armor']=n,False,{t:brace(pose)for t,pose in keys.items()}
def build(k):
    out={}
    fierce=common(k,out)
    attacks(k,out,fierce)
    return out

