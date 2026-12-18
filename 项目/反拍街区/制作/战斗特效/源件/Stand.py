"""Art-direction only. Read the parallel work-in-progress art, never write to a sibling's folder."""
from pathlib import Path
import sys,shutil,hashlib,importlib
from PIL import Image
from io import BytesIO
import resvg_py
dest=Path(sys.argv[1]);dest.mkdir(exist_ok=True)
art=Path(__file__).resolve().parents[2]
used=[]
def profile(f):
    used.append(f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(art)}')
sys.path.insert(0,str(art/'主角/源件'))
import beats
for n,t in [('Break',12),('Jab',5),('Windmill',11),('Lift',9),('Slam',6),('Bounce',7),('Idle',0)]:
    im=beats.render(dict(beats.book[n][2])[t]); im.save(dest/(n+'.png'))
print(im.getbbox())
for f in ['主角/源件/beats.py','主角/源件/ink.py','敌人/源件/ink.py','敌人/源件/moves.py','横版场景/预览/0.png']:profile(art/f)
sys.path.pop(0);sys.modules.pop('ink')
sys.path.insert(0,str(art/'敌人/源件'))
import moves as m
for n,k,pose in [('Hurt','Skater','Hurt'),('Treble','Treble','WaveWindup'),('Drop','Drop','SecondTrackWindup')]:
    p=m.create(k)[pose][2]
    at=sorted(p)[1]
    svg=m.svg(m.ink(k,p[at]))
    im=Image.open(BytesIO(resvg_py.svg_to_bytes(svg_string=svg,skip_system_fonts=True)))
    im.save(dest/(n+'.png'));print(n,pose,at,im.getbbox())
shutil.copyfile(art/'横版场景/预览/0.png',dest/'Street.png')
(art/'战斗特效/预览/合景来源.sha256').write_text('\n'.join(used)+'\n',encoding='utf-8')
