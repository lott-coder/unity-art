from moves import *
from pathlib import Path
import resvg_py,sys
dst=Path(__file__).resolve().parents[1]/'预览'
def render(layers,name,w,h,zoom=1):
    (dst/name).write_bytes(resvg_py.svg_to_bytes(svg_string=svg(layers,w,h,0,0),zoom=zoom,skip_system_fonts=True))
def board(picks,name,cols=5,zoom=1,cell=(294,326)):
    w,h=cell
    rows=ceil(len(picks)/cols); result=f'<rect width="{w*cols}" height="{h*rows}" fill="#221d35"/>'
    for i,(k,a,frame) in enumerate(picks):
        fs=lib[k][a][2];p=fs[list(fs)[frame]];cx,cy=(i%cols+.5)*w,(i//cols+1)*h-32
        result+=f'<g transform="translate({cx} {cy})"><path d="M-140 0H140" stroke="#996070"/>{ink(k,p)}</g>'
    render(result,name,w*cols,h*rows,zoom)
lib={k:create(k) for k in roles}
if __name__=='__main__':
    for k in roles:print(k,len(lib[k]),sum(len(c[2]) for c in lib[k].values()))
    board([(k,a,f)for k,a,f in [(SK,'Walk',2),(SK,'RushWindup',-3),(SK,'RushActive',0),(SK,'Recovery',3),(BA,'Guard',-1),(BA,'HammerWindup',-3),(BA,'HammerActive',0),(BA,'Break',2),(TR,'WaveWindup',6),(TR,'WaveActive',0),(TR,'Jump',3),(TR,'Launch',4),(DJ,'TrackWindup',6),(DJ,'TrackActive',0),(DJ,'QuakeWindup',-4),(DJ,'QuakeActive',0),(DJ,'Feint',2),(DJ,'SecondTrackActive',0),(DJ,'SecondQuakeActive',0),(DJ,'Out',-1)]],'动作试排.png',4,.88,(408,326))
    board([(k,a,f) for k in roles for a,f in [('Idle',0),('Hurt',0),('Break',5),('Fall',-1),('Down',0),('Out',-1)]],'受击试排.png',6,.76,(410,326))

