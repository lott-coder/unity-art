from ink import *
# A railway reflected on the upper boundary of a deep indigo pool. Different depths drift independently.
def skyline():
 r=random.Random(72)
 s=grad('d',[(0,'#5851be'),(26,'#4448be'),(59,'#30308e'),(83,'#202057'),(100,'#15163f')])
 s+=box(0,0,1600,900,'url(#d)')
 art('Dusk',1600,900,s,zoom=1.2)
 # Long gradient centred on the railway, no hard upper edge as it turns through 180 degrees.
 belt='<defs><linearGradient id="evening" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{pos}%" stop-color="{ink}" stop-opacity="{a}"/>' for pos,ink,a in [(0,'#333895',0),(22,'#b95586',.46),(36,'#ff9b5d',1),(48,'#ff7151',1),(53,'#ff935b',1),(60,'#dd657d',.89),(73,'#8469c6',.36),(100,'#6056bc',0)])+'</linearGradient></defs>'
 art('Peach',2450,770,belt+box(-1225,-385,2450,770,'url(#evening)'),-1225,-385,.72)
 shade='<defs><linearGradient id="shade"><stop offset="0" stop-color="#222058" stop-opacity="0"/><stop offset=".31" stop-color="#252669" stop-opacity=".12"/><stop offset=".49" stop-color="#262675" stop-opacity=".92"/><stop offset="1" stop-color="#1c1b60"/></linearGradient></defs>'
 art('BlueHour',1600,900,shade+box(0,0,1600,900,'url(#shade)'),zoom=.65)
 sun='<defs><radialGradient id="halo"><stop offset="0%" stop-color="#fff8b7"/><stop offset="33%" stop-color="#ff8a50" stop-opacity=".63"/><stop offset="100%" stop-color="#ff685a" stop-opacity="0"/></radialGradient></defs>'
 sun+=disk(0,0,335,'url(#halo)')+disk(0,0,88,'#fff7de')
 for i in range(18):
  x=r.uniform(-104,80);y=r.uniform(-84,96)
  sun+=box(x,y,r.randint(10,60),r.uniform(.7,3),r.choice(['#ffbc86',W]),0,'opacity=".9"')
 art('LastSun',680,680,sun,-340,-340,1.4)
 # fading inverted city, one continuous shape with a few windows
 s=grad('fall',[(0,'#1a1545'),(60,'#542976'),(100,'#c25265')])
 b='M0 35H2100V39';x=2100; lights=''
 while x>0:
  w=min(x,r.randint(24,87)); y=r.randint(58,127)
  if r.random()<.08:y+=27
  b+=f'V{y}h{-w*.25:.2f}v8h{-w*.39:.2f}v-8h{-w*.36:.2f}V39'
  if r.random()<.16:lights+=box(x-w*.57,y+1,2,30,'#9c4c6d')
  if y>85:
   for n in range(3):
    if r.random()<.59:lights+=box(x-w*.8+n*7,r.randint(55,y-15),2,8,'#ffcec1')
  x-=w
 s+=path(b+'Z','url(#fall)')+lights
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
  for w in range(11):train+=box(x+w*14+5,11,10,8,r.choice([W,Y,'#fff5e2']),1)
 art('Express',661,27,train,zoom=1.25)
 # Two free-flowing lines of reflected light. Each layer has its own travel.
 for nd,tag in enumerate(['Switchback','Rush']):
  s=''
  for j in range(25):
   x=r.randint(0,2040);y=r.randint(2,131)
   w=r.randint(22,225)
   q=r.uniform(.22,3.2)*(1.6 if y<54 else .6)
   c=r.choice([W,'#ffb472','#ff8a73','#ffd398']) if not nd else r.choice(['#ffa6a4','#b98af5','#ffd3a0'])
   s+=at(path('M0 0Q23 -1 39 0L59 -.4 100 0 52 2 27 .8Z',c,f'opacity="{r.uniform(.18,.92):.2f}"'),x,y,r.uniform(-4,3),w/100,q)
  art(tag,2140,146,s,zoom=.9)
 # white foam broken in perspective at surface
 s=''
 for j in range(18):
  x=r.randint(-44,1764);y=r.randint(0,78)
  s+=at(path('M0 0L72 1 32 4 21 2 9 6Z',W,f'opacity="{r.uniform(.15,.85):.2f}"'),x,y,-2,r.uniform(.3,1.8),r.uniform(.3,1))
 art('Pavement',1820,90,s,zoom=1)
 s=grad('shaft',[(0,'#ffab92'),(100,'#4338bf')])
 s+=path('M260 0L74 608 383 0 411 0 192 489 500 0 679 0 104 542 832 0Z','url(#shaft)','opacity=".19"')+path('M494 0L290 426 551 0 582 0 295 448 668 0Z',W,'opacity=".045"')
 art('Signal',889,630,s,zoom=1)
 # refraction flecks, bubbles at three scales. Keep the reading area quiet.
 s=''
 for i in range(16):
  x=r.uniform(9,1560);y=r.uniform(12,835);a=r.uniform(.28,.86)
  s+=disk(x,y,r.uniform(.55,2.9),W,f'opacity="{a:.2f}"')
 for i in range(5):
  s+=at(path('M-9 0Q-1 0 0 -15Q0 0 10 0Q0 0 0 14Q0 0 -9 0Z',W),r.randrange(12,1580),r.randrange(45,814),13,r.uniform(.28,.82))
 art('Wind',1600,880,s,zoom=1)
 for i in range(3):
  s=''
  for j in range(7):
   x=r.uniform(16,166);y=r.uniform(35,565)
   size=r.uniform(.21,1.25)*(1.8 if j==1 else 1)
   s+=at(disk(0,0,12,M,'opacity=".14"')+path('M-12 3Q-16 -12 -1 -13L-4 -10Q-11 -9 -12 3 M12 1 Q9 12 -1 11 Q11 16 12 1',W)+disk(3,-9,1.6,W),x,y,r.uniform(-45,45),size,.97*size)
  art('Air'+str(i),201,600,s,zoom=1.4)
 # The ripple follows the heel and the still figure at rest.
 art('Ripple',792,170,at(path('M7 100Q6 32 419 22Q61 40 27 97Q80 134 286 131Q40 146 7 100 M535 30Q752 29 783 78Q757 58 605 53L677 51Z M307 148Q560 142 730 102Q633 145 307 148',M)+path('M58 74L135 44 120 55 219 33Q163 52 58 74 M465 129L762 86Q690 119 465 129Z',W),-396,-85),-396,-85,1.6)
 art('Veil',1600,900,grad('fog',[(0,'#2c2193'),(100,'#0d0a3b')])+box(0,0,1600,900,'url(#fog)'),zoom=.6)

