from press import *
def mural(station):
 rd.seed(123 if station else 792)
 doc(770,302,2,INK)
 c=L if station else C
 fill='#939f36' if station else '#179caa'
 shadow='#27314b'
 rect(fill,0,0,770,302);spots(INK,0,0,11,11,67,19,.25)
 el(c,399,121,108)
 for i in range(32):
  x=rd.randint(-16,750);w=rd.randint(12,84);y=rd.randint(52,191)
  rect(shadow,x,y,x+w,227);rect(shadow,x+w*.42,y-15,x+w*.65,y)
  for k in range(x+6,x+w-5,9):
   for j in range(y+11,220,17):
    if rd.random()<.43:rect(c,k,j,k+3,j+7)
 poly(INK,0,190,770,190,770,302,0,302)
 if station:
  # Two sets of rails meeting under the elevated station.
  for j in range(-600,1280,90):
   poly(fill,440,183,j,302,j+23,302)
  poly(INK,0,0,478,0,441,101,0,40)
  poly(c,0,0,108,0,420,87,337,67)
  poly(INK,0,23,430,98,429,127,0,100)
  for x in (61,225,331):
   rect(INK,x,40,x+(400-x)*.1,263-x*.19);path(c,3,x+2,99,x+2,247-x*.17)
  path(P,4,0,289,479,192)
  path(c,5,0,253,474,189)
  for x in range(1,410,17):path(c,5,x,261-x*.149,x+6,260-x*.149)
  for i in range(4):
   path(INK,4,359,34+i*17,770,0+i*20)
  poly(INK,400,119,641,14,732,23,800,59,800,249,547,265,400,190)
  poly(c,403,127,593,64,587,229,409,184)
  poly(P,407,125,590,56,603,35,403,119)
  for x in [416,431,449,470,495,534,570]:
   w=(x-400)*.14+6
   poly(INK,x,122-(x-415)*.31,x+w,120-(x+w-415)*.31,x+w,149-(x-415)*.14,x,149-(x-415)*.14)
   path(INK,3,x,149-(x-415)*.14,x,184+(x-415)*.23)
  poly(R,404,168,592,179,592,206,404,173)
  poly(P,580,55,615,30,718,39,751,67,738,215,561,224)
  poly(INK,587,61,619,36,711,44,740,70,724,147,570,151)
  poly(shadow,599,68,657,62,648,133,585,139)
  poly(shadow,669,62,719,69,711,136,662,133)
  path(R,24,570,193,734,188)
  for x in [600,699]:
   el(INK,x,184,23);el(c,x,184,16);el(P,x,184,10)
  typeat(INK,646,164,17,'BB - 02')
  path(INK,11,141,19,141,87);rect(c,98,74,171,136);typeat(INK,134,103,40,'B')
 else:
  for i in range(2):
   a,b=(0,282) if i==0 else (770,483)
   poly(INK,a,0,b,0,b,201,a,293)
   poly(shadow,a,0,b,37,b,184,a,251)
   for j in range(10):
    x=a+(b-a)*j*.1;y=44+j*5
    if j%3==0:rect(INK,x-10,0,x+9,233-4*j)
    else:rect(c,x,y,x+11,y+41-j*3)
   for j in [2,6,9]:
    path(INK,4,a,26*j,b,90+10*j)
   path(c,3,a,288,b,204)
   for j in range(1,6):path(fill,2,a+15*j,301,b,196)
  for i in range(4):path(INK,4,101+i*30,6,334-i*12,69+i*7,475,69+i*6,682,3+i*11)
  poly(INK,80,20,156,20,144,113,67,107)
  rect(c,85,31,142,97);typeat(INK,114,60,42,'A')
  for i in [0,1,2]:
   x,y=143+i*47,176-i*8
   star(C,x,y,5,64,23,27*i)
   path(INK,10,x-21,y+35,x+16,y-31,x-26,y-13,x+24,y)
  for x,r in [(617,66),(663,59)]:
   el(INK,x,158,r);arc(P,6,x,158,r-7);el(INK,x,158,r-18)
   path(C,11,x-34,133,x+25,176,x+12,124)
  path(R,9,441,63,485,63,481,136,437,136,441,63)
  path(P,5,448,76,473,90,449,112)
  path(INK,7,456,143,456,201);path(P,3,455,187,443,206)
  for j in range(30):
   x=rd.randint(64,714);y=rd.randint(238,293);path(fill,rd.randint(1,4),x,y,x+rd.randrange(9,58),y)
 for j in range(5):
  x=rd.choice([rd.randint(1,100),rd.randint(665,770)]);spray(INK,x,277,92,58,60,6)
 save('Subway' if station else 'Yard',6)
def parts():
 doc(420,176)
 brush(INK,28,26,371,137,-.041,.06)
 path(K2,6,45,63,401,47)
 check(C,307,25,12,2,5)
 spray(INK,314,137,136,40,62,8);save('ComboPlate')
 doc(440,198)
 for i in range(25):
  a=i*2*pi/25;r=rd.uniform(135,216)
  poly(L,238+50*cos(a),100+25*sin(a),238+r*cos(a),100+r*.43*sin(a),238+75*cos(a+.41),100+34*sin(a+.41))
 spray(C,313,103,119,74,77,6)
 save('Promote')
 doc(1024,256)
 brush(C,302,69,603,47,-.04);brush(INK,136,65,689,145,-.01)
 brush(L,122,193,864,14,-.034)
 for x,y in [(55,76),(108,72),(172,66)]:
  poly(L,x,y,x+53,y,x+90,y+49,x+41,y+111,x-7,y+111,x+37,y+52)
 spray(P,876,110,85,58,86,4)
 save('WinCut')
 doc(640,146)
 brush(INK,32,25,573,104,-.018,.044)
 path(C,6,100,124,619,112)
 poly(C,51,40,92,39,35,113,8,112)
 poly(L,104,38,132,37,89,113,53,113)
 check(C,525,26,13,2,6)
 save('Clap')
 doc(192,96)
 for i,c in enumerate([C,L]):
  x,y=43+64*i,53-9*i
  poly(c,x-23,y-35,x+76,y-36,x+42,y+35,x-42,y+35)
  poly(INK,x-16,y-28,x+64,y-27,x+38,y+28,x-29,y+28)
  path(c,6,x+6,y-21,x+25,y+1,x-4,y+17)
 save('Logo')
 doc(128,128)
 el(INK,64,64,64);arc(L,5,64,64,59);arc(P,8,64,65,42,166,373)
 for x in (33,95):el(INK,x,74,17,24);el(L,x,74,12,20)
 star(P,64,69,4,21,8,9)
 save('Headset')
 # Vertical ragged leading edge for the wipe.
 doc(292,1080)
 poly(INK,0,0,258,0,87,1080,0,1080)
 for j in range(0,1080,41):
  x=251-j*.16
  poly(C,x-43,j,x+28,j-18,x-8,j+43,x-70,j+41)
  poly(L,x-64,j,x-20,j-18,x-82,j+64,x-95,j+41)
  spray(INK,x-20,j,38,60,35,6)
 save('Splice')
if __name__=='__main__':
 mural(False);mural(True);parts()
