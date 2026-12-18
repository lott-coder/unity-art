"""Run with the isolated .../UI directory argument. Brand new plates from this project's original ink tools."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'源件'))
from press import *
rd.seed(979)
O='#ff783e';B='#7be9ff';M='#ff75b4';Y='#ffcf52'
def vinyl(i,t):
 doc(450,450,3);x=y=225
 el(INK,x,y,224);arc(P,4,x,y,219);arc('#242b43',6,x,y,212)
 for r in range(115,208,5):arc('#333650',1.4,x,y,r)
 for k in (0,180):
  for f,c in [(-13,K2),(-7,'#414965'),(-4,'#777c91'),(0,'#34394e'),(7,'#20273e'),(18,'#424861')]:
   for r in range(116,209,3):arc(c,1.9,x,y,r,k+f+35,k+f+40)
  arc(t,4,x,y,212,88+k,155+k);arc(P,3,x,y,207,110+k,129+k);arc(t,2,x,y,167,k+95,k+122)
 el(INK,x,y,154);el(t,x,y,146);arc(P,4,x,y,150);arc(INK,3,x,y,134)
 for k in range(0,360,20):arc(INK,5,x,y,140,k,k+4)
 spots(INK,132,166,9,9,19,14,.2)
 typeat(P,225,399,15,'BB   /   '+str(i)+'     •     STEREO',w=3)
def stroke(q,a=23,b=9):
 path(INK,a,*q);path(P,b,*q)
def blade(c,x,y):
 poly(c,x-92,y+76,x-64,y+34,x+92,y-85,x+62,y-34,x-60,y+60)
 path(c,16,x-80,y+16,x-34,y+77)
def pistol(c,x,y):
 poly(c,x-72,y-36,x+85,y-36,x+78,y-3,x-4,y+3,x-30,y+66,x-74,y+66,x-50,y-2,x-83,y-2)
 path(c,10,x-31,y+21,x+6,y+21,x+19,y-1)
# Each miniature is drafted on the 450-unit label, also pressed separately for the HUD.
def emblem(i,c,f):
 def wave(*q,w=15):path(c,w,*q)
 def ring(r,x=225,y=225,w=14,a=0,b=360):arc(c,w,x,y,r,a,b)
 def spark(x=225,y=225,r=61):star(c,x,y,4,r,r*.25)
 def note(x,y):
  el(c,x,y,24,18);rect(c,x+12,y-85,x+24,y);poly(c,x+12,y-85,x+49,y-62,x+45,y-40,x+15,y-54)
 def burst(x,y,n,r,w=9):
  for a in range(n):
   t=a*pi*2/n;wave(x+r*cos(t)*.43,y+r*sin(t)*.43,x+r*cos(t),y+r*sin(t),w=w)
 if i==1:ring(111);ring(77);spark()
 if i==2:
  for o in (-24,24):wave(123,259+o,195,234+o,220,266+o,321,173+o)
  spark(304,164,35)
 if i==3:
  for x in (207,304):poly(c,x,153,x,297,x-91,225)
 if i==4:
  for k in range(3):rect(c,134+55*k,257-50*k,184+55*k,294-50*k)
  wave(127,225,223,134,187,134);wave(223,134,223,170)
 if i==5:
  for v in (178,220,262):wave(140,v,225,v+36,310,v)
  spark(224,145,34)
 if i==6:
  for n in range(3):poly(c,128+n*13,211+n*38,325-n*22,134+n*66,198+n*10,232+n*38)
 if i==7:
  poly(c,135,199,181,199,242,154,241,296,176,251,135,251);ring(92,218,225,16,-53,53);wave(166,248,177,300)
 if i==8:
  for x,y in ((184,194),(266,256)):ring(65,x,y);el(c,x,y,19)
 if i==9:poly(c,231,113,313,113,242,206,306,185,165,340,207,241,142,262)
 if i==10:
  poly(c,127,251,182,178,174,213,228,105,246,180,311,143,298,234,235,321,163,304)
  poly(f,172,272,223,202,219,253,263,218,234,288)
 if i==11:
  for k in range(3):ring(91-20*k,227,223,12,167,363-k*18)
  wave(135,290,240,290,299,258)
 if i==12:
  ring(72,262,242);spark(262,242,49)
  for k in range(3):wave(126+k*4,178+39*k,203,178+39*k,w=9)
 if i==13:
  for k in range(3):ring(108-k*25,225,259,15,183,355)
  spark(149,266,46)
 if i==14:
  for x in (187,263):ring(68,x)
  note(212,272)
 if i==15:
  for k in range(3):wave(135,192+42*k,240,192+42*k,313,136+42*k,w=13)
 if i==16:
  poly(c,138,190,210,140,231,158,248,137,311,206,236,294,220,278,199,306)
  star(f,219,216,5,43,19)
 if i==17:
  wave(144,134,144,292,308,292,w=22)
  for r in (57,98,136):ring(r,159,277,13,270,360)
 if i==18:
  for r in (35,70,105):ring(r,213,225,17,298,422);ring(r,237,225,17,118,242)
 if i==19:
  ring(99,w=18,a=55,b=319);spark(282,248,61);spark(178,197,28)
 if i==20:star(c,230,201,5,91,42);wave(151,302,302,302)
 if i==21:
  for x,y in ((151,169),(231,156),(133,214),(214,210),(167,256),(248,251)):rect(c,x,y,x+68,y+37)
 if i==22:
  for v in (1,-1):wave(153,225-68*v,296,225+68*v);el(c,153,225-68*v,24);el(c,296,225+68*v,24)
 if i==23:
  ring(93,225,235);ring(54,225,235)
  for v in (-1,1):wave(225+v*60,132,225+v*13,220)
 if i==24:
  for x,y in ((150,280),(213,259),(277,238)):note(x,y)
  wave(164,194,305,148)
 if i==25:
  star(c,225,223,8,114,74);el(f,222,220,45);wave(156,283,284,154,w=13)
 if i==26:
  for k in range(4):
   a=k*pi/2;poly(c,*[v for x,y in [(26,-18),(108,-35),(67,59),(67,2)] for v in (225+x*cos(a)-y*sin(a),225+x*sin(a)+y*cos(a))])
  ring(45)
 if i==27:
  for k in (-1,1):
   for d in (-29,0,29):wave(148,225+d+63*k,303,225+d-63*k,w=10)
 if i==28:
  for k in (-1,1):blade(c,225+19*k,225+15*k)
 if i==29:
  for a in [-.85,-.42,0,.42,.85]:
   poly(c,150,225,204+110*cos(a-.14),225+116*sin(a-.14),214+110*cos(a),225+116*sin(a),204+110*cos(a+.14),225+116*sin(a+.14))
 if i==30:
  poly(c,190,143,300,143,256,304,150,304)
  for k in range(4):path(f,10,204-8*k,170+k*32,273-8*k,170+k*32)
 if i==31:
  blade(c,225,225);wave(148,150,299,308,w=27);star(f,225,225,4,53,15)
 if i==32:
  blade(c,209,237);pistol(c,215,208);spark(289,160,59);path(f,8,165,193,224,193)
 if i==33:
  ring(105,w=21,a=59,b=338);poly(c,296,223,303,153,339,206);blade(c,223,222)
 if i==34:
  for q in [(165,122,211,198,264,149),(117,239,199,218,158,162),(251,212,305,159,334,236),(226,249,280,305,281,243),(135,275,195,248,205,326)]:poly(c,*q)
  spark(222,223,47)
 if i==35:
  for a in (0,180):
   ring(110,w=22,a=a+22,b=a+162);ring(73,w=16,a=a+51,b=a+175)
  el(c,225,225,36);el(f,225,225,13)
 if i==36:
  for x in (142,183,224,265,306):
   h=86-abs(x-224)*.65;wave(x,225-h,x,225+h,w=21)
  path(f,6,120,224,337,224)
 if i==37:
  poly(c,134,180,210,195,179,215,204,236,135,229)
  poly(c,318,180,238,200,267,224,233,251,314,229)
  poly(c,224,106,196,201,221,213,211,334,249,209,222,194,252,120)
  wave(163,281,188,257);wave(286,282,265,263)
 if i==38:
  burst(224,201,12,86,13);el(c,224,201,22);spark(150,277,35);spark(296,266,29);wave(224,262,193,322,w=12)
 if i==39:
  ring(94,226,226,14);ring(68,226,226,12,123,344);spark(265,180,85)
  star(f,265,180,4,37,8)
 if i==40:
  note(204,245);wave(137,241,206,293,296,186);wave(313,157,313,295,w=18);spark(217,143,29)
 if i==41:
  ring(94,w=23,a=30,b=307);poly(c,223,185,318,217,315,126);wave(141,268,234,268,w=13);wave(120,229,200,229,w=12)
 if i==42:
  ring(106,w=15,a=15,b=167);ring(106,w=15,a=195,b=347);star(c,225,225,8,92,46);el(f,225,225,22)
 if i==43:
  el(c,183,193,55);el(c,267,193,55);poly(c,131,205,318,205,225,324)
  path(f,12,122,219,188,219,211,177,237,254,256,218,328,218)
for j,t in enumerate([B,'#9394ff','#ff912e',L,Y,'#ff6c47',M,'#ffbe51','#ddaaff',C,'#ff855f','#74ffac']):
 i=32+j;vinyl(i,t);emblem(i,INK,t);save(f'Disc{i:02}',3)
for i in range(1,44):
 doc(450,450,2);emblem(i,'#ffffff',(0,0,0,0));save(f'MTStrike{i:02}')
# Die-cut paper, underprint, mixer lane lamps and zoomable vinyl knockout symbols
WHT='#ffffff'
doc(590,145,2);poly(INK,46,12,580,2,566,108,580,127,26,139,1,66)
poly('#202442',15,65,46,17,571,7,549,122,45,129);poly('#13172e',105,29,572,9,556,110,113,126)
spots('#303953',426,33,9,9,14,10,.25);check('#394362',493,115,8,2,7)
save('MTStem',2)
doc(490,737);poly('#050817',8,48,485,0,474,710,3,732);poly('#191c36',16,58,475,9,465,705,12,725)
poly('#0d1025',24,68,464,16,456,685,17,712);spots('#202541',245,55,10,10,21,46,.23)
check('#343b5c',27,666,8,3,9);path('#44516b',3,30,353,450,348);save('MTLiner')
doc(494,324);poly(INK,2,18,492,6,481,303,6,318);poly('#181c37',10,24,483,15,474,294,10,308)
for k in range(5):path('#39405e',2,30,69+46*k,457,68+46*k)
save('MTRack')
doc(590,145);brush(WHT,48,18,492,102,-.021,.095);check(INK,471,94,12,2,6);save('MTStripe')
doc(582,600);brush(WHT,64,199,515,376,-.286,.07);spots(INK,50,252,12,12,32,19,.27);check(INK,407,470,19,2,7);save('MTStain')
doc(244,244);el(INK,122,122,120);arc('#9295ac',4,122,122,117)
for rad in range(76,111,5):arc('#383c57',2,122,122,rad)
for a in (0,180):
 for q in range(81,113,5):arc('#c5bdd1',2,122,122,q,a+23,a+50)
el('#353b55',122,122,76);save('MTWax')
doc(230,230);el(WHT,115,115,104);arc(INK,4,115,115,98);save('MTFace')
doc(192,192);arc(WHT,9,96,96,90,13,176);arc(WHT,9,96,96,90,196,352)
for k in range(3):arc(WHT,8,96,96,77,269+10*k,274+10*k)
save('MTCue')
doc(84,80);path(WHT,12,42,0,42,71);poly(WHT,8,28,42,46,76,28,42,78);save('MTDown')
doc(84,80);poly(WHT,19,8,79,8,64,70,4,70);save('MTChip')
doc(165,126);poly(WHT,7,28,53,63,82,9,113,63,157,28,138,103,24,103);rect(WHT,28,109,135,120)
star(INK,82,72,4,22,7);save('MTCrown')
doc(126,126);el(INK,63,63,57);arc(C,6,63,63,56);path(C,14,26,68,51,91,99,32);save('MTCheck')
doc(375,78);poly(INK,4,17,365,4,353,64,4,77);check('#474f66',306,46,6,2,6);save('MTGrade')
for i in range(15):
 doc(200,200);z=WHT
 def stroke2(*q):path(z,14,*q)
 if i==0:
  for x in range(35,160,33):rect(z,x,43,x+24,93)
  poly(z,36,101,156,101,128,155,56,155);stroke2(52,148,31,109,45,97)
 elif i==1:arc(z,19,108,101,71,0,213);poly(z,42,46,84,109,7,98)
 elif i==2:
  for v in (35,95):stroke2(v,40,v+44,100,v,160)
 elif i==3:
  poly(z,62,36,184,100,62,158,104,100);stroke2(17,74,71,74);stroke2(17,126,71,126)
 elif i==4:
  for v in (43,90,137):poly(z,v,41,v+38,29,v-5,151,v-28,171)
 elif i==5:
  rect(z,26,78,174,122);rect(z,78,26,122,174)
 elif i==6:
  poly(z,53,53,156,53,113,128,83,128);stroke2(28,163,172,163)
 elif i==7:stroke2(33,118,100,172,166,118);stroke2(100,34,100,151);stroke2(25,43,175,43)
 elif i==8:
  for k in range(3):poly(z,25,116+k*25,170-25*k,23+43*k,144-k*30,74+43*k,45,137+23*k)
 elif i==9:stroke2(32,82,100,27,168,82);stroke2(100,34,100,162);stroke2(24,166,176,166)
 elif i==10:poly(z,110,15,174,15,107,89,163,77,55,189,87,121,29,136)
 elif i==11:
  for x in (67,133):arc(z,15,x,102,56)
 elif i==12:star(z,100,100,6,86,40);el((0,0,0,0),100,100,20)
 elif i==13:
  for j in range(5):rect(z,23+32*j,152-j*26,42+32*j,167)
 elif i==14:
  for sx,sy in ((1,1),(-1,1),(1,-1),(-1,-1)):stroke2(100+36*sx,100+72*sy,100+72*sx,100+72*sy,100+72*sx,100+36*sy)
  star(z,100,100,4,60,18)
 save('MTKey%02d'%i)
for kind in ('TideHall','StormDeck'):
 doc(144,144)
 if kind=='TideHall':
  poly(WHT,9,28,51,38,72,67,99,38,138,25,114,70,83,86,77,104,63,104,57,85,28,71)
  path(WHT,9,15,108,48,96,70,110,96,97,130,107)
 else:
  poly(WHT,74,20,108,20,83,61,110,61,52,135,69,80,45,80)
  poly(WHT,6,38,51,53,33,77);poly(WHT,136,51,120,89,112,75)
 save('MTSign'+kind)
