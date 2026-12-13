from pathlib import Path
import os,sys,json,math,random
LAB=Path(os.environ['LOCALAPPDATA'])/'TidePrint_01a27045'
sys.path.insert(0,str(LAB/'python'))
from resvg_py import svg_to_bytes
from PIL import Image,ImageDraw,ImageFont,ImageChops
from io import BytesIO
from math import sin,cos,pi
root=Path(__file__).resolve().parent.parent
os.chdir(root)
D=Path('Print')
V=Path('Source/SVG')
V.mkdir(exist_ok=True)
I='#0B2136';K='#102B43';N='#163953';M='#2C5A70';W='#FFF1CE';F='#FFFEF0';A='#51E5CE';O='#FF572C';Y='#FFD451';B='#58B5FF';C='#B2CED1';Dull='#739BA4';H='#FFFFFF'
def rect(x,y,w,h,c,rx=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{rx}"/>'
def path(d,c=H,attr=''):return f'<path d="{d}" fill="{c}" {attr}/>'
def line(d,c=H,t=2,more=''):return path(d,'none',f'stroke="{c}" stroke-width="{t}" '+more)
def circ(x,y,r,c=H,t=0):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c if not t else "none"}" stroke="{c if t else "none"}" stroke-width="{t}"/>'
def grp(s,x=0,y=0,r=0,z=1,op=1,extra=''):return f'<g transform="translate({x} {y}) rotate({r}) scale({z}) {extra}" opacity="{op}">{s}</g>'
def star(x,y,z,c=H):return grp(path('M0 -22L4 -5L18 0L4 4L0 22L-4 4L-18 0L-4 -5Z',c),x,y,0,z)
def grain(x,y,w,h,gap=8,c=A):
 return ''.join(circ(x+j*gap+(i%2)*gap/2,y+i*gap,round(0.3+gap*.32*(1-i/(h//gap)),2),c)for i in range(h//gap)for j in range(w//gap))
def perf(x,y,n,c=W,g=24):return ''.join(rect(x+i*g,y,g*.55,g*.39,c,g*.08) for i in range(n))
def wave(c):return path('M0 46C14 53 24 21 46 28Q56 31 56 44Q44 33 36 43Q57 73 91 40Q65 73 38 60Q20 48 0 53ZM9 62Q32 48 47 71L33 66L19 70ZM59 67L78 59L68 71Z',c)
def gull(c=H):return path('M0 7Q18 10 32 20Q41 2 73 0Q41 11 32 29Q18 14 0 7Z',c)
def reel(c=H,bg=I):
 return circ(50,50,48,c,3)+circ(50,50,43,c)+''.join(circ(50+26*sin(i*pi/3),50+26*cos(i*pi/3),10,bg) for i in range(6))+circ(50,50,11,bg)+circ(50,50,4,c)
art={}
def svg(name,w,h,body,s=1):
 txt=f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(w*s)}" height="{round(h*s)}" viewBox="0 0 {w} {h}">{body}</svg>'
 art[name]=(w,h)
 src=V/(name+'.svg')
 if not src.exists() or src.read_text('utf-8')!=txt:
  src.write_text(txt,'utf-8')
  (D/(name+'.png')).write_bytes(svg_to_bytes(svg_string=txt))
# 题字骨架（100 方），按笔画而非字库搭建
def mast():
 def stroke(d,size=11):return line(d,H,size,'stroke-linecap="square"')
 def kou(x,y,w,h,z=10):return stroke(f'M{x} {y}h{w}v{h}h-{w}Z',z)
 def day(x,y,w,h,z=10):return kou(x,y,w,h,z)+stroke(f'M{x} {y+h/2}h{w}',z-2)
 chao=path('M4 2L22 12L17 25L0 14ZM2 29L21 39L15 52L0 42ZM1 88L17 59L22 71L12 99Z')+stroke('M29 15H57M43 6V25M28 79H56M43 66V93',11)+day(30,31,25,31,9)+stroke('M61 91Q68 80 68 57V10H92V92H82M70 37H90M70 62H90',10)
 hen=stroke('M52 6V14M91 18H25V57Q25 81 12 92',12)+path('M2 22L15 27L18 48L6 44ZM1 60L21 50V66L3 77Z')+day(42,34,43,28,9)+stroke('M42 62V92L58 88M63 66Q69 86 93 91M78 79L90 70',10)
 fang=stroke('M23 5L27 14M6 23H45M15 25Q17 74 6 90M19 44H39L36 91H26M65 7Q60 26 50 39M62 24H94M85 26Q81 73 51 91M57 43Q66 78 94 92',12)
 ying=day(8,15,24,66,11)+stroke('M48 49V22H87V49M43 55H95M67 6V49Q67 77 42 91M70 56Q74 77 94 91',12)
 she=stroke('M20 6L25 17M6 26H38Q29 51 5 62M24 53V94M28 50L40 62M51 36H91M71 6V86M47 89H94',13)
 letters=grp(chao,31,0,0,1.09)+grp(hen,146,-2,0,1.1)+grp(fang,2,113)+grp(ying,109,112)+grp(she,216,111)
 shape=grp(letters,44,34,-6,1,extra='skewX(-9)')
 def tint(s,c):return s.replace(H,c)
 svg('Masthead',380,260,grp(tint(shape,I),3,7)+grp(tint(shape,O),1,4)+tint(shape,W),2.5)
 # 波浪、海鸥与片盘是独立的活动层
 svg('Sun',120,120,circ(60,60,55,O)+circ(60,60,50,O,2)+grp(grain(20,46,75,52,5,Y),op=.45)+path('M2 75H112L84 82H31L115 86H4L45 91H100L70 96H6Z',I)+grp(wave(W),13,25),2)
 svg('Birds',136,66,grp(gull(W),8,10,-5,.89)+grp(gull(W),86,25,9,.65)+grp(gull(W),54,48,-7,.43),2)
 svg('Reel',100,100,reel(W,I),2)
 svg('Spark',40,48,star(20,24,1))
 svg('Surf',96,96,wave(H),2)
 # 场刊纸沿与套印层
def bases():
 svg('Paper',1000,1080,path('M0 0H980L849 1080H0Z',K)+path('M0 0H960L828 1080H0Z',I)+path('M0 0H738L0 690Z',K)+grp(grain(1,1,820,315,11,M),op=.52)+path('M0 834L740 1080H0Z',K)+grp(grain(0,940,545,140,10,M),op=.4)+path('M944 6L952 3L820 1080H817Z',N)+path('M971 20L984 22L974 172L945 362Z M883 887L859 1080H848Z',O)+grp(''.join(rect(0,i*34,14,21,W,1) for i in range(35)),935,-22,7,1,.58))
 svg('Corner',650,320,path('M0 0H650V94L572 108H489L0 278Z',I)+path('M0 122L601 87L136 174Z',N)+path('M0 121L195 108L475 94L0 148Z',O)+grp(grain(1,0,615,99,7,M),op=.6))
 svg('Tape',480,48,rect(0,0,480,48,I)+perf(2,4,24,W,20)+perf(2,36,24,W,20)+''.join(rect(j*60+3,15,55,18,N)for j in range(8)),2)
 svg('Dash',220,16,perf(0,1,11,H,20))
 svg('Line',96,6,rect(0,0,96,6,H))
 svg('Cut',280,80,path('M11 5L280 0L259 76L0 80Z'))
 svg('Ribbon',650,86,path('M23 5L650 0L621 71L1 85Z',O)+path('M610 74L642 4L650 3L621 75ZM0 78L25 12L14 67Z',W))
 svg('Slip',900,520,path('M12 26L875 0L900 483L10 519Z',O)+path('M0 10L899 18L859 520L23 492Z',I)+grp(grain(40,27,799,163,10,N),op=.72)+grp(perf(0,2,29,W,26),53,456,2,1,.76))
 svg('Footer',1920,270,path('M0 7L675 25L1049 0L1930 36V270H0Z',I)+path('M0 7L675 25L0 62Z M1112 28L1920 9V37Z',N)+path('M0 2L443 24L0 14ZM1687 10L1920 0V10Z',O)+grp(grain(0,32,480,100,10,N),op=.7))
 svg('Status',570,161,path('M13 8L570 0L525 146L0 161Z',I)+path('M0 110L20 7L25 8L6 109Z',A)+path('M473 146L538 146L563 41L542 142Z',O)+grp(grain(375,8,168,89,8,N)))
 svg('Flag',430,98,path('M0 9L430 0L402 98L18 94Z',I)+path('M5 10L429 0L2 16Z',A))
 svg('Proof',160,44,path('M9 1H160L146 43L1 41Z',W)+perf(118,5,2,I,16))
 svg('Receipt',300,122,path('M5 0H299L294 122H0Z')+path('M0 0H32L8 110Z'))
 svg('Leader',420,94,path('M30 0H420L389 94H0Z',I)+perf(23,78,16,C,22)+perf(38,6,16,C,22))
 svg('Frame',400,116,path('M0 8L398 0L385 116H0Z',N)+grp(perf(10,7,17,W,22)+perf(10,99,17,W,22),0,4,-1,1,.68))
 svg('Shutter',1200,790,rect(0,0,1200,790,I)+path('M0 0H1200L0 548Z',K)+grp(grain(0,0,1200,312,16,M),op=.78)+path('M0 698L1200 609V642L0 711Z',O)+path('M0 704L1200 630V640L0 726Z',A)+grp(perf(0,5,34,W,38),-5,729,-3.4))
if __name__=='__main__':mast();bases()
def icons():
 for name,ch in {
  'Flare':path('M51 1L82 36L67 32L91 74L48 96L11 71L17 27L30 45Z',O)+path('M49 31L52 54L63 48L58 77L33 71L45 60L35 59Z',W),
  'Ebb':circ(50,50,44,B)+grp(wave(I),6,1,0,.96)+path('M39 13L26 29L42 27L37 23L58 24L34 20Z',I),
  'Leak':path('M50 2L61 29L89 13L74 40L100 51L71 61L86 88L58 72L49 99L39 72L12 86L27 59L1 50L29 40L15 13L41 30Z',Y)+circ(50,50,15,I)+star(50,50,.54,Y),
  'Strike':path('M50 1L97 89H3Z',O)+path('M54 23L33 60H48L42 78L67 46H52Z',W),
  'Wave':circ(50,50,47,A)+grp(wave(I),4,2),
  'Shield':path('M7 14L50 5L93 14L88 65L50 97L12 64Z')+path('M23 28L49 21V77L28 57Z',I),
  'Hp':path('M5 25L23 8L49 23L73 9L95 25V50L49 91L5 51Z'),
  'Light':path('M59 0L66 32L93 46L58 59L41 100L34 67L7 55L42 40Z'),
  'Lock':line('M25 43V32A25 25 0 0 1 75 32V43',H,12)+rect(10,39,80,54,H,4)+circ(50,62,9,I)+rect(46,62,8,18,I),
  'Check':path('M1 52L13 34L39 54L91 10L98 27L42 90Z'),
  'Claw':path('M14 43L50 5L86 43V64L50 94L14 64Z')+path('M28 52L50 29L72 52L50 71Z',I),
  'Point':path('M7 4H93V96H7Z')+rect(27,23,46,54,I,10),
  'Draw':path('M6 80L85 4L94 18L37 90ZM42 60L93 33L77 57Z')+circ(26,73,8,I),
  'Heavy':path('M0 78L42 24L27 66L80 0L53 60L95 28L65 89Z')+path('M15 75L48 78L47 84Z',I),
  'Heal':circ(50,50,42,H,10)+rect(40,22,20,56,H)+rect(22,40,56,20,H),
  'Project':rect(4,18,92,64,H,6)+path('M39 32L67 50L39 67Z',I)+perf(10,21,6,I,14)+perf(10,72,6,I,14),
  'Guard':circ(50,50,40,H,10)+circ(50,50,24,H,6)+star(50,50,.67),
  'Target':line('M7 40V8H40M60 8H92V40M92 60V93H60M40 93H7V60',H,10)+path('M32 28L72 50L32 72Z'),
  'Empty':line('M14 14L86 86M86 14L14 86',H,8)+circ(50,50,43,H,5),
  'Beacon':path('M16 92L30 32H69L82 92ZM21 27L50 6L78 27Z')+path('M31 41H68L66 51H30ZM27 66H73V72H27Z',I)+rect(41,77,17,16,I),
  'Next':path('M12 8L61 50L12 92ZM58 8L98 50L58 92Z')
 }.items():svg(name,100,100,ch,1.3)
 for k in ['Aim','Closing']:
  arc=circ(160,160,130,I,14)+circ(160,160,130,W,6)+circ(160,160,121,I,2)
  if k=='Aim':
   arc+=''.join(grp(path('M-15 -155L0 -119L15 -155Z',I)+path('M-11 -153L0 -130L11 -153Z',W),160,160,j*90) for j in range(4))
   arc+=''.join(grp(rect(-1,-143,2,7,W),160,160,10*j) for j in range(36)if j%9)
  else:
   arc=circ(160,160,130,I,14)+circ(160,160,130,H,9)+''.join(grp(path('M-32 -132L-9 -151L32 -132Z',H),160,160,j*90+45)for j in range(4))
  svg(k,320,320,arc,1.6)
 # 手排选择线，未选中只留淡墨，焦点加缺角及双三角
 for sk,w,h in [('Menu',450,78),('Row',680,68),('Small',235,67),('Key',206,136),('Film',370,116),('Touch',470,156),('Step',280,88),('Cta',309,76)]:
  for j,c in enumerate([K,N,M,N,K]):
   shape=f'M12 4L{w-1} 0L{w-18} {h-6}L0 {h}Z'
   base=grp(path(shape,c),op=1 if j in (1,2,3) or sk=='Cta' else .03)
   if sk=='Cta':base=path(shape,['#B32F16','#C53B1B','#A22A12','#C53B1B',N][j])+path(f'M18 {h-9}L{w-19} {h-10}L{w-18} {h-5}L7 {h}Z',O)
   if j==0 and sk in ['Menu','Row','Small','Step']:base+=line(f'M25 {h-2}H{w-23}',M,1.5)
   if j in (1,2,3):
    base+=path(f'M12 {h-1}L{w-16} {h-9}L{w-4} {h-3}L2 {h}Z',A if j==3 else Y)
    base+=grp(path('M0 -15L15 0L0 15Z M15 -15L30 0L15 15Z',W if j==2 else Y if sk=='Cta' else O),10 if j!=2 else 18,h/2,0,1 if sk=='Menu' else .55)
    if sk=='Touch':base=grp(base,op=.95)
   if j==4:
    base=grp(path(shape,N),op=.42)+grp(line('M0 4L14 -7M7 8L21 -3',C,4),13,h/2)+line(f'M3 {h-2}H{w-25}',M,2)
    if sk=='Menu':base+=grp(line('M-10 2V-6A10 10 0 0 1 10 -6V2',C,5)+rect(-15,1,30,20,C,2)+circ(0,10,4,I),w-67,h/2-3)
    elif sk=='Cta':base+=grp(''.join(line(f'M{w-30-i*8} 16l-10 27',Dull,3)for i in range(4)),op=.7)
   svg(sk+['Rest','Over','Down','Focus','Off'][j],w,h,base,1.1)
if __name__=='__main__':icons()
