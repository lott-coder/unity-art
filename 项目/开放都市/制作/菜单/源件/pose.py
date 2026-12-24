from ink import *
import base64,numpy as np
from scipy.interpolate import PchipInterpolator
names=['Roam','District','Controls','Time']
live={}
routes=[(0,1),(0,2),(1,2),(1,0),(2,0),(2,1),(1,3),(3,1)]
stills=['Dive','Stroll','Rest']
# Portraits are unwarped prints. Coords are top left, image width and height.
layoutArt=[(710,-74,1032,1032),(157,111,448,672),(729,166,939,626)]
def actors():
 for id,(_,_,w,h) in zip(stills,layoutArt):
  live[id]=here/'原画'/(id+'.png')
  parts[id]=w,h,-w/2,-h/2,'',1
 # Two small reflections follow the orbit of the waterfront.
 for name,c in [('Droplet',W),('Pearl','#ffdcb9')]:
  s=path('M-67 8Q-78 -42 -24 -63L-38 -52Q-66 -34 -67 8 M64 -10Q64 46 10 62Q46 54 64 -10',c)
  s+=disk(-42,-38,4,c)+disk(-48,-27,2,c)+disk(-3,-3,64,c,'opacity=".055"')
  art(name,158,158,s,-79,-79,1.55)
 art('Dot',42,42,disk(0,0,18,W)+disk(0,0,13,I)+disk(0,0,7,R),-21,-21,1.5)
 art('Spark',84,84,path('M0 -39Q0 -3 38 0Q0 1 0 39Q0 2 -38 0Q0 -1 0 -39',W)+disk(0,0,8,W),-42,-42,2)
 # A narrow glint runs over the visible menu selection, with an echo below it.
 art('Wake',344,48,at(path('M0 43L273 5 342 3 44 47Z',R)+path('M194 16L316 1 301 6 174 23Z',W),-172,-24),-172,-24,1.55)
@lru_cache(None)
def coded(id):
 return base64.b64encode(live[id].read_bytes()).decode()
def form(id):
 w,h,ox,oy,b,_=parts[id]
 if id in live:return f'<image x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" href="data:image/png;base64,{coded(id)}"/>'
 return b[b.index('>')+1:-6]
