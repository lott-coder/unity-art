"""Native vector drawing and OpenType export. Pass font input and station output folders."""
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import sys,random,shutil,resvg_py
F,O=map(Path,sys.argv[1:])
S=Path(__file__).resolve().parent/'Vectors'; S.mkdir(exist_ok=True)
D='#10101e'; W='#fff5d9';Y='#ffcc41';R='#ff5229';B='#36ddff'
def export(tag,name,chars):
    f=TTFont(next(F.glob(tag+'*.ttf')))
    if 'fvar' in f:f=instantiateVariableFont(f,{'wght':910},inplace=True)
    assert all(ord(c) in f.getBestCmap() for c in chars)
    options=subset.Options()
    options.name_IDs=[0,1,2,3,4,5,6,13,14]
    sub=subset.Subsetter(options=options);sub.populate(text=chars);sub.subset(f)
    for rec in f['name'].names:
        if rec.nameID in [1,2,3,4,6]: rec.string=('Regular' if rec.nameID==2 else name).encode(rec.getEncoding())
    f.save(O/(name+'.ttf'));shutil.copyfile(F/(tag+'_OFL.txt'),O/(name+'-OFL.txt'))
    return f
numbers='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz .!+-/'
font=export('notosanssc','RailGothic',numbers+'鸣轨末班终点站台高架号线时刻表开战胜利失败北平局玩家电脑时间到选人择再退出回车烬汐赤橙焰拳套青蓝潮刀术剑斩武士双手贴身快攻近抢先踏步重拳中远距横扫留意收招控移动跳跃防御按住离对方向后退轻击空或下连命接换单机格斗制冲击·／，。！：←→加载资源包错误检查数据请就绪')
export('barlowcondensed','RailSprint',numbers)
def path(d,c=D,stroke=0,s=D,a=1):
    return f'<path d="M{d}" fill="{c}" stroke="{s}" stroke-width="{stroke}" stroke-linejoin="bevel" opacity="{a}"/>'
def group(tr,g):return f'<g transform="{tr}">{g}</g>'
def emit(n,w,h,g,scale=2):
    source=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*scale}" height="{h*scale}" viewBox="0 0 {w} {h}">{g}</svg>'
    (S/(n+'.svg')).write_text(source,encoding='utf8')
    (O/(n+'.png')).write_bytes(resvg_py.svg_to_bytes(svg_string=source))
def kanji(c,x,y,height):
    name=font.getBestCmap()[ord(c)];gs=font.getGlyphSet();pen=SVGPathPen(gs);v=height/font['head'].unitsPerEm
    gs[name].draw(TransformPen(pen,(v,-.06*v,-.19*v,-v,x,y)))
    return pen.getCommands()
def splash(seed,x,y,w,h,num,c,a=1):
    rng=random.Random(seed);g=''
    for i in range(num):
        u=x+rng.random()*w;v=y+rng.random()*h;r=rng.uniform(.4,3.3)
        g+=path(f'{u} {v}l{r*1.9} {-r} {-r*.8} {r*1.55} {-r*1.32} .4Z',c,a=a)
    return g
logo=''.join([kanji('鸣',94,163,161),kanji('轨',247,154,161)])
g=path('5 142L139 97 27 119 179 60 166 47 294 42 332 17 324 35 485 12 402 57 516 38 365 99 464 81 391 116 384 142 269 155 208 182 217 163 63 183 107 155Z',D)
g+=path('8 149L279 60 241 89 518 37 311 119 324 98 95 174 167 131Z',R)
g+=path('37 159L170 115 137 134Z M371 72L500 51 383 92Z',Y)
g+=splash(45,44,46,418,121,105,D)
g+=group('translate(-4 8)',path(logo[1:],D,16))+group('translate(2 4)',path(logo[1:],R,7))+path(logo[1:],W,8)+path(logo[1:],W)
g+=path('18 136L196 88 152 104Z M206 138L369 91 313 111Z M236 86L462 22 350 57Z',D)
g+=splash(20,108,47,283,107,165,D,.47)
g+=path('31 175L278 153 219 165Z M210 165L460 127 243 175Z',Y)
emit('RailLogo',520,198,g)
# Two riveted profile tickets. Coordinates are in the 1600 wide drawing.
card=path('6 103L41 10 398 10 453 0 430 72 451 66 400 111 8 119Z',D)
card+=path('28 91L55 17H431L402 97H31Z','#28273a')
card+=path('145 17H431L411 74 294 75 274 91 93 95Z','#1a1929')
card+=path('32 23L410 8 47 14 4 78Z M19 107H361L150 111Z',W)
card+=splash(21,32,15,352,76,75,W,.12)
emit('RailCard',460,120,card)
emit('RailStripe',460,120,path('37 19H143L115 100 7 104 28 50 24 85Z M138 93L415 90 404 96 128 99Z M413 96L443 12 449 14 421 96Z','#fff'))
g=path('2 119L40 7 384 7 461 1 433 81 468 63 424 120 267 120 236 140 222 120 30 127 43 115 218 113 408 109 444 12 355 16 44 14 23 84Z',Y,3,D)
g+=path('181 0L286 0 277 28H170Z',Y)
emit('RailFocus',470,144,g)
# A clenched mechanical glove and a single curved blade with tsuba and wrapped tsuka
emit('RailKnuckle',94,86,path('7 33L16 16 30 11 38 13 49 6 58 8 65 4 81 6 88 22 85 42 72 56 66 78 24 83 20 67 8 54Z',D)+path('14 32L21 20 31 18 30 36 40 18 52 13 50 34 59 13 68 10 68 32 74 12 80 15 81 32 66 48 63 36 30 42 44 48 54 46 48 60 34 62 25 53Z M30 70L60 65 57 73 32 76Z',W)+path('17 33L23 24 21 34Z M26 57L38 64 31 67Z M47 56L62 47 57 57Z',R))
emit('RailKatana',94,86,path('4 72L20 61 13 52 18 48 26 55Q68 30 88 4Q87 18 77 29Q61 47 32 65L37 74 32 78 26 70 10 82Z',D)+path('27 58Q61 39 84 13Q70 38 31 63Z',W)+path('16 53L18 52 34 73 32 74Z M8 74L11 71 14 75 11 78Z M14 70L17 67 20 71 17 74Z M20 66L23 63 26 67 23 70Z',Y)+path('30 58Q55 43 72 27Q58 43 32 60Z',B))
# HUD
emit('RailGauge',680,91,path('3 10L668 10 650 45 672 38 641 63 198 63 169 86 17 85 36 52Z',D)+path('39 15H645V50H39Z','#583246')+path('19 13H656L643 18H27Z M41 48H651L634 54H48Z',W)+path('26 63L172 61 154 86 20 86Z','#2b283c')+path('12 4H584L450 8H19Z M588 4H674L664 8H577Z',Y))
emit('RailLife',605,26,path('0 0H605V26H0Z','#fff'))
g=path('0 1H605V5H0Z',W,a=.61)+path('0 19L605 12V26H0Z',D,a=.23)
for i in range(1,10):
    x=i*60.5;h=15 if i==5 else 7;g+=path(f'{x-1} 26v-{h}h3v{h}Z',D,a=.83)
