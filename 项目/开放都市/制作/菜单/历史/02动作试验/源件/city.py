from ink import *
# A railway reflected on the upper boundary of a deep indigo pool. Different depths drift independently.
def skyline():
 r=random.Random(72)
 s=grad('d',[(0,'#ff8a43'),(11,'#ff5e53'),(21,'#d35286'),(34,'#7345c6'),(55,'#3436b6'),(83,'#19196a'),(100,'#101343')])
 s+=box(0,0,1600,900,'url(#d)')
 art('Dusk',1600,900,s,zoom=1.2)
 sun='<defs><radialGradient id="halo"><stop offset="0%" stop-color="#fff8b7"/><stop offset="33%" stop-color="#ff9943" stop-opacity=".63"/><stop offset="100%" stop-color="#ff685a" stop-opacity="0"/></radialGradient></defs>'
 sun+=disk(0,0,335,'url(#halo)')+disk(0,0,88,'#fff4c5')
 for i in range(18):
  x=r.uniform(-104,80);y=r.uniform(-84,96)
  sun+=box(x,y,r.randint(10,60),r.uniform(.7,3),r.choice(['#ffbc86',W]),0,'opacity=".9"')
 art('LastSun',680,680,sun,-340,-340,1.4)
 # fading inverted city, one continuous shape with a few windows
 s=grad('fall',[(0,'#3d2466'),(60,'#983877'),(100,'#ee5b6a')])
 b='M-4 0H2108V41';x=2109; lights=''
 while x>0:
  w=r.randint(22,92); y=r.randint(55,149)
  if r.random()<.18: y+=60
  b+=f'V{y}h{-w*.25:.1f}v13h{-w*.39:.1f}v-13h{-w*.36:.1f}V49'
  if r.random()<.22:b+=f'M{x-w*.57:.1f} {y+11}h3v47h-3Z M{x-w} 49'
  if y>85:
   for n in range(3):
    if r.random()<.75:lights+=box(x-w*.8+n*7,r.randint(64,y-15),2,9,'#ffb377')
  x-=w
 s+=path(b+'V0Z','url(#fall)')+lights
 art('Skyline',2100,269,s,zoom=.9)
 # Thin bridge and catenary. No extra signage or texture layers.
 s=box(0,42,2120,9,I)+box(0,37,2120,2,I)+box(0,53,2120,2,I)
 for i in range(18):
  x=i*128
  s+=box(x,38,3,32,I)+line(f'M{x} 67q64 -20 128 0',I,1.4)
  if i%2==0:s+=at(path('M-6 0H6L7 35 19 42H-19L-7 34Z'),x)
 s+=line('M0 35H2120',W,1)
 art('Viaduct',2118,79,s,zoom=.92)
 train=''
 for k in range(4):
  x=k*165
  train+=box(x,1,163,25,I,2)+box(x+3,5,157,2,R)
  for w in range(11):train+=box(x+w*14+5,11,10,8,r.choice([W,Y,'#ffe8a6']),1)
 art('Express',661,27,train,zoom=1.25)
 # Two free-flowing lines of reflected light. Each layer has its own travel.
 for nd,tag in enumerate(['Switchback','Rush']):
  s=''
  for j in range(102):
   x=r.randint(0,2040);y=r.randint(2,131)
   w=r.randint(22,225)
   q=r.uniform(.22,3.2)*(1.6 if y<54 else .6)
   c=r.choice([W,'#ffb472','#ff8c76','#ffd398']) if not nd else r.choice(['#ffa6a4','#b98af5','#ffd3a0'])
   s+=at(path('M0 0Q23 -1 39 0L59 -.4 100 0 52 2 27 .8Z',c,f'opacity="{r.uniform(.18,.92):.2f}"'),x,y,r.uniform(-4,3),w/100,q)
  art(tag,2140,146,s,zoom=.9)
 # white foam broken in perspective at surface
 s=''
 for j in range(78):
  x=r.randint(-44,1764);y=r.randint(0,78)
  s+=at(path('M0 0L72 1 32 4 21 2 9 6Z',W,f'opacity="{r.uniform(.15,.85):.2f}"'),x,y,-2,r.uniform(.3,1.8),r.uniform(.3,1))
 art('Pavement',1820,90,s,zoom=1)
 s=grad('shaft',[(0,'#ffab92'),(100,'#6542de')])
 s+=path('M260 0L74 608 383 0 411 0 192 489 500 0 679 0 104 542 832 0Z','url(#shaft)','opacity=".19"')+path('M494 0L290 426 551 0 582 0 295 448 668 0Z',W,'opacity=".045"')
 art('Signal',889,630,s,zoom=1)
 # refraction flecks, bubbles at three scales. Keep the reading area quiet.
 s=''
 for i in range(90):
  x=r.uniform(9,1560);y=r.uniform(12,835);a=r.uniform(.28,.86)
  s+=disk(x,y,r.uniform(.55,2.9),W,f'opacity="{a:.2f}"')
 for i in range(15):
  s+=at(path('M-9 0Q-1 0 0 -15Q0 0 10 0Q0 0 0 14Q0 0 -9 0Z',W),r.randrange(12,1580),r.randrange(45,814),13,r.uniform(.28,.82))
 art('Wind',1600,880,s,zoom=1)
 for i in range(3):
  s=''
  for j in range(12):
   x=r.uniform(16,166);y=r.uniform(35,565)
   size=r.uniform(.13,.92)*(1.8 if j==1 else 1)
   s+=at(disk(0,0,12,M,'opacity=".14"')+path('M-12 3Q-16 -12 -1 -13L-4 -10Q-11 -9 -12 3 M12 1 Q9 12 -1 11 Q11 16 12 1',W)+disk(3,-9,1.6,W),x,y,r.uniform(-45,45),size,.97*size)
  art('Air'+str(i),201,600,s,zoom=1.4)
 # Three authored ring lengths. Dark plane beneath the hand buckles into angular crests.
 art('Ripple',792,170,path('M7 100Q6 32 419 22Q61 40 27 97Q80 134 286 131Q40 146 7 100 M535 30Q752 29 783 78Q757 58 605 53L677 51Z M307 148Q560 142 730 102Q633 145 307 148',M)+path('M58 74L135 44 120 55 219 33Q163 52 58 74 M465 129L762 86Q690 119 465 129Z',W),-396,-85,1.6)
 art('Flare',1400,320,path('M0 309Q480 94 1392 0Q625 122 400 235L516 192Z',W)+path('M404 264L1352 36 825 177 969 130Z',R)+path('M432 299Q788 169 1355 86L1058 152 1141 119Z',M),-700,-160,1.15)
 art('Veil',1600,900,grad('fog',[(0,'#351c71'),(100,'#100c50')])+box(0,0,1600,900,'url(#fog)'),zoom=.6)

