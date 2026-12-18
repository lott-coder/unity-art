"""Frame-for-frame comparison of the staged 2021.3 body recording."""
from pathlib import Path
import csv,hashlib,json,sys,shutil
from PIL import Image
from collections import defaultdict
t,o,g=map(Path,sys.argv[1:]); masks={}; pairs={}
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest().upper()
def read(name):
    rows=defaultdict(list)
    for r in csv.DictReader((t/name/'drive.tsv').open(encoding='utf-8-sig'),delimiter='\t'):
        assert len(rows[r['test']])==int(r['tick'])
        rows[r['test']].append(r)
    return rows
def load_masks():
    data=json.loads((t/'wall_manifest.json').read_text(encoding='utf-8-sig'))
    for page in data['sheets']:
        if 'Anchor_' not in page['name']:continue
        file=(t/'Art' if page['name'].startswith('Wall') else g/'Assets/Resources/Backbeat/Enemies/Art')/page['name']
        im=Image.open(file)
        for s in page['sprites']:
            x=s['x'];y=im.height-s['y']-s['h']
            z=im.crop((x,y,x+s['w'],y+s['h'])).getbbox()
            masks[s['name']]=((s['px']-z[0])*72/page['ppu'],(z[2]-s['px'])*72/page['ppu'])
def space(row):
    x=640+(float(row['x'])-64)*72
    a,b=masks[row['sprite']]
    if row['face']=='-1':a,b=b,a
    return round(min(x-a,1280-x-b),3)
def run():
    old=read('Before');new=read('After');load_masks()
    assert new.keys()==old.keys()
    summary=['test\tface\tcontact\tx\toldFlungMargin\tnewFlungMargin\tnewCollisionMargin\treturnX6\tframeCount']
    frames=['test\ttick\tkey\tbefore\tafter\tbeforeMargin\tafterMargin']
    clean=0
    for test,after in new.items():
        before=old[test];assert len(before)==len(after)
        contacts=[i for i,r in enumerate(after) if 'Collision'in r['event']]
        assert len(contacts)==1,(test,contacts)
        hit=contacts[0];dir=1 if test.endswith('Right')else -1
        assert abs(float(after[hit]['x'])-64-dir*7.71)<.001
        assert dir*(float(after[hit+6]['x'])-float(after[hit]['x']))<0
        assert after[hit]['key']=='Collision' and after[hit-1]['key']=='Flung'
        for x,y in zip(before,after):
            assert all(x[k]==y[k] for k in x.keys() if k not in ('sprite','shot')),(x,y)
            if x['key']=='Flung':
                assert x['sprite'].replace('_City_','_Wall_')==y['sprite']
                assert space(y)>=2.8,(test,y['tick'],space(y))
            else:
                assert x['sprite']==y['sprite']
                assert sha(t/'Before'/x['shot'])==sha(t/'After'/y['shot']), (test,y['tick'])
                clean+=1
            frames.append('\t'.join(map(str,[test,y['tick'],y['key'],x['sprite'],y['sprite'],space(x),space(y)])))
        a=min(space(x)for x in before if x['key']=='Flung')
        b=min(space(x)for x in after if x['key']=='Flung')
        c=min(space(x)for x in after if x['key']=='Collision')
        summary.append('\t'.join(map(str,[test,after[hit]['face'],hit,after[hit]['x'],a,b,c,after[hit+6]['x'],len(after)])))
    (o/'边距.tsv').write_text('\n'.join(summary),encoding='utf8')
    (o/'画面逐帧.tsv').write_text('\n'.join(frames),encoding='utf8')
    for name in ('Before','After'):
        shutil.copyfile(t/name/'drive.tsv',o/(name+'.tsv'))
    print('\n'.join(summary));print('unchanged',clean)
if __name__=='__main__':run()
