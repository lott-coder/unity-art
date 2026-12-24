"""Station • print master. Coordinates in poster pixels, positive Y down."""
from pathlib import Path
from math import *
import random,io,json,os,sys
import resvg_py
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from functools import lru_cache
here=Path(__file__).resolve().parent
os.chdir(here)
preview=here.parent/'预览'/'倒影'; checks=here.parent/'核验'/'倒影'
src=here/'印版'; src.mkdir(exist_ok=True)
cache=Path(os.getenv('TEMP'))/'cy-pause-art-1224'/'render'; cache.mkdir(parents=True,exist_ok=True)
game=Path('D:/やりたい放題/开放都市/Assets/Game/Content/Menu')
I='#161339'; B='#373899'; V='#666bd9'; R='#ff481d'; T='#ff7556'; Y='#ffbc93'; W='#fffdf7'; M='#b5ceff'; D='#201953'; P='#f64065'
def path(d,c=I,a=''):return f'<path fill="{c}" d="{d}" {a}/>'
def line(d,c=I,w=2,a=''):return path(d,'none',f'stroke="{c}" stroke-width="{w}" '+a)
def box(x,y,w,h,c=I,r=0,a=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {a}/>'
def disk(x,y,r,c=W,a=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {a}/>'
def group(s,tr='',a=''):return f'<g transform="{tr}" {a}>{s}</g>'
def at(s,x=0,y=0,r=0,k=1,j=None):return group(s,f'translate({x} {y}) rotate({r}) scale({k} {k if j==None else j})')
def svg(w,h,b,x=0,y=0):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{x} {y} {w} {h}">{b}</svg>'
def render(s,k=1): return Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s,zoom=k,skip_system_fonts=True))).convert('RGBA')
@lru_cache(None)
def font(weight):
 f=TTFont('NotoSansSC.ttf'); return f.getGlyphSet(location={'wght':weight}), f.getBestCmap(), f['head'].unitsPerEm
@lru_cache(None)
def letter(c,weight):
 g,m,upm=font(weight); z=g[m[ord(c)]]; pen=SVGPathPen(g);z.draw(pen);return pen.getCommands(),z.width/upm
def typeart(s,x,y,size,c=I,weight=900,tilt=0,space=0,xs=1,anchor=0):
 # y is an optical centre
 parts=''; a=0
 for ch in s:
  d,b=letter(ch,weight)
  if d:parts+=at(path(d,c),round(a,3),0,0,size/1000,-size/1000)
  a+=b*size+space
 return group(parts,f'translate({x-(a-space)*xs*anchor} {y+size*.37}) scale({xs} 1) skewX({tilt})')
def dots(id,r=1.4,g=6,c=I):
 return f'<defs><pattern id="{id}" width="{g}" height="{g}" patternUnits="userSpaceOnUse">'+disk(g/2,g/2,r,c)+'</pattern></defs>'
def grad(id,cols,x='0%',y='100%'):
 return f'<defs><linearGradient id="{id}" x2="{x}" y2="{y}">'+''.join(f'<stop offset="{k}%" stop-color="{c}"/>' for k,c in cols)+'</linearGradient></defs>'
parts={}
def art(id,w,h,body,x=0,y=0,zoom=1.5):
 s=svg(w,h,body,x,y); parts[id]=(w,h,x,y,s,zoom)
 f=src/(id+'.svg')
 if not f.exists() or f.read_text(encoding='utf8')!=s:
  f.write_text(s,encoding='utf8'); (cache/(id+'.png')).unlink(missing_ok=True)
 t=cache/(id+'.png')
 if not t.exists():render(s,zoom).save(t)
 return id
def paper():
 return dots('mesh',1.3,5,W)+path('M1 0H144L30 45H1Z','url(#mesh)')

