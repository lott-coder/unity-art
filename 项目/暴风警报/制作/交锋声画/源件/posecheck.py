"""Only for evaluating the effect on read-only snapshots of the actual character art.
Run in a separate temp folder with copies of character and scenery source, never from the character's own folder."""
from pathlib import Path
import os,sys
import numpy as np
from PIL import Image
import json
D=Path(sys.argv[1]).resolve();role=sys.argv[2]
assert role in ('lan','yue')
path=D/role;os.chdir(path);sys.path.insert(0,str(path))
dest=D/'reel';dest.mkdir(exist_ok=True)
W=1344;H=1008
def adapt(src,changes):
 # Enable off-screen alpha for artist's existing pose viewer. Only local scratch working copies.
 file=path/(src+'.py')
 old=file.read_text('utf8')
 for a,b in changes:old=old.replace(a,b)
 file.write_text(old,'utf8')
if role=='lan':
 adapt('studio',[("g.simple_framebuffer(size)","g.simple_framebuffer(size,components=4)"),("Image.frombytes('RGB',size,fb.read())","Image.frombytes('RGBA',size,fb.read(components=4))")])
 import bake as a
 a.poses();a.effect();renderer=a.Viewer(a.packed())
 def read(q):return renderer.draw(q,window=(330,950,3200,2400),width=W,bg=(0,0,0,0),edge=2.25)
 for key in ['MP','HP','FH']:
  p=a.clips[key][a.hits[key][0]];g,r=p['Grip']
  print(key,'tsuba',np.round(g+r@a.v(55,0,0)),'end',np.round(g+r@a.v(1075,18,0)))
 keys={'MP':26,'HP':38,'FH':32,'Guard':12,'HitHeavy':23,'Idle':26,'Charge':37,'Full':12}
else:
 adapt('Yue',[("ctx.simple_framebuffer((w1,h1))","ctx.simple_framebuffer((w1,h1),components=4)"),("tar.clear(.87,.86,.83)","tar.clear(0,0,0,0)"),("Image.frombytes('RGB',(w1,h1),tar.read())","Image.frombytes('RGBA',(w1,h1),tar.read(components=4))")])
 import Motion as a
 a.base();a.attacks();a.model();a.mesh();a.init()
 def read(q):return a.shot(q,W,H,33,95,240,aa=1.5)
 for key in ['QH','Follow','HP']:
  n,active,tip,power=a.events[key]
  print(key,'tip',a.clips[key][n][tip][:3,3],n)
 keys={'QH':35,'Follow':31,'HitHeavy':24,'Guard':12,'Idle':26}
print([(k,len(seq)) for k,seq in a.clips.items()][:24],flush=True)
for key,end in keys.items():
 for idx,q in enumerate(a.clips[key][:end]):
  target=dest/f'{role}_{key}_{idx:02d}.png'
  if not target.exists():
   im=read(q);box=im.getbbox();im.crop(box).save(target,compress_level=1)
   target.with_suffix('.json').write_text(json.dumps(box))
