from ink import *
def skyline():
 r=random.Random(17)
 # 1920 wide with 160px of bleed for camera
 sky=grad('sky',[(0,'#f63335'),(32,'#ff6124'),(72,'#ffb332'),(100,'#ffe577')])+box(0,0,1600,900,'url(#sky)')
 sky+=dots('burn',1.25,5,'#e73635')+path('M0 0H1600V65L0 340Z','url(#burn)','opacity=".57"')
 for i in range(32):
  x=r.randint(-100,1600);y=r.randint(36,640);w=r.randrange(20,600)
  sky+=at(path('M0 0L100 -1 67 1 73 2 15 3 26 1Z',Y if i%4 else W,'opacity=".58"'),x,y,-14,w/100,r.random()*2)
 art('Dusk',1600,900,sky,zoom=1.2)
 sun=grad('s',[(0,'#fffcdc'),(56,'#fff1a0'),(100,'#ffad38')])+disk(392,392,348,'url(#s)')
 sun+=disk(392,392,365,'none','stroke="#fff8b7" stroke-width="2" stroke-dasharray="1200 90 340 11 35 4"')+disk(392,392,378,'none','stroke="#fff8b7" stroke-width="1" stroke-dasharray="2 8"')
 art('LastSun',784,784,sun,zoom=1.5)
 # dense graphic buildings
 b=''
 for level in range(2):
  x=-10
  while x<1960:
   w=r.randint(26,95) if not level else r.randint(50,126)
   y=r.randint(74,252) if not level else r.randint(168,328)
   tone=r.choice(['#ff9a38','#ff8650','#ff8844']) if not level else r.choice(['#c94546','#da5044','#f7603c'])
   side=R if not level else '#b13750'
   b+=box(x,y,w,458-y,tone)+box(x+w*.78,y,w*.22,458-y,side)
   if r.random()>.32:
    b+=box(x+5,y-10,w/2,12,tone)+box(x+10,y-42,2,44,tone)+box(x+15,y-18,3,20,tone)
    if w>55:b+=line(f'M{x+9} {y-6}v-24h{w-25}v30m0 -24h{-w+25}',tone,3)
   m=r.randrange(0,3)
   for row in range(0,min(13,int((430-y)/13))):
    if m==0:b+=box(x+3,y+6+row*13,w*.69,6,side)
    else:
     for col in range(0,int(w*.76/12)):
      if r.random()<.5:b+=box(x+4+col*12,y+6+row*13,8,3 if m==2 else 6,r.choice([side,Y,'#ffcb58']))
   x+=w+r.randint(-11,3)
 b+=dots('shadow',1.5,5,I)+path('M0 335L1960 271V458H0Z','url(#shadow)','opacity=".36"')
 art('Skyline',1960,458,b,zoom=1)
 # near rail bridge in forced perspective diagonal, seen below
 b=path('M610 496L1950 5V189L610 517Z',I)
 b+=path('M622 503L1950 60V129Z M1363 333L1401 336 1364 360 1300 649H1250L1319 380 1297 347Z M1710 245L1817 216 1751 360 1681 628H1552L1664 321 1648 259Z',B)
 b+=path('M1367 358L1295 684H1246L1314 383 1280 348 1432 310Z M1774 264L1680 712H1556L1662 332 1624 258 1830 219Z',I)
 b+=path('M1307 380L1316 372 1253 664H1236Z M1662 332L1680 307 1568 718H1550Z',R)
 b+=line('M610 491L1950 -6 M610 483L1950 -32 M610 521L1950 202',I,4)+line('M800 444L1950 66',R,5)
 for j in range(28):
  t=1.105**j*60; x=662+t
  b+=line(f'M{x} {474-t*.391}v{9+t*.03}',I,1+t/140)
  if j%5==0:b+=line(f'M{x} {477-t*.365}v{-40-t*.17}l{-20-t*.03} 10',I,2+t/130)
 b+=line('M820 380Q962 365 1140 216 Q1293 190 1480 30 M820 387Q1009 375 1140 231 Q1359 168 1480 45 M929 410Q1171 329 1269 221 Q1530 147 1750 -22',I,2)
 art('Viaduct',1940,716,b,zoom=1)
 # train across backline slant
 t=''
 for j in range(4):
  x=j*236
  t+=box(x,8,234,41,B,4)+box(x+15,3,47,6,B)+box(x+168,4,41,5,B)+box(x+1,33,232,5,R)+box(x,40,233,3,T)
  for i in range(10):t+=box(x+5+i*23,15,18,14,r.choice([Y,W,R]),1)
  for i in [1,5,8]: t+=box(x+3+i*23,12,22,34,I)+box(x+7+i*23,15,13,11,W)
 art('Express',946,52,t,zoom=1.5)
 # diagonal foreground, asphalt, painted road
 g=path('M0 85L1600 20V300H0Z','#fb6a32')+path('M0 96L1600 27V46L0 185Z',V)+path('M0 101L1600 33V39L0 126Z',I)
 for j in range(10):
  x=j*196-200; g+=path(f'M{x} {198-j*11}l140 -8 182 19 -151 13Z','#ffca60')
 g+=path('M0 298L1480 124 1600 127V300Z',I)+path('M0 211L1356 91 0 245Z M893 162L1600 86V91Z',W)
 g+=dots('halft',1.8,6,'#d44541')+path('M33 287L1383 114 1667 160 210 309Z','url(#halft)','opacity=".7"')
 art('Pavement',1600,300,g,zoom=1.25)
 v=''
 for i in range(28):
  x,y=r.randint(6,1554),r.randint(110,673)
  v+=at(path('M-12 0L16 -5 10 3 1 6Z',r.choice([W,Y,I,'#ff2c21'])),x,y,r.randint(-95,15),r.uniform(.3,1.2))
 for x,y,k in [(680,123,1),(716,137,.6),(645,164,.7),(1430,510,1.6),(1490,471,1.0),(1350,501,.56)]:
  v+=at(path('M-18 -9 Q-7 -8 -3 -2 Q0 -9 14 -10 Q3 -6 -2 3Z',I),x,y,-11,k)
 art('Wind',1600,730,v,zoom=1)
 # crossing power line & signal 
 lamp=line('M0 0 Q175 210 445 164 Q665 149 810 20 M0 42Q245 235 445 164 Q605 181 810 60',I,2)
 lamp+=box(432,83,14,520,I)+box(390,137,97,9,I)+box(391,183,93,6,I)
 lamp+=path('M440 193L395 148H400L446 184 481 143 488 147 447 197Z M432 109L400 101 368 109 368 118H408Z',I)
 for j in range(4):lamp+=box(j*26+394,123,7,15,I)
 lamp+=box(448,264,50,122,I,4)+disk(473,287,15,V)+disk(473,325,15,V)+disk(473,362,15,M)+line('M434 450L432 210',T,3)
 art('Signal',810,604,lamp,zoom=1.25)

