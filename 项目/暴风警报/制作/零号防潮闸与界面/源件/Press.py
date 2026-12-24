"""Vector sources for Storm Signal. Usage: Press.py FONT_CACHE EXPORT_FOLDER .
    resvg-py 0.5.0, fontTools 4.69.1. Originals in the same folder as this file.
"""
from pathlib import Path
import sys, math, random, shutil, re
from math import sin, cos, pi
import resvg_py
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
cache,dst=map(Path,sys.argv[1:3])
src=Path(__file__).parent
vec=src/'矢量'
vec.mkdir(exist_ok=True)
dst.mkdir(exist_ok=True,parents=True)
random.seed(31415)
ink='#091326';blue='#192942';cyan='#29e9ec';hot='#ff6935';sun='#ffdb26';paper='#fff9e5';white='#ffffff'
def P(d,f=ink,s='none',w=1,o=1):return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" opacity="{o}"/>'
def circ(x,y,r,f=ink,s='none',w=1,o=1):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}" opacity="{o}"/>'
def g(t,b,o=1):return f'<g transform="{t}" opacity="{o}">{b}</g>'
def rect(x,y,w,h,f=ink,o=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" opacity="{o}"/>'
def svg(name,w,h,b,scale=2):
 W,H={'Rotor':(512,512),'Pylon':(256,512),'Scale':(4096,128),'WindSockPole':(256,1024)}.get(name,(math.ceil(w*scale/4)*4,math.ceil(h*scale/4)*4))
 a=f'<svg xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none" width="{W}" height="{H}" viewBox="0 0 {w} {h}">{b}</svg>'
 (vec/('SS_'+name+'.svg')).write_text(a,encoding='utf8')
 (dst/('SS_'+name+'.png')).write_bytes(resvg_py.svg_to_bytes(svg_string=a))
def grad(name,c1,c2,a=1,b=0):
 return f'<linearGradient id="{name}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{c1}" stop-opacity="{a}"/><stop offset="1" stop-color="{c2}" stop-opacity="{b}"/></linearGradient>'
def chevron(x,y,n,w,h,c=sun):
 return g(f'translate({x} {y})',''.join(P(f'M{i*w} 0h{w*.58}l{-h*.52} {h}h{-w*.58}Z',c) for i in range(n)))
def grit(x,y,w,h,count,f=paper,o=.22):
 l=[]
 for i in range(count):
  t=random.uniform(1,w*.094)
  l.append(P(f'M{random.uniform(x,x+w-t):.1f} {random.uniform(y,y+h):.1f}l{t:.1f} {-t*.1:.1f}l{-t*.78:.1f} {random.random()*2.5:.1f}Z',f,o=random.random()*o))
 return ''.join(l)
def dots(x,y,w,h,step=6):
 return g(f'translate({x} {y})',''.join(circ(i+step*.45*(j//step%2),j,step*.33*(1-i/w),white,o=.23) for i in range(0,w,step) for j in range(0,h,step)))
def storm(x,y,s,c):
 arm=P('M-56 4Q-26 -42 14 -28Q-4 -29 -12 -18C20 -33 38 -8 14 8C23 -6 3 -15 -14 -3Q-32 12 -34 28L-32 8Q-20 -19 0 -22Q-20 -24 -56 4Z',c)
 return g(f'translate({x} {y}) scale({s})',arm+g('rotate(180)',arm))
# Interface plates. Each type graphic only carries ink. Live labels use UGUI.
svg('Shade',320,256,grad('v',ink,ink,.84,0)+rect(0,0,320,256,'url(#v)'),1)
svg('Solid',4,4,rect(0,0,4,4,white),1)
svg('Key',92,42,P('M9 4H91L81 42H0Z','#627395')+P('M9 0H92L81 37H0Z',white))
svg('Footer',1600,100,P('M0 21L1412 12L1350 18L1600 0V100H0Z')+P('M0 15L492 12L304 17L0 19Z',sun)+dots(0,31,255,69,7)+g('translate(1600 0) scale(-1 1)',dots(0,27,320,71,7))+chevron(36,48,22,11,33)+chevron(1524,46,4,17,34)+P('M1180 14L1600 3L1460 12Z',cyan),1.2)
svg('Tag',270,62,P('M15 3L269 0L250 57L2 62L15 16L0 16Z',ink)+P('M26 9L242 7L27 11Z',paper)+chevron(245,12,2,9,34))
svg('Option',362,90,P('M34 10L352 2L334 49L360 46L323 80L6 89L19 65L0 65Z',ink)+P('M44 14L331 8L309 74L17 81Z',blue,paper,1.2)+P('M28 75L293 72L151 75Z',white)+dots(46,21,91,42,5)+chevron(306,19,3,9,26,paper))
svg('Focus',362,90,P('M1 36L35 7L355 0L339 34L362 30L325 82L8 89L25 57L0 61L45 30Z',ink)+P('M40 10L351 4L332 43L355 37L322 78L17 84L33 54L5 57L61 24L22 32Z',sun)+P('M25 78L318 73L332 55L322 75L20 84Z',hot)+grit(42,15,269,58,115,ink,.2)+P('M30 24L76 44L15 70L42 46Z')+chevron(308,20,3,10,34,ink))
svg('Card',570,147,P('M2 23L45 28L79 5L548 1L528 13L570 9L517 122L545 124L315 133L391 137L9 147L57 111L1 119L51 72L12 75L61 49Z')+P('M57 35L119 12L529 5L479 11L511 15L163 15L108 21Z',paper)+P('M490 114L38 140L99 129L55 132L146 123Z',paper)+dots(90,25,173,95,7)+P('M201 108L232 24L204 108Z',paper)+chevron(504,27,4,11,45,paper)+grit(303,25,191,82,180,paper,.19))
svg('CardTint',570,147,P('M0 41L87 6L209 3L182 24L220 16L169 119L32 134L43 114L7 117L63 58L16 62L45 39Z',white)+P('M221 4L560 0L293 5L477 8L213 11Z',white)+P('M179 120L523 111L393 122L451 124L157 133Z',white)+grit(68,19,123,88,121,ink,.35))
svg('Picked',604,167,P('M13 64L101 8L558 4L583 0L564 18L602 13L540 137L579 135L4 166L38 122L0 129L50 74L0 93L42 54Z',ink)+P('M1 63L90 10L567 0L520 16L600 12L538 139L554 140L0 165L82 130L3 141L36 96L13 98L60 54Z',sun)+P('M30 160L542 135L511 145L402 146Z',hot))
svg('Pointer',184,90,P('M10 10L184 1L148 60L115 60L85 89L72 64L0 66Z')+P('M21 14L174 8L145 54L111 55L87 81L76 57L7 60Z',sun)+chevron(34,22,2,11,25,ink)+chevron(133,18,2,11,26,ink))
# Corner health panels, timer and signalling.
svg('Frame',745,109,P('M2 12L104 3L737 13L715 59L743 58L657 68L306 68L279 96L41 104L55 84L19 92L30 54L0 59Z')+P('M29 19L115 9L720 17L703 62L72 60Z','#3c3347')+P('M97 19L716 20L701 58L87 57Z',ink,paper,2)+P('M58 98L284 93L278 96L234 97L262 98L54 101Z',paper)+dots(32,21,88,46,6)+chevron(684,64,3,10,13,sun)+grit(295,11,371,6,46)+P('M13 18L105 6L77 93L5 99L21 56L1 61L29 32L8 36Z',ink))
svg('Badge',110,103,P('M7 16L109 3L78 96L0 101L15 67L4 69L29 29L1 31Z',ink)+P('M18 20L100 11L74 89L7 94L19 64L11 65L37 25L9 31Z',white)+P('M41 22L93 17L41 24Z',paper)+grit(25,23,56,58,77,ink,.35))
svg('Life',602,31,rect(0,0,602,31,white)+rect(0,23,602,8,'#cccccc')+rect(0,26,602,5,'#a9a9a9'))
svg('Ticks',602,31,rect(0,1,602,3,white,.7)+''.join(P(f'M{x} 0v{9 if i%5 else 16}h-2V0 M{x} 31v-5h-2v5',ink,o=.78) for i in range(1,20) for x in [i*602/20]))
svg('Timer',190,134,P('M5 8L171 5L156 24L189 21L152 69L165 67L128 108L114 108L103 127L52 128L64 116L28 94L34 81L17 82L26 60L0 28L34 31Z')+circ(95,63,55,ink,paper,3)+circ(95,63,49,blue)+storm(95,63,1.48,'#314861')+P('M11 15L44 16L25 24ZM141 103L153 85L169 85Z',sun)+chevron(76,115,4,12,12))
svg('Win',47,37,P('M16 2H46L32 34H1Z',ink,paper,1.6)+P('M20 7H39L29 29H8Z','#404d68'))
svg('Lit',47,37,P('M16 2H46L32 34H1Z',ink,sun,2)+P('M20 7H39L29 29H8Z',sun)+P('M22 9H34L18 21Z',white))
svg('Notify',240,60,P('M2 8L56 4L239 1L221 36L240 30L215 54L0 60L13 23L0 26Z')+P('M18 13L232 6L214 40L229 36L209 49L7 55Z',white)+chevron(25,22,2,8,17,ink))
svg('Combo',220,134,P('M1 75L45 46L11 53L94 15L136 14L193 1L173 38L206 28L174 73L220 72L169 111L42 126L6 134L38 96L0 108L36 69Z')+P('M1 81L77 25L151 4L47 50Z',sun)+P('M52 104L216 77L193 111L13 132Z',sun)+grit(34,48,130,50,90))
svg('GateSplash',1100,286,P('M0 106L230 59L117 57L816 14L643 45L1075 15L972 61L1100 65L952 127L1026 124L844 201L944 200L607 238L698 245L123 279L204 244L15 247L163 195L48 207L209 118Z')+P('M0 95L357 43L176 53L852 12L183 70Z',sun)+P('M134 266L1000 176L849 209L926 210L419 255L626 222Z',hot)+g('translate(266 65)',dots(0,0,430,128,8),.56)+chevron(181,121,3,22,63)+chevron(901,81,3,22,63)+grit(235,85,544,108,265,white,.21)+storm(550,128,3.3,blue))
svg('Manual',1510,784,P('M2 65L65 22L1451 0L1404 29L1510 15L1485 675L1503 653L1469 760L14 783L35 711L0 742Z')+P('M35 118L69 39L1466 22L1449 106L1111 100L1280 109L61 125Z',blue)+P('M44 125L1447 112L1119 120L1293 121L44 132Z',sun)+dots(86,42,333,65,7)+chevron(127,55,7,23,42)+chevron(1287,42,7,23,42)+P('M61 684L1464 675L1309 679L1432 682L65 688Z',paper)+P('M0 759L395 759L31 771Z',cyan)+P('M1217 752L1494 716L1473 751Z',hot),1.26)
svg('Ribbon',644,57,P('M0 8L102 5L49 2L625 1L602 13L643 11L610 44L442 52L522 46L3 56L28 28L2 35Z',white)+dots(124,12,132,30,5)+chevron(585,13,4,12,23,ink)+grit(84,17,442,23,85,ink,.2))
svg('Rule',642,6,P('M0 2L642 0L623 4L135 3L37 6Z',white))
svg('Score',307,82,P('M32 5L297 1L271 41L306 35L231 77L0 80L16 49L4 51L45 17L12 17Z')+P('M45 12L278 6L248 45L280 41L231 68L21 74Z',sun)+chevron(62,21,3,12,35,ink)+chevron(217,18,3,12,35,ink))

# Floor distance strip. 300 design pixels / character height, compressed vertical perspective.
b=''
for i in range(-14,15):
 x=1200+75*i
 if i%2==1:
  b+=P(f'M{x-5} 36h10l1 6h-11Z',paper,o=.64)
  continue
 d=12 if i%4 else 23
 b+=P(f'M{x-9} 27h18l1 {d}h-20Z',ink,o=.69)+P(f'M{x-7} 28h14v{d-3}h-14Z',paper)
 if i!=0 and i%4==0:
  b+=P(f'M{x-18} 17h36l-4 6h-27Z',sun)
 if i<14:b+=P(f'M{x+17} 27h116l-4 3h-112Z',paper,o=.61)
b+=g('translate(1200 34) scale(1 .36)',circ(0,0,84,ink,paper,5)+circ(0,0,74,ink,paper,2)+storm(0,0,1.26,sun))
for x,d in [(150,1),(2250,-1)]:
 b+=g(f'translate({x} 0) scale({d} 1)',P('M-175 9H10L-1 64H-151Z',ink)+chevron(-112,15,5,24,40,sun)+P('M31 13L69 37L24 54L44 36Z',sun,ink,2)+P('M-4 5H10L4 68H-12Z',hot))
b+=grit(55,23,2290,29,240,blue,.5)
svg('Scale',2400,72,b,1.5)
svg('Shadow',360,72,'<radialGradient id="rad"><stop stop-color="#10122a" stop-opacity=".8"/><stop offset=".56" stop-color="#0d1732" stop-opacity=".52"/><stop offset="1" stop-color="#0a162e" stop-opacity="0"/></radialGradient><ellipse cx="180" cy="36" rx="180" ry="36" fill="url(#rad)"/>'+P('M17 38L132 26L88 23L236 26L309 38L250 47L95 45L133 42Z',ink,o=.34),1)
# A three-bladed weather array. Rotor pivot fixed at .5 .5 and separate turbine base.
steel='#4c6686'
blade=P('M-4 -5Q-8 -11 -7 -28L0 -114L3 -116L3 -21L2 -6Z',paper,steel,1.3)+P('M-5 -12L0 -107L-1 -21L1 -5Z','#89a1b5')+P('M-1 -91L0 -110H2V-91Z',hot)
svg('Rotor',240,240,g('translate(120 120)',''.join(g(f'rotate({i})',blade) for i in [0,120,240])+circ(0,0,8,steel)+circ(-1,-1,6,paper)+circ(-2,-3,3,hot)))
svg('Pylon',100,220,P('M42 6H58L63 218H36Z',steel)+P('M44 6H53L50 216H39Z',paper)+P('M45 3L64 9L58 20L38 11Z',steel)+P('M39 153H61V172H39Z',hot)+P('M34 181H65V187H34Z M29 193H69V199H29Z M21 217L28 200H70L79 217Z',steel)+P('M34 204H58V208H31Z',paper)+P('M1 217L22 213H94L65 220H9Z','#fffce7'))
svg('Shine',240,88,P('M0 46L102 42L116 39L118 14L122 38L139 42L237 43L147 47L124 50L118 77L114 50Z','#fff6c9')+circ(119,44,9,white))
svg('Glare',192,192,'<radialGradient id="glow"><stop stop-color="#fffee9"/><stop offset=".21" stop-color="#ff9644" stop-opacity=".81"/><stop offset="1" stop-color="#ff2a03" stop-opacity="0"/></radialGradient>'+circ(96,96,96,'url(#glow)')+circ(96,96,9,paper)+P('M0 94H192L93 98Z',sun,o=.8),1)
svg('WindSockPole',84,430,P('M37 5H48L54 411H34Z',ink)+P('M38 10H43V391H36Z',paper)+P('M39 61H47L48 98H38ZM37 129H48L49 177H37ZM37 204H49L50 242H35Z',hot)+P('M23 378H61L68 422H19Z',blue,ink,3)+P('M26 384H49V417H24Z','#9aafbe')+P('M21 405H61L70 410H23Z',sun)+P('M10 422H73L81 429H3Z',ink)+circ(42,8,8,ink)+circ(41,7,5,sun)+P('M28 23H54V37H28Z M29 65H51V77H29Z',ink)+P('M32 25H42V29H32Z M32 68H43V71H32Z',paper))
# Custom 16-cel fabric cycle, broad high pressure folds lose height at the attachment.
for k in range(16):
 phase=k/16*2*pi
 def pt(t,v):
  y=t*(25*sin(phase*2-7.9*t)+8*sin(phase*3-18*t)+12*sin(phase-5*t))
  f=1+.22*sin(phase*2-10*t)
  return (round(466-t*(445+9*sin(phase*2)),1),round(76+y+(30-13*t)*f*v+t*7,1))
 def patch(u,v,y1,y2,col,line='none',w=0):
  ts=[u+i*(v-u)/40 for i in range(41)]
  vals=[pt(t,y1) for t in ts]+[pt(t,y2) for t in ts[::-1]]
  return P('M'+' '.join(f'{x} {y}' for x,y in vals)+'Z',col,line,w)
 b=patch(0,1,-1,1,'#f3411c',ink,5)+patch(0,1,.52,1,'#a62520')+patch(0,1,-1,-.87,'#ffae32')
 for t in [.07,.37,.69]:
  b+=patch(t,t+.132,-1,1,paper)+patch(t,t+.132,.5,1,'#a7b1c5')
 for m in range(-2,3):
  at=(phase*2-.9-pi*.5-2*pi*m)/7.9
  for rad,op in [(.15,.07),(.095,.12),(.045,.10)]:
   if at+rad>0 and at-rad<1:b+=g('',patch(max(0,at-rad),min(1,at+rad),-.95,.83,ink),op)
 b+=patch(0,.025,-1,1,ink)+patch(.972,1,-1,1,ink)
 svg('Cloth%02d'%k,480,160,b,1)
for n in range(6):
 yy=[4,8,19,32,24,10][n]
 svg('Gull%d'%n,98,46,P(f'M4 {yy}Q23 {yy-3} 48 20Q66 {yy-8} 95 {yy+3}Q71 {yy+3} 55 25L62 29L49 26L32 26L43 22Q21 {yy+2} 4 {yy}',steel,paper,2.7)+P(f'M1 {yy}Q14 {yy} 24 {yy+2}Z',ink))
# Distant spindrift filaments and glints
b=''
for n in range(67):
 x=random.uniform(20,610);y=random.randint(13,96);t=random.randint(9,110)
 b+=P(f'M{x} {y}l{t} -6l{-t*.52} 5l-6 2Z',white,o=random.uniform(.18,.8))
svg('Spume',730,106,b,1.3)
svg('Gust',560,92,P('M2 15Q137 32 320 27Q108 35 2 15ZM74 16Q328 49 560 18Q359 57 74 16ZM377 51Q234 68 0 42Q186 73 377 51Z',paper)+P('M69 70L134 72L102 74ZM283 70L407 62L335 71Z',paper),1)
svg('Sheen',330,72,P('M1 49L82 42L73 36L163 41L143 34L251 37L219 42L330 40L270 45L127 47L110 52Z M78 59L174 52L201 58L157 63Z M224 23L318 21L276 25Z',paper)+grit(5,12,293,50,68,white,1))
def fontbuild(family,new,weight=None):
 ch=''.join(map(chr,range(32,127)))
 if weight:
  ch+=(src/'招式.txt').read_text(encoding='utf8')+'有纳触镜法各朝转像无种空地面结束抢先读防成功落空再试压制恢复可用顶住挥空破防受击出手打断被防住抓取可取消起手收招后撤前冲倒地拆投冲步护甲已用起身突进佯收'+(src/'Signal.cs').read_text(encoding='utf8')+'''暴风警报零号防潮闸第一二三四五六七八九十回合开始开战决胜局终胜利落败失败平局时间到超时击倒双杀重打该轮岚胜岳胜玩家电脑获胜完美对决胜负负方倒地击破出击准备就绪左侧右侧优势先取两胜警戒已中断格挡反击破防防御顶住一击可二冲居合蓄满松拳断雨挑雷退汐撞闸升压铲浪命中连段前后收势轻中重拳脚出招招式移动跳跃蹲下方向键主键区单人对电脑本地双人同键盘双人再战选角继续重开比赛回主菜单暂停返回按键与招式换角色战斗模式下一场剩余生命恢复确认取消！！，。·、：／（）—↑↓←→↖↗↘↙＋ ！?'''
 f=TTFont(next(cache.glob(family+'*.ttf')))
 o=subset.Options();o.name_IDs=['*'];o.name_languages=['*'];o.layout_features=[]
 s=subset.Subsetter(options=o);s.populate(text=ch);s.subset(f)
 if weight:instantiateVariableFont(f,{'wght':weight},inplace=True)
 for rec in f['name'].names:
  if rec.nameID in (1,3,4,6,16,17,2):
   rec.string=('Regular' if rec.nameID in (2,17) else new).encode(rec.getEncoding())
 f.save(dst/(new+'.ttf'))
 shutil.copy2(cache/(family+'_OFL.txt'),dst/(new+'_OFL.txt'))
fontbuild('barlowcondensed','SS_Squall')
fontbuild('notosanssc','SS_Breakwater',870)


