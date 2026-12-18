from PIL import Image,ImageDraw
from pathlib import Path
import sys,math
o=Path(sys.argv[1]);o.mkdir(parents=True,exist_ok=True)
w,h=1920,1080
im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im)
d.polygon([(0,0),(1920,0),(1920,1080),(0,1080)],fill='#13213b');d.ellipse((1080,45,1770,735),fill='#ffbe64',outline='#fff6df',width=12)
for i in range(12):
 x=i*181-80;d.polygon([(x,720),(x+95,600-i%3*45),(x+165,720)],fill='#253c55',outline='#4d7587',width=4)
d.polygon([(0,790),(1920,710),(1920,1080),(0,1080)],fill='#1f6474');
for i in range(8):d.line([(0,840+i*31),(1920,765+i*31)],fill='#56bdba',width=3)
im.save(o/'DawnHorizon.png')
for name,side in [('DawnCloudLeft',-1),('DawnCloudRight',1)]:
 im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im)
 if side<0:
  d.polygon([(0,0),(710,0),(620,120),(480,168),(620,210),(480,268),(0,345)],fill='#b9dcdd',outline='#fff6df',width=9)
  d.polygon([(0,415),(290,360),(510,405),(375,450),(0,530)],fill='#6aa8b3')
  for j in range(12):d.ellipse((j*44,45+j%3*36,j*44+18,63+j%3*36),fill='#f5fff0')
 else:
  d.polygon([(1920,1080),(1250,1080),(1330,948),(1510,900),(1370,858),(1510,795),(1920,720)],fill='#c8e3dd',outline='#fff6df',width=9)
  d.polygon([(1920,680),(1630,725),(1425,680),(1550,635),(1920,558)],fill='#77b4bb')
  for j in range(12):d.ellipse((1900-j*44,990-j%3*36,1918-j*44,1008-j%3*36),fill='#f5fff0')
 im.save(o/(name+'.png'))