emit('RailMarks',605,26,g)
emit('RailClock',202,122,path('0 9H202L178 52 192 46 149 98 102 117 53 98 10 46 24 52Z',D)+path('12 14H189L178 30 164 39 171 21H30L42 47 27 36Z M34 61L63 90 102 102 143 89 168 61 151 92 102 112 51 92Z',Y)+path('11 31L38 60 6 49Z M192 31L164 59 196 49Z',R))
emit('RailPip',54,44,path('1 3H53L44 32H33L25 42 20 32H6Z',Y,2))
emit('RailKey',62,42,path('9 3H61L54 38H2Z','#fff'))
emit('RailDispatch',300,68,path('1 51L27 5H294L270 58 64 66 77 58 8 62Z',D)+path('9 51L32 9H283L262 54H20L50 48Z',Y)+path('28 45L45 14H54L37 45Z M42 45L59 14H64L47 45Z M257 12L239 48H245L262 12Z',D))
emit('RailFooter',1600,120,path('0 17L290 21 178 14 1190 13 1174 19 1600 10V120H0Z',D,a=1)+path('0 16L343 7 422 15 1036 12 1140 7 1600 8 1255 14 2 23Z',Y)+path('0 114L1340 117 1442 110 1600 113V120H0Z',R),1)
g=path('0 138L209 49 89 64 730 24 891 9 810 48 995 33 832 95 976 87 671 158 24 190 154 139Z',D)
g+=path('1 160L468 132 180 174 823 130 737 163 928 135 745 191 441 185 137 204 174 182Z',R)
g+=path('97 106L226 72 191 98Z M698 138L952 89 882 119Z M742 36L890 13 815 43Z',Y)
g+=splash(60,86,29,834,158,270,D)
emit('RailSlash',1000,216,g)
emit('RailStub',52,28,path('1 7L48 0 51 20 41 22 36 26 5 25Z',W,1.8)+path('6 10L45 4V8L7 14Z M10 18L26 15 27 18 10 22Z',R)+path('33 13L44 10 45 16 34 20Z',D))
emit('RailWind',380,40,path('0 36L303 6 219 16Z M133 27L378 0 318 8Z M67 35L204 24 171 28Z','#fff'))
emit('RailSignal',64,64,'<defs><radialGradient id="a"><stop stop-color="#ffebd1"/><stop offset=".14" stop-color="#ff4c30"/><stop offset="1" stop-color="#ff3e2d" stop-opacity="0"/></radialGradient></defs><circle cx="32" cy="32" r="32" fill="url(#a)"/>'+path('0 32L31 30 64 32 31 34Z','#fff7c7'))
emit('RailShade',64,256,'<defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#101022" stop-opacity=".8"/><stop offset="1" stop-color="#16162a" stop-opacity="0"/></linearGradient></defs><rect width="64" height="256" fill="url(#b)"/>',1)

emit('RailShadow',248,38,'<ellipse cx="124" cy="19" rx="121" ry="17" fill="#100f20" opacity=".48"/>'+path('4 20L87 6 214 11 245 20 204 27 59 30 17 26 65 24Z',D,a=.78)+path('20 19L130 14 197 17 164 24 49 26Z',D))





