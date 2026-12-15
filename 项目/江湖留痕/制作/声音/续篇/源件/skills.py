"""Independent gesture cues. Break, touch, warning, and damage remain separate clips."""
from return_home import *
def skills():
    seed('奔阵')
    t=tme(.308)
    trail=swish(.308,112,1402,.43)
    shaft=osc(231+399*atk(t,.126)-435*atk(np.maximum(0,t-.115),.157))
    printcue('Spear',.368,[(0,wood(294,.096),.61),(.004,thump(103,.126),.74),
        (.009,trail,.94,np.linspace(-.24,.29,len(t))),(.02,shaft*sin(pi*t/.308)**1.5,.297),
        (.056,swish(.135,328,2550,.49),.618,.109),(.071,wood(408,.097),.703,-.11),(.099,metal(474,.223),.539,.19),(.134,metal(712,.187),.25,.32),(.132,thump(84,.161),.556)],
        -21.6,-8.4,.076,7700)
    seed('回帆')
    # Narrow, alternating gestures. No success punctuation is baked into the flurry.
    printcue('Dagger',.294,[(0,silk(.067,887),.317),(.001,swish(.094,478,2728,.25),.869,-.38),
        (.009,metal(791,.071),.238,-.31),(.076,swish(.114,327,2203,.373),.836,.417),
        (.094,metal(657,.089),.261,.42),(.171,swish(.105,246,2775,.322),.937,-.17),
        (.183,metal(975,.086),.271,-.119),(.19,wood(594,.067),.278)],-23.6,-10.47,.057,7390)
    seed('借风')
    t=tme(.401); flute=osc(np.interp(t,[0,.076,.166,.305,.401],[465,596,798,871,1094]))
    printcue('WindStep',.511,[(0,thump(146,.132),.49),(0,silk(.108),.61),
        (.009,swish(.236,271,1987,.213),.672,-.24),(.026,flute*sin(pi*t/.401)**1.53,.217,.135),
        (.099,swish(.394,426,2534,.483),.587,np.linspace(-.47,.57,n(.394))),
        (.143,swish(.266,773,4684,.36),.228,.49)],-22.3,-9,.204,9270)
    seed('掠水')
    x=stereo(.474)
    add(x,.006,swish(.299,152,1221,.279),.707)
    for at,p,g in [(0,-.453,.89),(.127,.249,.77),(.242,.57,.491)]:
        add(x,at,splash(.204,.982),g,p)
        add(x,at+.004,thump(132,.092),g*.586,p)
        for j in range(6):
            add(x,at+rand(.031,.143),drop(rand(560,1730),.084),rand(.11,.203)*g,rand(-.651,.674))
    save('WaterStep',space(x,.372,.105,.012),-22.7,-9,hi=8320,short=True)
    seed('覆舟蓄势')
    # A descending pair of low pitched bronze sounds over a breath. No scheduled strike.
    x=stereo(.769); t=tme(.637)
    add(x,0,wood(596,.073),.594)
    add(x,0,metal(936,.312),.567)
    add(x,.012,drum(89,.452),.687)
    add(x,.113,metal(706,.327),.532)
    add(x,.121,wood(304,.087),.48)
    add(x,.104,swish(.637,118,1240,.779),.475)
    add(x,.11,osc(136+69*t/.637)*(1+.272*sin(79*t))*sin(pi*t/.637)**1.412,.331)
    add(x,.212,swish(.456,417,2665,.691),.221,-.161)
    save('BossCharge',space(x,.466,.122,.022),-19.3,-6.7,hi=6700)
    seed('覆舟直冲')
    printcue('BossRush',.392,[(0,thump(54,.261,3.65),1.012),(.002,silk(.149,379),.647),
        (.001,swish(.216,102,1530,.169),1.027),(.012,glide(tme(.255),729,74,.047)*atk(tme(.255),.009)*end(tme(.255),.174),.45),(.021,swish(.253,376,2488,.264),.517),
        (.034,metal(295,.23),.352),(.056,thump(74,.224),.702),(.132,swish(.211,132,706,.163),.47)],
        -18.6,-7.3,.15,7810)
def exit_cue():
    seed('退场')
    t=tme(.246)
    # Soft falling exhale; no sustained break, metallic note or victory chord.
    printcue('Exit',.307,[(0,wood(347,.094),.563),(.002,thump(101,.133),.754),
        (.012,swish(.224,201,1144,.241),.334),(.018,glide(t,378,88,.089)*atk(t,.004)*end(t,.167),.405),
        (.071,silk(.209,311),.559,.118),(.129,thump(69,.151),.359)],-21.9,-9.1,.077,5140)
if __name__=='__main__':skills();exit_cue()

