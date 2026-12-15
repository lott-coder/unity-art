"""栖灯渡像素色板、分层与人物面部像素稿。"""
from PIL import Image,ImageDraw,ImageChops
from poses import *
from functools import lru_cache
def ramp(s):return tuple(tuple(bytes.fromhex(x))+(255,) for x in s.split())
ink,smoke,glint,white,wine,rouge,red,pearl=ramp('171424 30243b b3deec fff9d8 591f32 b43538 f86043 f7e7be')
hair=ramp('191423 242034 33304b 494965 71758c a4b6ba')
tea=ramp('241925 3d2331 633740 8c5146 af7657 dfaa77')
silk=ramp('342639 624053 a67065 cd9168 e4bf86 f9edbd')
silver=ramp('34314b 514d65 797789 a3abba ccd7d7 f8eed6')
sun=ramp('4a2335 814037 af662a e39b3d ffd470 fff4ae')
sea=ramp('142434 163b4d 125c68 208681 3eb699 85e3bd')
veil=ramp('142e40 146065 19978a 42ccb0 8ef6ce daffdc')
moon=ramp('28223c 373656 425082 6877a8 a3b8d7 e6ecdc')
ember=ramp('371a30 6a2338 a4333e d94738 f57842 ffb358')
night=ramp('191724 272438 353550 444969 6a7891 9eacc3')
bark=ramp('241928 38233a 623440 934939 c06946 e69b5e')
jade=ramp('212034 303042 484d59 6d746b 929f80 c5d2ae')
linen=ramp('392337 583547 97645c c89879 eac49b f8e4b5')
skin=ramp('3b1f32 813c40 b8654e e79b65 ffc386 ffe7a4')
tan=ramp('35192b 662d34 994535 c97046 ea9457 fbbc74')
porcelain=ramp('522339 a24a4d cc695d ef9b74 ffd095 ffe8bb')
# robe, trim, sash, hair, skin
pal=dict(Hero=(sea,veil,ember,hair,skin), XiaoMan=(sun,ember,sea,tea,porcelain),Shen=(moon,silver,ember,hair,porcelain),
    Vendor=(jade,sun,bark,tea,skin),Kin=(bark,linen,moon,silver,skin),Lu=(bark,jade,moon,tea,tan),Yan=(ember,sun,linen,tea,tan),Black=(night,ember,night,hair,skin),Feng=(bark,ember,sun,silver,tan))
