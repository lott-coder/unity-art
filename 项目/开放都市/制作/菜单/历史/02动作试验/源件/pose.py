from ink import *
import base64,numpy as np
from scipy.interpolate import PchipInterpolator
names=['Roam','District','Controls','Time']
codes='RDCT'
live={}
routes=[(0,1),(0,2),(1,2),(1,0),(2,0),(2,1),(1,3),(3,1)]
stills=['Dive','Vault','Brace']
# 2D hero correction relative to the physical pelvis. Left, top, visual width, height, centre of the eyes.
layoutArt=[(702,-63,1010,1010,952,532),(-14,155,869,579,203,294),(766,125,1085,723,1020,356)]
marks=[(1417,128),(332,492),(1218,577),(118,706)]
keyframes=json.loads((here/'动作帧/Projection.json').read_text(encoding='utf8'))
def artasset(id,file,w,h):
 live[id]=file
 parts[id]=w,h,-w/2,-h/2,'',1
def actors():
 for id,(_,_,w,h,_,_) in zip(stills,layoutArt):artasset(id,here/'原画'/(id+'.png'),w,h)
 for id in keyframes:artasset(id,here/'动作帧'/(id+'.png'),608,608)
 art('FlashInk',220,58,path('M0 32L127 25 159 23 176 0 172 21 220 18 177 31 157 57 159 34Z',W),-169,-29,1)
 art('Spark',54,54,path('M0 -24 Q0 -1 23 0Q0 1 0 24 Q0 0 -22 0Q0 0 0 -24',W),-27,-27,2)
 art('Splinter',305,142,path('M6 139L181 23 258 6 219 28 299 12 234 48Z',R)+path('M77 119L277 28 154 94 209 58Z',W),-225,-33,1.3)
@lru_cache(None)
def coded(id):
 return base64.b64encode(live[id].read_bytes()).decode()
def form(id):
 w,h,ox,oy,b,_=parts[id]
 if id in live:return f'<image x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" href="data:image/png;base64,{coded(id)}"/>'
 return b[b.index('>')+1:-6]

