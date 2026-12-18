"""Run with the isolated .../UI directory argument. Brand new plates from this project's original ink tools."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'源件'))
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
for j,t in enumerate([L,'#f9ea5f',M,Y,B,O,'#77baff','#ff9944','#f8be54','#74e2e9']):
 i=j+22;vinyl(i,t)
 if i==22:
  for k in (1,-1):
   poly(INK,*[v for a,b in [(111,197),(158,197),(158,164),(219,225),(158,286),(158,253),(111,253)] for v in (225+(a-225)*k,b)])
   path(P,9,225-92*k,225,225-49*k,225)
  star(P,225,226,4,59,14)
 elif i==23:
  for r,c in [(84,INK),(64,P),(53,INK)]:el(c,225,218,r)
  star(t,225,218,8,48,20)
  for d in [-1,1]:path(INK,13,225+d*73,141,225+d*17,218);el(P,225+d*18,217,10)
  path(INK,13,147,309,185,283,265,283,302,309)
 elif i==24:
  path(INK,21,171,264,171,185,294,148,294,232)
  path(INK,10,171,214,294,178)
  for x,y in [(146,272),(269,238)]:el(INK,x,y,36,26);el(P,x-6,y,15,9)
  star(P,222,259,4,48,10)
 elif i==25:
  star(INK,223,223,9,114,64);el(P,217,226,52)
  for x in (167,267):arc(INK,7,x,226,39,0,360)
  stroke([137,293,186,256,314,149],26,9)
 elif i==26:
  for k in range(3):
   q=radians(k*120)
   def spin(x,y):return 225+x*cos(q)-y*sin(q),225+x*sin(q)+y*cos(q)
   arc(INK,30,225,225,103,k*120+5,k*120+82)
   poly(INK,*spin(61,16),*spin(115,23),*spin(88,-55))
  star(P,225,225,4,72,18);el(INK,225,225,16)
 elif i==27:
  pistol(INK,202,229);path(P,7,151,205,262,205)
  for y in (145,211,277):poly(INK,287,211,323,y-10,324,y+16)
  star(P,290,211,6,46,16)
 elif i==28:
  for o in (-39,0,39):path(INK,12,139+o*.5,284+o,284+o*.5,154+o)
  blade(INK,225,225);path(P,7,176,267,288,174)
 elif i==29:
  for x,y in [(208,167),(264,219),(191,279)]:
   poly(INK,x-76,y,x+33,y-25,x+65,y-10,x+35,y+11)
   path(P,6,x+17,y-16,x+23,y+8)
 elif i==30:
  poly(INK,195,149,295,149,260,302,162,302)
  for k in range(4):path(P,10,208-8*k,176+k*31,262-8*k,176+k*31)
  for k in range(3):path(INK,9,122,199+k*28,171-8*k,199+k*28)
  star(P,288,147,4,49,12)
 else:
  blade(INK,222,227);path(P,7,157,279,283,172)
  path(INK,34,146,156,287,305);path(t,7,184,195,255,272)
  star(P,222,227,4,60,16)
 save('Disc%02d'%i,3)
for j,c in enumerate([C,L,'#ffb845','#ff7753','#ff4761']):
 doc(314,314,2)
 el(INK,157,157,155);arc('#6e7084',3,157,157,151)
 for r in range(97,150,6):arc('#303649',2,157,157,r)
 for a in (0,180):
  arc(c,6,157,157,146,a+24,a+88)
  for r in range(101,149,6):arc('#81879c',2,157,157,r,a+108,a+127)
 el(c,157,157,99);arc(P,5,157,157,103);spots(INK,90,122,8,8,16,10,.19)
 typeat(INK,154,151,109,'0'+str(j+1));check(INK,129,223,8,2,7)
 save('FMLevel'+str(j+1),2)
doc(390,390)
for k in range(3):
 arc(L,9,195,195,179,k*120+4,k*120+96);arc(P,3,195,195,186,120*k+53,120*k+110)
 for j in range(9):arc(C,8,195,195,192,120*k+2*j,120*k+2*j+1)
save('FMFocus')
doc(600,192)
poly(INK,4,17,591,4,574,176,18,189);poly(K2,17,21,583,11,564,169,15,180)
spots('#353951',22,35,7,7,46,18,.28)
path('#50556c',4,15,22,580,10);check('#45485d',498,149,10,2,6);save('FMTrack',2)
doc(620,210)
brush(L,46,192,506,11,-.006,.08);poly(L,14,21,77,14,12,64);check(INK,27,26,9,2,4);star(L,588,18,4,23,6);save('FMNeedle')
doc(550,110);poly(INK,4,13,548,0,531,105,4,106);path(C,5,7,17,8,103);check('#393e5c',475,85,9,2,6);save('FMFlag')
doc(602,550);poly(P,36,137,534,16,557,211,582,194,546,472,18,545,33,330,13,345);spots('#cdd1d8',55,138,12,13,36,26,.25);save('FMBlock',2)
doc(250,200);el(INK,123,99,95);arc(P,5,123,99,93);arc(C,8,123,99,83,30,248);arc(L,6,123,99,84,260,340);save('FMRound')
for name,func,c in [('Blade',blade,B),('Gun',pistol,O)]:
 doc(218,210);func(c,107,104)
 if name=='Gun':path(INK,6,65,79,179,79)
 else:path(INK,6,64,143,151,65)
 save('FM'+name)
doc(214,214);el(INK,107,107,105);arc(Y,6,107,107,98);arc(P,18,106,90,42,180,360);rect(Y,50,87,163,157);el(INK,105,118,11);rect(INK,100,118,110,142);save('FMLock')
doc(900,166);brush(INK,54,18,785,126,-.009,.06);path(C,8,47,142,738,137);save('FMInk')
doc(130,130);star(P,66,68,4,61,12);el(Y,66,68,12);save('FMFlash')
doc(360,90)
for y,x in [(33,59),(10,158),(46,250)]:path(INK,8,x-44,y,x-16,y+6,x,y+25,x+20,y+6,x+48,y-3)
save('FMGulls')
doc(1840,79)
rect(INK,0,4,1840,78);rect('#2d425b',0,19,1840,50);rect('#354c63',0,58,1840,69)
path('#fdb575',3,0,6,1840,6)
for j in range(0,1840,64):
 poly(INK,j,15,j+9,15,j+43,55,j+34,55);path('#5c6683',2,j+9,17,j+31,43)
 for y in (22,43,62):el('#6b7890',j+53,y,2)
 rect('#142037',j,62,j+32,66)
save('FMBridge')
doc(1100,202);poly(INK,0,7,1100,0,1100,193,0,201);path(P,8,5,3,1090,3);check(C,8,153,16,2,9);save('FMLane')
for j in range(9):
 doc(112,112,3);c=Y if j in (1,2,6,8) else C
 poly(INK,6,27,56,1,106,27,106,86,56,111,6,85)
 path(c,4,10,29,56,6,102,29,102,83,56,106,10,83,10,29)
 def line(*args):path(c,6,*args)
 if j==0:
  line(28,71,28,47,84,47,84,71);line(50,45,50,31,64,31,64,45)
  for x in [28,56,84]:line(x,61,x,77)
 elif j==1:
  poly(c,25,50,36,32,76,32,87,50)
  for x in range(32,88,16):el(c,x,51,7)
  line(34,57,34,77,78,77,78,57)
 elif j==2:
  line(56,52,56,84)
  for a in [0,120,240]:
   v=[]
   for x,y in [(0,0),(-6,-12),(6,-32),(3,-11)]:
    v.extend([56+x*cos(radians(a))-y*sin(radians(a)),52+x*sin(radians(a))+y*cos(radians(a))])
   poly(c,*v)
  el(c,56,52,5)
 elif j==3:
  poly(c,52,24,52,66,25,66);poly(c,59,36,84,66,59,66);poly(c,23,70,89,70,75,82,36,82)
 elif j==4:
  arc(c,6,56,51,27);line(41,83,56,52,71,83)
  for a in range(0,360,60):line(56,51,56+26*cos(radians(a)),51+26*sin(radians(a)))
 elif j==5:
  line(25,44,56,25,87,44);rect(c,35,46,77,76);rect(INK,41,51,71,62);line(47,72,37,85);line(65,72,75,85)
 elif j==6:
  for a in range(0,360,45):el(c,56+23*cos(radians(a)),56+23*sin(radians(a)),8)
  el(c,56,56,12)
 elif j==7:
  line(25,78,47,32);line(87,78,65,32)
  for y in [37,52,67]:line(56,y,56,y+8)
 else:
  arc(c,7,56,57,20);star(c,56,57,8,36,11);el(INK,56,57,11)
 save('FMPin'+str(j))
doc(90,96,3);poly(INK,1,0,89,48,1,96,22,48);poly('#ffffff',14,12,77,48,14,84,31,48);save('FMArrow')