W,H=184,152
X,Y=92,100
pine=ramp('151b2a 1c3040 224656 34646a 5b958a acceac')
lilac=ramp('241831 442042 732967 a64982 e2799c f6bdaf')
lapis=ramp('211e42 2d3058 364c7b 4476a0 76aece c8ecee')
pal.update(LuoYan=(pine,silk,ember,silver,skin),Courier=(bark,sun,jade,hair,skin),Guard=(lapis,sun,ember,hair,tan),QuYao=(lilac,veil,sun,hair,porcelain),Singer=(veil,lilac,ember,hair,porcelain))
class Layers:
    def __init__(self):
        self.parts=[]
    def new(self,name,border=ink):
        self.im=Image.new('RGBA',(W,H))
        self.d=ImageDraw.Draw(self.im)
        self.parts.append((name,self.im,border))
    def composite(self,keep=False):
        live=Image.new('RGBA',(W,H));layers=[]
        for name,obj,b in self.parts:
            box=obj.getbbox()
            if box is None:continue
            if b:
                m=obj.getchannel('A')
                border=ImageChops.lighter(ImageChops.offset(m,1,0),ImageChops.offset(m,-1,0))
                border=ImageChops.lighter(border,ImageChops.offset(m,0,1))
                border=ImageChops.lighter(border,ImageChops.offset(m,0,-1))
                stroke=Image.new('RGBA',(W,H),b);stroke.putalpha(border)
                stroke.paste(obj,mask=m)
                obj=stroke
            if keep:layers.append((name,obj))
            live.paste(obj,mask=obj.getchannel('A'))
        return live,layers
    def dot(self,x,y,col):self.d.point((round(x),round(y)),col)
    def l(self,col,*p,w=1):self.d.line(tuple((round(a),round(b)) for a,b in p),col,width=w,joint='curve')
    def poly(self,col,*p):self.d.polygon(tuple((round(a),round(b)) for a,b in p),col)
    def box(self,x,y,w,h,col):self.d.rectangle((round(x),round(y),round(x)+w-1,round(y)+h-1),col)
    def oval(self,x,y,w,h,col):self.d.ellipse((round(x)-w,round(y)-h,round(x)+w,round(y)+h),col)
    def patch(self,x,y,rows,colors):
        for j,row in enumerate(rows.split()):
            for i,mark in enumerate(row):
                if mark!='.':self.dot(x+i,y+j,colors[int(mark,16)])
    def head(self,c,x,y,v,p):
        cloth,trim,belt,b,f=pal[c]
        self.new('面相与发饰')
        def l(col,*a,w=1):self.l(col,*[(x+u,y+v) for u,v in a],w=w)
        def poly(col,*a):self.poly(col,*[(x+u,y+v) for u,v in a])
        def box(u,v,w,h,col):self.box(x+u,y+v,w,h,col)
        def dot(u,v,col):self.dot(x+u,y+v,col)
        def oval(u,v,w,h,col):self.oval(x+u,y+v,w,h,col)
        def stamp(u,v,rows,col):self.patch(x+u,y+v,rows,col)
        back=v>=3; side=v in (2,3)
        cx=[0,3,4,2,0][v]
        # taper the jaw, leave a ledge for the fringe
        oval(0,-1,8,7,b[0]);oval(-1,-2,7,6,b[1])
        if not back:
            oval(cx if v!=2 else 2,1,6,6,f[1])
            oval(cx if v!=2 else 2,1,6,5,f[3])
            poly(f[4],(cx-4,0),(cx-2,-2),(cx+4,0),(cx+4,4),(cx+1,6),(cx-2,5))
            l(f[5],(cx-1,3),(cx,3));dot(cx+2,4,f[3])
            if v==2:box(8,2,2,2,f[4]);box(1,3,3,3,f[2])
            for u in ((-4,3) if v==0 else (0,6) if v==1 else (5,)):
                row=1 if c!='XiaoMan' else 0
                if p['blink']:l(ink,(u,row+2),(u+2,row+2))
                else:
                    box(u,row,2,3,ink);dot(u,row+2,bark[2]);dot(u+1,row,glint if c not in ('Black','Feng') else sun[4])
                    if c in ('Shen','XiaoMan'):
                        box(u-1,row,3,1,ink);dot(u-1,row+3,red)
                    if c in ('Yan','Hero','Feng','Black'):l(b[1],(u-1,row-2),(u+1,row-1))
                if c=='Feng':l(silver[5],(u-2,row-2),(u+1,row-1),w=2)
            if v<2:
                box(cx-1,5,2,1,f[2]);dot(cx+1,2,f[3])
                if p['a']=='Talk' and p['i'] in (1,3):box(cx-1,4,2,2,wine)
            if v>0:stamp(cx-6,1,'121 343 .2.',f)
        elif v==3:
            poly(f[2],(6,0),(8,0),(7,4),(5,6),(5,3));box(5,1,2,3,f[3])
        # crown and shadow at the temples
        if c in ('Yan','Lu'):
            oval(0,-4,7,3,f[2]);oval(-1,-5,6,3,f[3]);l(f[5],(-5,-5),(-3,-6),(0,-6))
            if back:oval(-1,1,6,4,b[2])
            if v!=0:box(-7,-2,4,6,b[1])
            if c=='Lu':
                poly(moon[2],(-8,-4),(-5,-7),(2,-8),(7,-6),(8,-2),(3,-3),(-7,0))
                l(moon[4],(-8,-3),(-4,-5),(4,-6),(7,-5));l(moon[5],(-6,-2),(0,-4),(4,-4))
                stamp(-11,-4,'..123 12432 34.12',moon);l(moon[4],(-8,-1),(-12,4),(-12,6),w=2)
            else:
                stamp(-3,-12,'..22. .2332 34321 23211 .112.',tea);box(-3,-8,6,2,ember[3]);box(-1,-8,3,1,sun[4])
        else:
            poly(b[2],(-8,-2),(-6,-6),(-3,-8),(3,-8),(7,-5),(8,-2),(2,-3),(-4,0),(-7,3))
            poly(b[3],(-7,-3),(-3,-7),(3,-7),(6,-4),(1,-5),(-3,-3))
            l(b[4],(-6,-4),(-3,-6),(1,-6));box(-4,-6,2,1,b[5]);dot(4,-5,b[4])
            if back:
                poly(b[1],(-7,-1),(-4,-4),(4,-4),(6,1),(4,5),(-3,6),(-7,3))
                for j in (-5,-2,2,5):l(b[2],(j,-3),(j-1,1),(j//2,4))
                l(b[3],(-7,0),(-5,2),(-3,3));l(b[3],(3,3),(5,1))
            else:
                h=-5 if v==0 else -3 if v==1 else 1
                poly(b[1],(-7,-2),(h+3,-5),(h,1),(h-1,5),(h-3,2),(-6,4))
                l(b[3],(h,-4),(h-2,-2),(h-2,1))
                poly(b[1],(h,-3),(h+6,-5),(h+3,-1),(h+1,0),(h+2,-2))
                l(b[3],(h+2,-3),(h+5,-4))
                if v!=2:
                    poly(b[1],(h+5,-3),(7,-4),(8,1),(5,-1))
                    l(b[3],(4,-5),(7,-3))
                if not v:box(6,0,2,4,b[1]);dot(6,3,b[2])
        if v==0 and c not in ('Black','Feng'):
            box(-4,0,8,4,f[4]);box(-5,0,1,4,f[3]);box(-4,4,2,1,f[3]);dot(-1,3,f[5]);dot(1,3,f[3])
            if p['blink']:l(ink,(-4,2),(-2,2));l(ink,(2,2),(4,2))
        if not back and c not in ('Black','Feng') and not p['blink']:
            for j in ((-4,3) if v==0 else (0,6) if v==1 else (5,)):
                box(j,1,2,3,ink);dot(j,3,bark[2]);dot(j,1,white)
                l(ink,(j-1,0),(j+1,0))
                if c in ('Shen','XiaoMan'):dot(j-1,4,red)
        if c=='Hero':
            u=[0,-2,-4,-3,0][v]
            stamp(u-4,-14,'..11111.. .1233321. 234443211 343222111 23211112. .121112..',b)
            l(sun[2],(u-5,-8),(u+2,-10));l(sun[4],(u-4,-9),(u+2,-10));box(u-2,-10,2,2,veil[5])
            if not back:
                l(b[2],(-6,0),(-5,4),(-6,7));l(b[3],(-7,-1),(-6,1))
                if v!=2:l(b[2],(6,-3),(9,1),(8,5))
        if c=='Shen':
            oval(-4,-8,4,3,b[1]);l(b[3],(-7,-9),(-5,-10),(-2,-9))
            l(sun[4],(-11,-6),(3,-10));dot(3,-10,white)
            stamp(-10,-9,'.42.. 3542. .342. ..3..',ember);dot(-8,-8,pearl)
            l(sun[3],(-9,-6),(-9,0));box(-9,0,1,3,white);dot(-9,4,red)
            if not back:l(b[1],(-6,-1),(-5,6),(-6,9),w=2);box(-4,5,1,2,sun[4])
        if c=='XiaoMan':
            for j in ([-7,6] if not side else [-6]):
                oval(j,-7,3,3,b[1]);l(b[3],(j-2,-8),(j,-9),(j+2,-8))
                box(j-2,-6,5,2,ember[3]);dot(j,-6,sun[5]);l(ember[4],(j-1,-5),(j-3,-1));dot(j-3,0,sun[4])
            if not back:dot(cx,-1,red)
        if c=='Kin':
            poly(linen[2],(-9,4),(-10,-2),(-7,-7),(-2,-10),(6,-8),(9,-2),(7,-4),(2,-5),(-5,-2),(-7,6))
            l(linen[4],(-9,1),(-8,-4),(-4,-7),(0,-8),(5,-7),(8,-4),w=2)
            l(linen[5],(-9,-1),(-4,-6),(0,-7))
            if back:
                oval(-1,-2,7,7,linen[3]);l(linen[4],(-7,-3),(-1,-6),(4,-5));l(linen[2],(-5,0),(0,3),(6,1))
            elif v<2:l(silver[4],(cx-5,0),(cx-5,6));l(f[1],(cx-3,3),(cx-2,3))
        if c=='Vendor':
            oval(-1,-4,9,5,jade[1]);box(-9,-5,18,3,jade[3]);box(-9,-2,18,1,sun[2])
            box(0,-4,3,3,sun[4]);dot(1,-3,red)
            l(jade[5],(-7,-6),(-3,-8),(2,-8));box(-2,-10,3,2,sun[3])
            if not back:
                l(b[0],(cx-4,5),(cx-1,4),(cx+1,4),(cx+4,5))
                box(cx-1,6,2,3,b[1])
        if c=='Black':
            if not back:
                poly(night[1],(cx-6,2),(cx+5,2),(cx+4,6),(cx-3,7));l(night[3],(cx-5,2),(cx,4),(cx+4,2))
            poly(night[1],(-14,-1),(-3,-10),(1,-11),(13,-2),(10,0),(2,-1),(-9,1))
            poly(night[3],(-13,-2),(-2,-10),(2,-10),(10,-4),(0,-5))
            poly(night[4],(-11,-3),(-2,-10),(0,-10),(-3,-5))
            for j in range(-11,13,4):l(night[2],(0,-9),(j,-3))
            l(night[5],(-14,-1),(-6,-3),(3,-4),(12,-3));l(ember[4],(-5,-7),(2,-8),(5,-7))
            if not back:
                for j in ([-4,3] if not v else [cx+1]):box(j,1,2,1,sun[5])
        if c in ('Yan','Lu','Feng') and not back:
            bb=silver if c=='Feng' else tea
            if c=='Feng':
                for j in (-9,-7,6):
                    poly(bb[2],(j,-3),(j+3,0),(j+1,8),(j-2,11),(j,4))
                    l(bb[4],(j,-2),(j+1,3),(j-1,7))
                poly(bb[3],(cx-6,3),(cx,6),(cx+5,3),(cx+3,9),(cx-1,12),(cx-3,8))
                l(bb[5],(cx-4,5),(cx-2,8),(cx-2,10))
            elif c=='Yan':
                poly(bb[1],(cx-4,4),(cx,6),(cx+4,4),(cx+2,8),(cx-1,9));dot(cx-1,7,bb[3])
            l(bb[1],(cx-4,5),(cx-1,4),(cx+1,4),(cx+3,5))
        if not back and c=='Feng':
            for j in ([-4,3] if v==0 else [0,6] if v==1 else [5]):
                box(j,1,2,2,ink);dot(j+1,1,red)
                l(b[5],(j-1,-1),(j+1,0))
        if c=='Feng':
            for j in [-9,-6,-3,1,5]:
                poly(b[3],(j,-3),(j-4,-10),(j,-8),(j+2,-12),(j+4,-5));l(b[5],(j,-5),(j-2,-9))
            l(b[4],(-8,-5),(-3,-7),(4,-6),(7,-4));box(-1,-11,3,3,sun[3]);dot(0,-10,sun[5])
