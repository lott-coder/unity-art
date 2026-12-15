"""离线走片。所有动作取自已打包的 Sprite 图集。环境初验只在评审时作为布景。"""
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import math,sys,json,hashlib
from pathlib import Path
from functools import lru_cache
from poses import *
root=Path(__file__).resolve().parents[1]
scenery=root.parent/'首案环境/预览/初验'
directory=root/'预览'
u=Path(sys.argv[1]) if len(sys.argv)>1 else Path('D:/やりたい放題/HD2DTest')
spec=json.loads((u/'ArtHandoff/QiduAfter.json').read_text(encoding='utf-8'))
atlas={v['id']:Image.open(u/('Assets/Resources/QiduAfter/'+v['id']+'.png')).convert('RGBA') for v in spec['actors']}
idx={f['name']:f for v in spec['actors'] for f in v['frames']}
gold='#e9bb7c';paper='#faedce';ice='#85ead6';quiet='#bbcdc7'
@lru_cache(maxsize=120)
def font(n,f='kai'):return ImageFont.truetype('C:/Windows/Fonts/'+{'kai':'simkai.ttf','sans':'msyh.ttc','song':'simsun.ttc'}[f],n)
def label(board,xy,s,n=22,col=paper,align='mm',f='kai',stroke=0):
    ImageDraw.Draw(board).text(xy,s,font=font(n,f),fill=col,anchor=align,stroke_width=stroke,stroke_fill='#151522')
def num(c,a,t):
    n,d,loop,marks=timings(c,a)
    return min(n-1,max(0,int(t*n/d+1e-7)%(n if loop else 1000000)))
@lru_cache(maxsize=2400)
def get(c,a,d,i,m,flip=False):
    rec=idx[f'{c}_{a}_{d}_{i:02}']
    x,y,w,h=rec['rect'];px,py=rec['pivot']
    obj=(atlas[c] if c in atlas and a in listcuts(c) else original[c]).crop((x,y,x+w,y+h))
    if flip:obj=obj.transpose(Image.Transpose.FLIP_LEFT_RIGHT);px=w-px
    return obj.resize((round(w*m),round(h*m)),0),round(px*m),round((h-py)*m)
def put(board,x,y,c,a='Idle',d='SE',i=0,m=3,flip=False,lift=0,shadow=True):
    obj,px,py=get(c,a,d,i,m,flip)
    if shadow:
        g=ImageDraw.Draw(board,'RGBA')
        w=round((15 if c=='Feng' else 9 if c=='XiaoMan' else 12)*m)
        for f in (1,.8,.6):
            g.ellipse((x-w*f,y-4*m*f,x+w*f,y+4*m*f),fill=(12,12,24,70))
    board.paste(obj,(round(x-px),round(y-py-lift)),obj)
@lru_cache(maxsize=8)
def bg(name):return Image.open(scenery/(name+'.png')).convert('RGB')
from common import listcuts as first
before=json.loads((u/'ArtHandoff/QiduActors.json').read_text(encoding='utf-8'))
original={v['id']:Image.open(u/('Assets/Resources/QiduActors/'+v['id']+'.png')).convert('RGBA') for v in before['actors']}
idx.update({f['name']:f for v in before['actors'] for f in v['frames']})
def timings(c,a):
    return listcuts(c)[a] if c in atlas and a in listcuts(c) else first(c)[a]
