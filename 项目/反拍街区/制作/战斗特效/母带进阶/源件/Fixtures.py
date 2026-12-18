import sys,json,re,shutil
from pathlib import Path
import Master as m
folder=Path(__file__).resolve().parent
tmp=Path(sys.argv[1]);project=Path(sys.argv[2])
cfg=project/'Assets/Resources/Backbeat/Config'
def read(k):return json.loads((cfg/(k+'.json')).read_text(encoding='utf-8-sig'))
threats=read('tbhazard')[-10:]
data={a['id']:a for a in read('tbaction')}
stamps=[]
for a in threats:
    assert m.hazard[a['id']][2:4]==(a['windup'],a['active'])
    stamps.append([a['id'],a['enemy'],a['windup'],a['active'],a['width']])
moves=[]
for k in m.impact:
    a=data[k.removesuffix('Perfect')]
    moves.append([k,a['length'],a['strike']])
for k,(duration,hits) in m.finalscore.items():
    for i,h in enumerate(hits):
        a=data[k+str(i+1)];assert (duration,h)==(a['length'],a['strike'])
    moves.append([k+'Final',duration]+hits)
vl=(project/'Assets/Backbeat/Adventure/Records/Vinyl.cs').read_text()
names=re.findall(r'\b(\w+) = 1L? << \d+',vl)
assert len(names)==43 and names[31:]==m.vinyls
for filename,rows in [('takes',stamps),('moves',moves),('vinyl',[[n if j<9 else 'Proc'+n] for j,n in enumerate(names)])]:
    f=folder/(filename+'.tsv')
    f.write_text(''.join('\t'.join(map(str,r))+'\n' for r in rows),encoding='utf8')
    shutil.copyfile(f,tmp/f.name)
print('table crosscheck ok',len(stamps),len(moves),len(names))
