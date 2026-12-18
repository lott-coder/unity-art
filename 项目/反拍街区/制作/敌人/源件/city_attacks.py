from city_motion import *
import city_motion as timing
def fight(k,out):
    x,y,lean,tilt,l,r,a,b,*_=q=base(k)
    def p(**kwargs):return setp(q,**kwargs)
    warm=p(body=lean+7,y=y-8,gaze=tilt-6,swing=-11,b=adjust_arm(b,3,-8))
    if k==AN:
        enraged=p(y=y-13,body=21,gaze=-8,a=F(25,-14,-11),b=F(136,17,-22),swing=-16)
        wait=p(y=y-15,x=-8,body=-11,gaze=9,a=F(28,-67,-61),b=two(164,204,215),swing=-22)
    if k==TW:
        enraged=p(body=-9,y=y+1,gaze=-14,a=F(11,-63,-32,'amp'),b=F(150,206,195,'amp'),swing=24)
        wait=p(body=6,x=7,y=y-9,gaze=7,a=two(-30,-84,-78),b=two(144,176,184),swing=-24)
    if k==ZE:
        enraged=p(x=0,y=102,body=4,gaze=-4,a=hand(28,9,-15),b=hand(137,151,173),swing=37)
        # One high finger, disconnected from the shoulders. Arms open again only after the beat.
        wait=p(x=0,y=101,body=-4,gaze=15,a=cue(19,-14,-3),b=cue(43,-60,-87),swing=33)
    if k in boss:
        breathe=setp(enraged,gaze=enraged[3]+7,y=enraged[1]-6,swing=enraged[8]+11,b=adjust_arm(enraged[7],6,8))
        animate(out,'Frenzy',36,[(0,enraged),(10,breathe),(17,enraged),(26,setp(breathe,swing=-6)),(36,enraged)],5,True)
        hold=setp(wait,y=wait[1]-5,swing=wait[8]-19,gaze=wait[3]+9)
        n=timing.reverse if k==ZE else timing.follow
        animate(out,'Feint',n,[(0,setp(wait,x=-7,body=wait[2]+11,gaze=-9,swing=-28)),(max(2,n//4),wait),(n-5,hold),(n-1,setp(hold,gaze=-9,x=3))],3)
    for name in threats[k]:
        n,d,rec=times[name]
        if name in ('Hook','AnchorHook'):
            h=k==AN
            mark=p(x=-6,y=y-10,body=19,gaze=4,a=F(151,171,177),b=cue(38,-21,-14),swing=-10)
            lock=p(x=-12,y=y-(15 if h else 16),body=16,gaze=-7,a=F(175,180,182),b=cue(34,-25,-7),swing=28)
            load=setp(lock,x=-21,body=24,y=y-21,gaze=0,a=F(191,194,206),b=cue(32,-25,-9),swing=9)
            begin=setp(load,a=F(301,319,333),b=F(99,28,31),x=-4,body=15,y=y-18,swing=-15)
            strike=p(x=12,y=y-20,body=45 if h else 46,gaze=7,a=F(7,-3,-3,'cast'),b=F(188,147,143),
                     r=(-56,-4,9),l=(41,0,0),swing=47)
            drive=setp(strike,body=37,gaze=2,a=F(5,1,0,'cast'),b=F(152,94,61),swing=20)
            over=setp(drive,body=28,y=y-21,b=F(77,6,1),swing=-4)
            yank=p(x=-15,y=y-15,body=-23,gaze=12,a=F(44,-25,-9,'cast'),b=F(56,0,7),l=(44,-3,-8),swing=28)
            crash=p(x=-8,y=y-23,body=31,gaze=38,a=F(68,47,-13),b=F(109,76,58),swing=-33)
            relax=setp(crash,body=19,gaze=26,y=y-14,swing=-5)
        elif name in ('Cut','TwinCut','ZeroCut'):
            tc=k==TW;zc=k==ZE
            up=lambda a,b,c:F(a,b,c,'cut') if tc else cue(a,b,c)
            mark=p(x=-4,y=y-6,body=12,gaze=23,a=up(15,7,4),b=cue(42,4,35),swing=9)
            lock=p(x=-10,y=y-2,body=-11,gaze=-4,a=up(-37,-79,-80),b=cue(29,-7,35),swing=-19)
            load=setp(lock,body=-17,a=up(-43,-90,-85),b=cue(21,-12,30),gaze=12,swing=19)
            if zc:
                lock=setp(lock,x=1,body=1,gaze=19,a=hand(-36,-83,-71),b=hand(207,257,257),swing=52)
                load=setp(lock,x=0,y=y+1,body=0,gaze=1,a=cue(-54,-80,-77),b=cue(216,254,251),swing=32)
            begin=setp(load,y=y-10,body=12,gaze=26,a=up(-25,-24,5),swing=36)
            strike=p(x=9,y=y-28,body=42,gaze=39,a=up(24,56,48),b=hand(162,156,133),swing=51,r=(-47,-4,11))
            if tc:strike=setp(strike,b=F(164,125,147,'amp'),a=up(26,39,29))
            if zc:strike=setp(strike,x=2,body=21,y=74,a=cue(36,61,71),b=cue(117,94,77),gaze=40)
            drive=setp(strike,body=strike[2]-6,y=strike[1]+3,swing=25)
            over=setp(drive,x=7,gaze=24,swing=-11)
            yank=p(x=9,y=y-28,body=43,gaze=51,a=hand(50,55,11),b=hand(117,63,41),swing=-29)
            crash=setp(yank,y=y-23,body=38,gaze=45,b=hand(89,68,15),swing=12)
            relax=setp(crash,body=22,gaze=28,a=F(63,51,4),b=hand(111,68,45),swing=-6)
        elif name=='AnchorSlam':
            mark=p(body=22,y=64,a=F(56,-26,-12),b=F(94,6,5),swing=-16)
            lock=p(body=-8,y=84,gaze=-17,a=F(-22,-78,-62),b=F(209,259,249),swing=11)
            load=setp(lock,body=-14,y=86,gaze=-2,a=F(-37,-83,-50),b=F(222,267,255),swing=23)
            begin=setp(lock,x=4,y=77,body=13,a=F(2,-30,-39),b=F(273,315,322),gaze=24)
            strike=p(x=14,y=61,body=55,gaze=34,a=F(32,42,-11),b=F(70,38,32),r=(-54,-3,6),swing=36)
            drive=setp(strike,y=64,body=47,gaze=47,swing=14)
            over=setp(strike,y=60,gaze=39,swing=5)
            yank=setp(over,y=62,a=F(42,36,-14),b=F(75,45,43),gaze=52,swing=-22)
            crash=setp(yank,body=45,y=63,gaze=47,swing=9)
            relax=setp(crash,x=6,body=33,gaze=28,y=68,swing=-6)
        elif name=='TwinWave':
            fan=lambda a,b,c:F(a,b,c,'wave')
            mark=p(y=y-8,body=-9,a=fan(18,2,-5),b=fan(153,201,175),swing=-16)
            lock=p(x=-8,body=18,y=68,gaze=12,a=fan(43,-38,-7),b=fan(167,176,177),swing=19)
            load=setp(lock,x=-18,y=61,body=32,a=fan(45,-58,-30),b=fan(186,208,207),swing=28)
            begin=setp(load,x=-5,body=36,a=fan(38,-11,-19),b=fan(135,60,37))
            strike=p(x=12,y=57,body=49,gaze=16,a=fan(20,20,13),b=fan(32,1,-7),r=(-58,-6,13),swing=44)
            drive=setp(strike,y=64,body=40,gaze=9,b=fan(36,6,7),swing=18)
            over=setp(drive,y=66,body=31,a=fan(42,12,-9),b=fan(40,23,18),swing=1)
            yank=setp(over,y=60,gaze=27,a=hand(70,23,47),b=hand(95,53,38),swing=-17)
            crash=setp(yank,body=45,gaze=46,y=66,swing=14)
            relax=setp(crash,body=19,y=74,swing=-4)
        elif name=='ZeroRing':
            mark=p(x=0,y=102,body=-9,gaze=-9,a=hand(-6,2,-15),b=hand(194,182,202),swing=13)
            lock=p(x=0,y=82,body=15,gaze=10,a=hand(72,-88,-44),b=hand(45,-46,-33),swing=42)
            load=setp(lock,y=71,gaze=27,body=22,a=hand(61,-94,-67),b=hand(29,-18,-22),swing=53)
            begin=setp(lock,y=63,body=36,gaze=27,a=hand(47,4,13),b=hand(85,8,26),swing=33)
            strike=p(x=-2,y=59,body=26,gaze=9,a=hand(25,29,7),b=hand(145,154,172),r=(-55,0,0),l=(42,0,0),swing=47)
            drive=setp(strike,y=66,body=12,a=hand(19,5,12),b=hand(155,179,165),swing=34)
            over=setp(drive,y=78,gaze=-4,swing=17)
            yank=setp(over,y=76,body=25,gaze=31,a=hand(47,40,24),b=hand(125,89,87),swing=-10)
            crash=setp(yank,body=36,gaze=45,y=79,swing=-6)
            relax=setp(crash,body=17,y=86,swing=13)
        else:
            mark=p(body=-14,y=102,gaze=-5,a=cue(2,-8,-4),b=hand(115,79,69),swing=12)
            lock=p(body=33,y=72,x=-15,gaze=1,a=cue(33,-40,-22),b=hand(177,157,157),swing=47,l=(40,0,0),r=(-51,0,0))
            load=setp(lock,x=-18,body=48,y=64,gaze=13,b=hand(192,197,186),swing=32)
            begin=setp(load,x=0,a=cue(17,-24,-9),body=54)
            strike=p(x=17,y=61,body=71,gaze=26,a=hand(7,-14,-9),b=hand(194,198,179),swing=31,l=(38,-9,11),r=(-62,-19,33))
            drive=setp(strike,y=66,body=66,gaze=16,b=hand(158,181,172),l=(-23,-4,11),r=(31,-34,-8),swing=36)
            over=setp(drive,x=11,y=62,l=(-55,-16,28),r=(44,0,-7),body=58,swing=19)
            yank=p(x=-11,y=68,body=-17,gaze=-29,a=hand(21,9,-4),b=hand(132,53,41),l=(65,-3,-14),r=(-25,0,0),swing=38)
            crash=p(x=-11,y=67,body=38,gaze=46,a=hand(64,27,17),b=hand(112,65,34),swing=-23)
            relax=setp(crash,body=26,y=81,gaze=32,swing=11)
        animate(out,name+'Windup',n,[(0,mark),(round(n*.31),lock),(round(n*.64),load),(n-6,setp(load,swing=load[8]-13,gaze=load[3]-3)),(n-1,begin)],6)
        active=[(0,strike),(max(2,round(d*.42)),drive),(d-1,over)]
        if d>=25: active=[(0,strike),(7,drive),(19,over),(d-1,setp(over,body=over[2]-4,swing=-7))]
        animate(out,name+'Active',d,active,6)
        animate(out,name+'Recovery',rec,[(0,over),(7,yank),(17,crash),(round(rec*.6),relax),(rec-9,warm),(rec-1,q)],7)
        if k not in boss:out['Recovery']=out.pop(name+'Recovery')
        if k in boss:
            # The second telegraph uses the corresponding new hazard's full wind-up.
            m=n
            secondmark=setp(lock,gaze=lock[3]-9,swing=lock[8]+8)
            secondload=setp(load,body=load[2]+5,swing=load[8]+12)
            if name=='ZeroRush':
                secondmark=p(x=-16,body=-19,y=79,gaze=3,a=cue(19,-9,-3),b=hand(213,218,228),swing=42,l=(54,-4,-12),r=(-36,0,0))
                secondload=setp(load,a=hand(48,-19,-4),body=52,swing=49)
            wait2=setp(secondload,swing=secondload[8]-21,gaze=secondload[3]+5)
            animate(out,'Second'+name+'Windup',m,[(0,secondmark),(round(m*.41),secondload),(round(m*.65),wait2),(m-6,load),(m-1,begin)],6)
            reverse=setp(strike,b=hand(41,-15,7),a=hand(188,158,156),swing=44) if name=='ZeroRush' else setp(strike,swing=strike[8]+16,gaze=strike[3]-7)
            animate(out,'Second'+name+'Active',d,[(0,reverse),*active[1:]],6)
    if k in boss:
        # Generic staggered recovery for the legacy entrypoint with no prior threat key.
        chains=[out[th+'Recovery'] for th in threats[k]]
        length=min(a[0] for a in chains)
        frame=lambda index,t:list(chains[index][2].values())[t]
        recoil={AN:0,TW:0,ZE:1}[k]
        keys={0:frame(recoil,2),5:frame(recoil,3),11:frame(-1,3),17:frame(-1,4),24:frame(-1,5),30:frame(recoil,-4),length-12:frame(recoil,-3),length-7:warm,length-1:q}
        out['Recovery']=(length,False,keys)
        for a,(n,loop,keys)in list(out.items()):
            if a.endswith(('Windup','Active','Feint')):
                out[a+'Armor']=(n,loop,{i:shield(p) for i,p in keys.items()})
def poses(k):
    anim={}
    if k in cast:
        walk_and_hurt(k,anim)
        fight(k,anim)
    collision(k,anim)
    # Close the leading arm at the wall. At 720p an actor at |X|=7.25 has 118 px to the screen edge.
    if k==ZE:
        for name,(duration,loop,keys) in anim.items():
            if 'ZeroRushActive' in name or 'ZeroRushRecovery' in name:
                for tick,pose in keys.items():
                    if ('Active' in name and tick>=8) or ('Recovery' in name and tick==0):
                        keys[tick]=setp(pose,a=hand(48,-84,-80))
            if 'SecondZeroRushWindup' in name:
                for tick,dx in ((0,22),(6,15),(13,10)):
                    if tick in keys:
                        pose=keys[tick]
                        keys[tick]=setp(pose,x=pose[0]+dx,a=cue(44,-43,-21))
    if k in (HK,CT): anim[threats[k][0]+'Recovery']=anim['Recovery']
    return anim
