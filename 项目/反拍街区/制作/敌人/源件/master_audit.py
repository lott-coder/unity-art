"""Only inspect authored pages with their original alpha. Usage: master_audit.py project output."""
from pathlib import Path
import sys,json,csv,hashlib,zipfile,xml.etree.ElementTree as ET
from collections import Counter
from PIL import Image
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest().upper()
def run(root,dst):
    src=Path(__file__).parent
    data=json.loads((src/'master_manifest.json').read_text(encoding='utf8'))
    e=root/'Assets/Resources/Backbeat/Enemies'
    old={n:h for h,n in [line.split(None,1)for line in (dst.parent/'锚王贴墙/完整SHA256.txt').read_text(encoding='utf-8-sig').splitlines()]}
    actual={p.relative_to(e).as_posix():sha(p) for p in e.rglob('*') if p.is_file()}
    assert len(old)==1334 and all(actual[n]==h for n,h in old.items())
    diff={n:h for n,h in actual.items() if n not in old}
    expected=set(); actors=set(); index={}; stats=Counter()
    for clip in data['clips']:
        if not clip.get('update'):continue
        expected.add('Motion/'+clip['name']+'.anim')
        actors.add(clip['role'])
        stats['new clips']+=1;stats['new ticks']+=clip['length'];stats['art keys']+=len(clip['keys'])
        for x in clip['keys']:index.setdefault(x['sprite'],set()).add(clip['name'].split('_',1)[1])
    for actor in actors:expected.add(actor+'.prefab')
    assert len(actors)==6
    rows=[['sprite','uses','leftPx','rightPx','belowPx','clearanceAt039','clearanceAt085']]
    with zipfile.ZipFile(src/'母带分层.svg.zip')as z:
        assert len(z.namelist())==len(index)
        for item in z.namelist():assert ET.fromstring(z.read(item)).tag.endswith('svg')
    for sheet in data['sheets']:
        if not sheet['name'].startswith('Master_'):continue
        n='Art/'+sheet['name'];expected.add(n)
        stats['new pages']+=1;stats['png']+=(e/n).stat().st_size
        im=Image.open(e/n)
        stats['rgba']+=im.width*im.height*4
        assert im.size==(sheet['width'],sheet['height']) and max(im.size)<=2048
        f=72/sheet['ppu']
        for x in sheet['sprites']:
            t=im.height-x['h']-x['y']
            ix=x['name']
            a,b,c,d=im.crop((x['x'],t,x['x']+x['w'],t+x['h'])).getbbox()
            assert a>=3 and b>=3 and c<=x['w']-3 and d<=x['h']-3
            lx=(x['px']-a)*f;rx=(c-x['px'])*f;dy=(x['py']-x['h']+d)*f
            assert dy<4.5,(ix,dy)
            rows.append([ix,','.join(sorted(index[ix]))]+[round(z,3)for z in (lx,rx,dy,84.88-lx,118-lx)])
    stats['art']=len(index)
    assert len(rows)==1+len(index)
    assert set(diff)==expected|{n+'.meta'for n in expected}
    for name,base in [('新增',diff),('完整',actual)]:
        (dst/(name+'SHA256.txt')).write_text(''.join(base[k]+'  '+k+'\n'for k in sorted(base)),encoding='utf8')
    with (dst/'画幅.tsv').open('w',encoding='utf8',newline='')as f:csv.writer(f,delimiter='\t').writerows(rows)
    for k in sorted(actors):
        r=[x for x in rows if x[0].startswith(k+'_')]
        fly=[max(x[2:4])for x in r if 'Flung' in x[1]]
        print(k,len(r),'rear',max(x[2] for x in r),'both fly',max(fly),'bottom',max(x[4] for x in r))
    print(len(actual),'files, +',len(diff),dict(stats))
    print('total',len(data['clips']),len(data['sheets']),sum(len(x['sprites']) for x in data['sheets']),sum(x['length']for x in data['clips']),sum(x['width']*x['height']*4 for x in data['sheets']))
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
