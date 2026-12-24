"""60 Hz exposure lists. x positive forward, y negative up. Each entry is a drawing change."""
from ink import *
def P(**d):return d
def mix(src,dst,t):
    if isinstance(src,tuple):return tuple(mix(i,j,t) for i,j in zip(src,dst))
    if isinstance(src,(float,int)):return src*(1-t)+dst*t
    return src if t<.5 else dst
def blend(x,src,dst,t):
    defaults=base(x)|dict(twist=0,move=(0,0),tilt=0,mood='',over=False,smear=0)
    return {i:mix(src.get(i,defaults[i]),dst.get(i,defaults[i]),t) for i in src.keys()|dst.keys()}
def motion(x):
    clips={}
    def reg(name,n,*keys):
        assert keys[0][0]==0 and keys[-1][0]<n
        clips[name]=(n,dict(keys))
    def B(src,dst,t):return blend(x,src,dst,t)
    def T(a,t):return B({},a,t)
    if not x:
        ready=P(lean=11,h=(-22,-168),nod=9,kr=(-80,-104),kf=(89,-126),w=(38,-240,-39,1,101,-261,-59,.93),e=(-48,-178),u=(81,-187),wind=6)
        jab=P(lean=26,h=(16,-162),nod=9,kr=(-47,-103),kf=(119,-127),w=(42,-224,-53,1,193,-214,1,1.03),e=(-34,-157),u=(150,-225),wind=15,flow=5,over=True)
        jabmid=B(ready,jab,.56)|P(w=(28,-238,-48,1,161,-240,-11,.94),u=(116,-213),over=True)
        jabpull=jab|P(lean=23,h=(12,-157),u=(139,-211),w=(42,-219,-49,1,162,-203,6,.95),wind=19)
        reg('Light',31,(0,ready),(3,jabmid),(5,jab),(9,jabpull),(12,B(jabpull,{},.37)),(16,B(jabpull,{},.66)),(21,P(h=(1,-168),w=(33,-245,-50,1,124,-250,-57,.9),wind=8)),(26,P(wind=-3)))
        tuck=P(h=(-37,-148),lean=-3,nod=9,kr=(-91,-92),kf=(72,-118),w=(-83,-198,-18,1.09,74,-248,-45,.91),e=(-139,-152),u=(48,-164),wind=-10,flow=2)
        coil=tuck|P(h=(-41,-145),lean=-8,nod=11,r=(-130,0,0),f=(72,-18,-10),kr=(-104,-92),kf=(79,-131),w=(-111,-211,-20,1.1,62,-232,-40,.96),e=(-151,-155),wind=-3)
        drive=P(h=(-13,-148),lean=18,nod=10,r=(-170,0,0),kr=(-91,-83),f=(110,-25,13),kf=(101,-139),e=(-100,-144),u=(92,-178),w=(-40,-208,-20,1.17,110,-232,-61,.87),wind=12)
        smash=P(h=(43,-141),lean=38,nod=14,r=(-177,0,0),kr=(-62,-96),f=(134,0,0),kf=(158,-121),twist=38,e=(186,-208),u=(64,-153),w=(252,-212,0,1.26,91,-184,-35,.84),wind=24,flow=16)
        snap=B(drive,smash,.69)|P(w=(169,-211,-3,1.24,102,-196,-41,.87),e=(98,-211),smear=1)
        follow=smash|P(h=(46,-134),lean=43,nod=17,w=(237,-180,14,1.12,77,-180,-39,.83),e=(165,-187),wind=31)
        recoil=P(h=(30,-138),lean=33,nod=13,r=(-133,-7,5),kr=(-41,-95),f=(134,0,0),kf=(148,-118),twist=16,e=(51,-126),u=(96,-164),w=(149,-155,-7,1.08,115,-207,-55,.89),wind=12,flow=14)
        settle=P(h=(2,-160),lean=24,nod=9,r=(-106,0,0),kr=(-62,-112),f=(130,0,0),kf=(127,-129),w=(68,-195,-26,1,128,-245,-52,.9),e=(-23,-135),wind=-3)
        reg('Heavy',45,(0,T(tuck,.31)),(2,T(tuck,.75)),(4,tuck),(6,coil),(8,drive),(10,snap),(12,smash),(17,follow),(21,B(follow,recoil,.5)),(25,recoil),(30,settle),(35,T(settle,.73)|P(f=(111,-9,-5))),(40,T(settle,.22)))
    else:
        tuck=P(h=(-38,-180),lean=-2,nod=7,e=(-109,-216),u=(28,-197),kr=(-92,-106),kf=(64,-120),w=(107,-193,187,.94,58,175),wind=-4)
        jab=P(h=(39,-162),lean=29,nod=8,e=(-15,-181),u=(168,-211),kr=(-33,-103),kf=(123,-119),w=(271,-212,178,.97,66,197),wind=19,flow=10)
        jabpull=jab|P(h=(36,-156),lean=26,w=(228,-194,175,.98,62,185),u=(145,-194),wind=23)
        reg('Light',38,(0,T(tuck,.53)),(3,tuck),(6,B(tuck,jab,.55)),(8,jab),(12,jabpull),(16,B(jabpull,{},.29)),(21,B(jabpull,{},.53)),(27,B(jabpull,{},.86)),(33,P(wind=-3)))
        # Roll from an outboard lever to a foreshortened, fast horizontal pass.
        coil=P(h=(-47,-157),lean=-14,nod=3,e=(-148,-177),u=(5,-168),kr=(-101,-94),kf=(53,-123),w=(36,-166,209,.88,54,154),wind=-5,flow=-11)
        hold=coil|P(lean=-16,h=(-54,-151),w=(16,-167,213,.84,48,150),e=(-159,-184),u=(-8,-173),wind=-10)
        launch=P(h=(-9,-151),lean=16,nod=12,kr=(-66,-98),kf=(119,-117),f=(111,0,0),e=(-85,-155),u=(82,-173),w=(105,-185,199,.82,58,159),wind=13)
        snap=P(h=(24,-146),lean=24,nod=8,e=(24,-151),u=(135,-196),kr=(-45,-92),kf=(140,-116),f=(111,0,0),w=(54,-199,0,.48,188,55),wind=15,smear=2,twist=21)
        smash=P(h=(41,-153),lean=28,nod=7,e=(26,-160),u=(151,-201),kr=(-31,-101),kf=(143,-115),f=(111,0,0),w=(76,-204,-1,1,133,39),wind=21,flow=10,twist=25)
        follow=smash|P(h=(40,-141),lean=38,w=(74,-164,7,.98,133,39),u=(143,-175),e=(15,-128),wind=26,flow=20)
        expose=follow|P(h=(29,-131),lean=48,nod=22,w=(48,-135,16,.88,136,41),u=(138,-163),e=(9,-128),wind=12)
        low=expose|P(lean=47,nod=23,w=(38,-128,14,.8,146,40),u=(134,-150),wind=2,flow=-7)
        rewind=P(h=(4,-155),lean=28,nod=15,kr=(-60,-94),kf=(119,-115),f=(111,0,0),w=(36,-163,24,.52,165,51),e=(-38,-162),u=(97,-181),wind=0)
        reset=P(h=(-9,-178),lean=17,nod=6,kr=(-61,-107),kf=(100,-119),f=(99,-9,-6),w=(123,-144,168,.56,68,184),e=(-56,-172),u=(67,-178),wind=9)
        reg('Heavy',62,(0,T(tuck,.45)),(3,tuck),(6,B(tuck,coil,.62)),(9,coil),(12,hold),(14,launch),(16,snap),(17,smash),(23,follow),(27,B(follow,expose,.63)),(31,expose),(38,low),(43,B(low,rewind,.4)),(47,rewind),(50,reset),(54,T(reset,.55)),(59,T(reset,.14)))


    return clips
