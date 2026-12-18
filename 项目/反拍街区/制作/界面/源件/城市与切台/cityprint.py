"""Backbeat public tour, original city and stage chromolithographs."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from random import Random
import math, sys
out=Path(sys.argv[1]); rng=Random(173)
W,H=1920,1080
ink='#080b1b'; dark='#111529'; cyan='#62e1cd'; gold='#edbd73'; purple='#8d83b8'; hot='#ff86b3'; white='#f9eed7'
def layer(): return Image.new('RGBA',(W,H))
def save(im,name): im.save(out/(name+'.png'),optimize=True)
def line(p,c,w=2): d.line(p,fill=c,width=w,joint='curve')
def poly(p,c,e=None,w=1): d.polygon(p,fill=c,outline=e,width=w)
def ell(x,y,rx,ry,c=None,e=None,w=1): d.ellipse((x-rx,y-ry,x+rx,y+ry),fill=c,outline=e,width=w)
def rect(x,y,w,h,c,e=None,sw=1): d.rectangle((x,y,x+w,y+h),fill=c,outline=e,width=sw)
def px(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def gradsky(a,b):
    global d
    im=layer(); d=ImageDraw.Draw(im)
    for y in range(H):
        t=max(0,min(1,(y-56)/630)); t=t*t*(3-2*t)
        line([(0,y),(W,y)],tuple(int(c+(v-c)*t) for c,v in zip(a,b))+(255,),1)
    return im

def box(x,y,w,h,z,co=0,wind=True):
    # street-level front and receding roof, consistent vanishing directions across the poster
    bg=[('#25364a','#182b41','#111d31','#416376','#326c74'),('#363048','#24273e','#191c34','#695876','#82617b'),('#444052','#302c45','#202438','#8c7583','#9a786d')][co]
    roof,front,side,sep,light=bg
    t=[(x,y-h),(x+w,y-h),(x+w+z,y-h-z*.65),(x+z,y-h-z*.65)]
    poly(t,roof,sep);poly([t[1],t[2],(x+w+z,y-z*.65),(x+w,y)],side,sep);poly([t[0],t[1],(x+w,y),(x,y)],front,sep)
    if not wind:return
    dx=13 if h>100 else 11; dy=13 if h>80 else 10
    for yy in range(int(y-h+9),int(y-6),dy):
        for xx in range(int(x+7),int(x+w-5),dx):
            rr=rng.random(); col=light if rr>.81 else sep if rr>.36 else dark
            if rr>.974:col=gold if co else cyan
            rect(xx,yy,4 if w<45 else 6,2 if h<60 else 4,col)
    if h>65:line([(x-2,y-h+10),(x+w+1,y-h+10)],sep,2)

def road(pts,co,width=40):
    line(pts,'#121a2c',width+9); line(pts,co,width);line(pts,'#32394c',max(3,width-5))
    for a,b in zip(pts,pts[1:]):
        for i in range(0,13,2):line([px(a,b,i/13),px(a,b,(i+0.7)/13)],'#96967e',2)

def bridge(pts,rail,body,w=22):
    for a,b in zip(pts,pts[1:]):
        for i in (0,.24,.52,.77,1):
            x,y=px(a,b,i);poly([(x-8,y),(x+10,y),(x+8,y+44),(x-6,y+46)],'#151b2d',rail);line([(x-4,y+12),(x-4,y+41)],rail,1)
    line([(x,y+9) for x,y in pts],ink,w+15); line(pts,body,w+7);line([(x,y-8) for x,y in pts],rail,3)
    for a,b in zip(pts,pts[1:]):
        for i in range(12):
            x,y=px(a,b,i/12); line([(x,y),(x+5,y+2)],'#bda57f',2)

def far():
    global d
    im=gradsky((11,13,29),(57,43,68));d=ImageDraw.Draw(im)
    for j in range(780):
        x=rng.randrange(W);y=rng.randrange(45,634);r=rng.choice([1,1,1,1,2,3]);ell(x,y,r,r,('#34374c' if j%5 else '#79637d'))
    # Pressing rings, aligned with the tilt of the waterfront.
    for r in (424,460,508,557,598,642,700):
        d.arc((1035-r,434-r*.34,1035+r,434+r*.34),174,358,fill='#504969',width=2)
        d.arc((1035-r,436-r*.34,1035+r,436+r*.34),1,171,fill='#292a43',width=2)
    for x in range(7,1940,21):
        yy=435+rng.randrange(-21,20);h=rng.randrange(13,115); ytop=yy-h;w=rng.randrange(13,29)
        rect(x,ytop,w,h+25,rng.choice(['#24233b','#26263e','#34304a','#38304a','#302844']))
        if h>67:line([(x+6,ytop),(x+6,ytop-17)],'#54425e',1)
        for t in range(int(h/10)):
            if rng.random()>.4: rect(x+4+(t%2)*4,ytop+9+t*8,5,2,'#876580' if t%3==0 else '#5d5270')
    poly([(0,435),(510,405),(765,431),(1030,392),(1293,397),(1660,414),(1920,347),(1920,850),(0,850)],'#171f37')
    for i in range(14):
        y=584+i*11;line([(0,y),(780,y-84),(1920,y-150)],'#233247',2)
    save(im,'ReelFar')

def waterfront():
    global d
    im=layer();d=ImageDraw.Draw(im)
    shore=[(0,672),(195,625),(368,641),(545,581),(703,609),(865,572),(1007,558),(1127,520),(1253,554),(1394,516),(1628,574),(1920,550)]
    poly(shore+[(1920,843),(0,843)],'#17344a');line(shore,'#537084',6);line([(x,y+8) for x,y in shore],'#213950',9)
    for j in range(390):
        x=rng.randrange(W);yy=next((px(a,b,(x-a[0])/(b[0]-a[0]))[1] for a,b in zip(shore,shore[1:]) if a[0]<=x<=b[0]),605)
        y=rng.randrange(int(yy+12),824);w=rng.randrange(12,109);col=rng.choice(['#244b61','#1a3d54','#2c576a','#3b7180','#285164'])
        line([(x,y),(min(x+w,1920),y-2)],col,rng.choice([1,1,2,2,3]))
    for x,y,w in [(212,659,160),(599,664,150),(940,630,162),(1215,654,153),(1710,667,120)]:
        poly([(x,y),(x+w,y-28),(x+w+68,y-4),(x+36,y+40)],'#26465a','#527d84',2)
        for j in range(8):line([(x+10+j*18,y+3-j*3),(x+38+j*19,y+31-j*3)],'#68807d',2)
    for x,y in [(350,741),(751,736),(1270,758),(1574,723)]:
        poly([(x-71,y),(x+45,y-15),(x+77,y-8),(x+58,y+10),(x-37,y+23)],'#111b30','#559682',2)
        poly([(x-33,y-3),(x+41,y-14),(x+49,y-8),(x-22,y+4)],'#496775');rect(x-14,y-23,27,13,'#333849','#6b8b89');line([(x+1,y-24),(x+2,y-41)],gold,2)
    save(im,'ReelWater')

def rail(x,y,w,c):
    line([(x,y),(x+w,y-11)],c,3); line([(x,y-12),(x+w,y-23)],c,2)
    for j in range(0,w,16):line([(x+j,y-j*11/w),(x+j,y-13-j*11/w)],c,2)

def crane(x,y,s):
    P=lambda a,b:(x+s*a,y+s*b)
    c='#659c97'; q='#284e5d'
    poly([P(-8,0),P(12,0),P(12,-137),P(-8,-143)],q,c,2)
    poly([P(-28,-150),P(144,-157),P(168,-140),P(-26,-137)],q,c,2)
    for j in range(9):line([P(-23+20*j,-141),P(-7+20*j,-153)],c,2)
    for j in range(11):line([P(-5,-5-12*j),P(10,-13-12*j)],c,2)
    line([P(0,-151),P(0,-181),P(123,-154)],c,2);line([P(125,-145),P(120,-79),P(128,-74)],gold,2)
    ell(*P(0,-181),3,3,hot)

def landmark(k,x,y,s=1):
    P=lambda a,b:(x+a*s,y+b*s)
    def p(v,c,e=None,w=1):poly([P(*a) for a in v],c,e,w)
    def ln(v,c,w=2):line([P(*a) for a in v],c,w)
    if k in (0,1,2,3):
        if k==0:
            box(x-54*s,y,103*s,66*s,25*s,0);p([(-48,-39),(41,-29),(51,-14),(-47,-16)],'#b37c4d',gold);ln([(-53,-15),(50,-14)],gold,3)
            for j in range(5):ln([(-44+j*19,-18),(-39+j*19,-35)],ink,3)
        if k==1:
            box(x-58*s,y,35*s,116*s,17*s,1);box(x+10*s,y-10*s,46*s,94*s,18*s,1)
            ln([(-53,-59),(-25,-86),(11,-55),(42,-84)],hot,4);ln([(-54,-49),(-25,-73),(11,-45),(51,-74)],'#ad664e',2)
        if k==2:
            p([(-66,-9),(-40,-79),(37,-82),(67,-19)],'#25394c',cyan,2)
            ln([(-45,-10),(-22,-63),(28,-64),(51,-17)],'#70a5a1',3)
            for j in range(5):ln([(-48+j*17,-16),(-43+j*18,-20)],gold,3)
        if k==3:
            box(x-61*s,y,106*s,72*s,38*s,2);p([(-39,-80),(-2,-104),(61,-102),(22,-79)],'#9a5a72',hot,2)
            ln([(-38,-79),(-20,-63),(24,-67),(58,-88)],'#af6881',3); ln([(27,-99),(27,-146),(11,-144),(40,-147)],'#73c4bf',2)
    if k in (4,12):
        for j in range(5):
            w=(113-j*18)*s; box(x-w/2,y-j*30*s,w,40*s,(28-j*3)*s,2 if k==4 else 0)
        p([(-32,-155),(-11,-194),(14,-196),(35,-157)],'#393b55',hot if k==4 else cyan,3)
        ln([(0,-197),(0,-258 if k==12 else -224)],cyan if k==12 else hot,4)
        for r in (16,27,44):
            xx,yy=P(0,-229 if k==12 else -200);d.arc((xx-r*s,yy-r*.58*s,xx+r*s,yy+r*.58*s),188,352,fill=cyan if k==12 else hot,width=2)
        ln([(-55,-26),(45,-26),(78,-44)],gold,3)
    if k==5:
        crane(x-36*s,y-3*s,s*.77);box(x-46*s,y+7*s,135*s,28*s,32*s,0)
        for j in range(5):ln([(-38+j*21,-10),(-38+j*21,4)],'#549989',2)
    if k==6:
        bridge([P(-115,-2),P(-32,-42),P(39,-32),P(101,-64)],gold,'#69586e',22)
        ln([(-53,-38),(-53,-101),(-69,-120),(-29,-104),(-28,-43)],'#a3798b',3)
        for j in range(4): ln([(-51,-94+j*12),(-15,-54+j*4)],'#705676',2)
    if k==7:
        p([(-67,-6),(-51,-51),(39,-71),(66,-41),(71,-3),(-55,12)],'#3f5a6c',cyan,3)
        p([(-48,-11),(-30,-44),(34,-56),(50,-33),(55,-11),(-41,3)],'#236074','#a9c09b',2)
        ln([(-36,-18),(49,-29)],white,2)
        xx,yy=P(5,-25);ell(xx,yy,19*s,8*s,None,white,2)
        for j in range(7):ln([(-58+j*17,-43-j*2),(-50+j*17,-51-j*2)],'#92ab9c',2)
    if k==8:
        crane(x+4*s,y,s*.70);p([(-57,-7),(-39,-37),(60,-50),(77,-20),(66,1)],'#455168','#6e9c9a',2)
        for j in range(4):ln([(-34+j*29,-15),(-19+j*29,-43)],gold,4)
        ln([(-36,-16),(59,-28)],cyan,2)
    if k==9:
        for j in range(4):
            p([(-54+j*30,-5),(-56+j*30,-84+j*5),(-36+j*30,-101+j*6),(-30+j*30,-15)],'#4f4566','#b5829f',2)
            ln([(-50+j*30,-10),(-38+j*30,-84+j*5)],'#d0a1b5',3)
    if k==10:
        p([(-61,-8),(-68,-30),(-46,-78),(43,-79),(71,-36),(62,-9)],'#473d5d','#b18b8a',2)
        for j in range(4):ln([(-52+j*31,-13),(-44+j*27,-63),(7+j*13,-100)],gold if j%2 else hot,2)
        for j in range(6):ln([(-49+j*18,-27),(57-j*14,-27)],'#a48293',1)
    if k==11:
        p([(-88,-4),(-43,-48),(23,-59),(92,-19),(62,14),(-60,22)],'#444762','#9882a2',2)
        for j in range(4):
            xx,yy=P(0,-13);ell(xx,yy,(67-j*13)*s,(20-j*4)*s,None,cyan if j==2 else purple,2)
        for j in range(3): ln([(-41+41*j,-16),(-40+41*j,-55+(j%2)*7)],gold,3)

def city():
    global d
    im=layer();d=ImageDraw.Draw(im)
    main=[(0,612),(268,561),(470,577),(704,518),(920,528),(1218,453),(1520,464),(1733,415),(1920,402)]
    road(main,'#67617a',29)
    # Denser warehouse roofs in the basin, tall narrow blocks on the skyline side.
    for row in range(3):
        for i in range(28):
            x=63+i*67+row*17+rng.randrange(-9,11); y=461+row*60-x*.030+rng.randrange(-11,11)
            w=rng.randrange(19,57); h=rng.randrange(17,43) if row==0 else rng.randrange(13,62)
            if 840<x<1590 and row==0:h+=rng.randrange(19,77)
            box(x,y,w,h,rng.randrange(9,20),0 if x<1030 else 1)
    bridge([(868,616),(1014,587),(1183,535),(1324,532),(1481,496),(1795,432),(1920,436)],'#ac8d83','#7e6f81',18)
    bridge([(216,662),(377,634),(548,639),(712,594),(873,599),(990,571)],'#54948c','#446276',14)
    save(im,'ReelBlocks')
    im=layer();d=ImageDraw.Draw(im)
    # Deliberately above/below marker centers to leave the topology unobscured.
    data=[(0,189,561,1.20),(1,376,328,.95),(2,386,648,.97),(3,568,493,1.26),(4,754,484,1.15),(5,977,335,1.02),(6,971,706,1.05),(7,1238,249,.91),(8,1251,426,.88),(9,1237,589,1.03),(10,1245,754,.93),(11,1506,519,1.09),(12,1719,515,1.11)]
    for row in data:landmark(*row)
    save(im,'ReelLandmarks')

def foreground():
    global d
    im=layer();d=ImageDraw.Draw(im)
    c='#547782'
    poly([(0,643),(115,626),(248,728),(330,857),(0,891)],'#0d172a',c,3)
    poly([(0,646),(96,632),(217,710),(193,734),(0,688)],'#294454','#4f6d7b',2)
    for j in range(9):line([(0,664+j*15),(115+j*10,647+j*15),(195+j*6,727+j*13)],'#283b51',2)
    poly([(1920,601),(1814,602),(1745,634),(1642,758),(1606,818),(1920,887)],'#101a2e','#635570',3)
    for j in range(9): line([(1920,636+j*10),(1826,641+j*12),(1751-j*7,675+j*10)],'#3b344b',2)
    rail(90,739,168,c);rail(1690,727,165,'#76697b')
    for x,y in [(25,733),(93,773),(1750,767),(1862,714)]:ell(x,y,4,2,cyan);line([(x,y+4),(x+28,y+3)],'#588383',1)
    save(im,'ReelRoof')

def cab():
    global d
    im=gradsky((10,10,24),(44,26,52));d=ImageDraw.Draw(im)
    # Two booths share one stage and one horizon. Ink plates open along different beam angles.
    for right in (False,True):
        sign=1 if right else -1; x=960+sign*407;cc=hot if right else cyan; bg='#452841' if right else '#243c42'
        poly([(960,177),(x-sign*305,120),(x+sign*411,206),(x+sign*512,719),(960,849)],bg,cc,2)
        poly([(x-sign*149,169),(x+sign*352,159),(x+sign*412,625),(x-sign*184,706)],'#18192c',cc,4)
        ell(x,421,278,276,None,cc,3);ell(x,421,306,294,None,'#705575' if right else '#57716f',2)
        for k in range(6):ell(x,421,287+k*8,287+k*8,None,'#563c64' if right else '#30475e',2)
        for j in range(8):
            yy=231+j*49;line([(x-sign*195,yy),(x+sign*257,yy+18)],'#423555' if right else '#2b4357',2)
        for j in range(15):
            xx=x+sign*(j*13-90);rect(xx,208+j%2*4,6,12,cc)
    for j in range(18):
        xx=140+j*100;line([(960,602),(xx,1080)],'#382f48',2)
    for j in range(10):line([(0,705+j*j*4),(1920,705+j*j*4)],'#4c3a52',2)
    for j in range(900):
        x=rng.randrange(W);y=rng.randrange(120,1060);r=rng.choice([1,1,2,2,3]);ell(x,y,r,r,'#4f465a' if x>=960 else '#3b4658')
    save(im,'ReelStage')
    for right in (False,True):
        im=Image.new('RGBA',(760,324));d=ImageDraw.Draw(im); co='#ffad72' if right else '#ace952'; cool=hot if right else cyan
        q=[(1,194),(113,85),(407,10),(752,115),(742,259),(333,319),(4,257)]
        if right:q=[(759-x,y) for x,y in q]
        poly(q,'#111629',co,5);line([q[i] for i in (0,1,2,3)],cool,14)
        for s in range(9):
            xx=163+s*48
            poly([(xx,190),(xx+29,184),(xx+45,205),(xx+11,213)],cool if s%3==2 else '#333c53')
        save(im,'ReelDeck'+('M' if right else 'A'))

far();waterfront();city();foreground();cab()
