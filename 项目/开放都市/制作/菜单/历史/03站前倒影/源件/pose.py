from ink import *
import base64,numpy as np
from scipy.interpolate import PchipInterpolator
names=['Roam','District','Controls','Time']
live={}
routes=[(0,1),(0,2),(1,2),(1,0),(2,0),(2,1),(1,3),(3,1)]
stills=['Dive','Vault','Brace']
# Portraits are unwarped prints. Coords are top left, image width and height.
layoutArt=[(710,-74,1032,1032),(-32,146,897,598),(782,101,1116,744)]
def actors():
 for id,(_,_,w,h) in zip(stills,layoutArt):
  live[id]=here/'原画'/(id+'.png')
  parts[id]=w,h,-w/2,-h/2,'',1
 # Brushed wave crests meet two exposures of the same city. The former
 # rig's foreground anchors carry light reflected by the clothing.
 r=random.Random(88)
 light='<defs><linearGradient id="tidal" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#161339"/><stop offset=".44" stop-color="#222191"/><stop offset="1" stop-color="#4f60ff"/></linearGradient></defs>'
 light+=path('M-1196 -546 Q-520 -607 12 -590 T1196 -692 L1196 514 Q300 763 -1200 537Z','url(#tidal)')
 light+=path('M-1200 -594 L-180 -559 -366 -549 1199 -640 1199 -417 407 -576 Q-98 -440 -1200 -486Z','#383cda')
 light+=path('M-1200 -568L-548 -543 -330 -563 65 -556 -348 -533 -420 -540 -1196 -508Z M-1200 464Q-57 734 1197 424V552Q248 719 -1200 560Z',R)
 light+=path('M-1198 -579Q-248 -467 1194 -690L1196 -635 Q294 -519 -1186 -519L-557 -530Z M-1199 509Q-18 785 1196 415L1196 435Q350 794 -1199 542',W)
 for i in range(65):
  x=r.uniform(-1044,640);y=r.choice([-563,512])+r.uniform(-82,109)
  light+=at(path('M1 2L258 0 62 6 106 10Z',r.choice([W,M,R])),x,y,r.uniform(-8,3),r.uniform(.2,1.3))
 art('Tide',2400,1520,light,-1200,-760,.8)
 # Recognizable details from the actual destination. Printed in the moving strip.
 s=disk(39,6,256,R)+disk(39,6,228,'#ff8054')+disk(39,6,209,W)
 s+=path('M-1000 -59L601 0 102 -32 992 -12 -483 -78Z M-990 59L-170 28 661 111 -178 52Z M-991 161L950 71 215 136Z',I)
 s+=path('M-985 -91L103 -56 395 -67 810 -59 117 -44Z M42 139L947 67 273 145Z',R)
 for k in range(14):
  s+=box(-481+71*k,48+k*2.2,52,5,M)
 art('Halo',2000,560,s,-1000,-280,.8)
 s=''
 for x,y,c,size in [(-162,-75,M,39),(154,82,R,62)]:
  s+=line(f'M-990 {y}H{x}l259 -147H990',c,size)
  s+=disk(x,y,69,c)+disk(x,y,44,I)+disk(x,y,14,W)
 s+=line('M-998 0H54L199 -86H999',W,11)
 s+=path('M-378 -36L-260 0 -378 36 -352 0Z M87 -155L159 -163 120 -122Z',W)
 art('Interchange',2000,560,s,-1000,-280,.8)
 s=''
 for k in range(-5,6):
  s+=at(path('M-231 152L-20 -149H123L-94 152Z',W if k else R),k*181,24*k)
 s+=path('M-994 64Q-26 -141 999 18L994 58Q-41 -80 -990 106Z',I)
 s+=path('M-995 71Q-25 -124 999 32L998 41Q-18 -113 -995 81Z',R)
 art('Keys',2000,560,s,-1000,-280,.8)
 art('Dot',42,42,disk(0,0,18,W)+disk(0,0,13,I)+disk(0,0,7,R),-21,-21,1.5)
 for id,c in [('Slip',W),('Breakwater',R)]:
  s=path('M-1177 120Q-324 -173 1162 -77Q-116 -131 -572 25L-82 -48Q-531 -4 -1177 161Z',c)
  for i in range(30):
   x=r.uniform(-981,687);y=r.uniform(-107,19)
   s+=at(path('M0 6L330 0 102 4 78 11Z',c),x,y,0,r.uniform(.19,1.31))
  art(id,2400,340,s,-1200,-170,.79)
 art('Spark',84,84,path('M0 -39Q0 -3 38 0Q0 1 0 39Q0 2 -38 0Q0 -1 0 -39',W)+disk(0,0,8,W),-42,-42,2)
 # A narrow glint runs over the visible menu selection, with an echo below it.
 art('Wake',344,48,path('M0 43L273 5 342 3 44 47Z',R)+path('M194 16L316 1 301 6 174 23Z',W),-172,-24,1.55)
@lru_cache(None)
def coded(id):
 return base64.b64encode(live[id].read_bytes()).decode()
def form(id):
 w,h,ox,oy,b,_=parts[id]
 if id in live:return f'<image x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" href="data:image/png;base64,{coded(id)}"/>'
 return b[b.index('>')+1:-6]
