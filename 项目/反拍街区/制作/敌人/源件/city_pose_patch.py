"""Offline retake. Preserve all current rectangles, GUIDs, pivots and keyframes."""
from city_export import *
from collections import defaultdict
def patch(stage,game):
    root=game/'Assets/Resources/Backbeat/Enemies/Art'
    stage.mkdir(exist_ok=True)
    loadtimes(json.loads((basepath/'timing.json').read_text(encoding='utf8')))
    m=json.loads((basepath/'city_manifest.json').read_text(encoding='utf8'))
    sps={c['name']:(c,s) for s in m['sheets']for c in s['sprites']}
    tracks={c['name']:c for c in m['clips']}
    fresh={};changed={};pages={}
    for name,(_,_,keys) in poses(ZE).items():
        for k in tracks['Zero_'+name]['keys']:
            p=keys[k['tick']]
            orig=k['sprite']
            svgdata=svg(paint(ZE,p),600,540,300,400).encode()
            assert orig not in fresh or fresh[orig]==svgdata,(name,k)
            fresh[orig]=svgdata
    assert len(fresh)==291
    with zipfile.ZipFile(basepath/'公测分层.svg.zip') as source,zipfile.ZipFile(stage/'公测分层.svg.zip','w',zipfile.ZIP_DEFLATED)as pack:
        for f in source.namelist():
            data=source.read(f)
            name=Path(f).stem
            if name in fresh and fresh[name]!=data:
                assert 'ZeroRushActive' in name or 'SecondZeroRushWindup' in name,name
                data=fresh[name]
                c,page=sps[name];file=page['name']
                if file not in pages:pages[file]=Image.open(root/file).convert('RGBA')
                png=resvg_py.svg_to_bytes(svg_string=data.decode(),zoom=zoom,skip_system_fonts=True)
                a=round(300*zoom)-c['px'];b=round(400*zoom)-c['h']+c['py']
                image=Image.open(io.BytesIO(png))
                l,t,r,bot=image.getbbox()
                assert min(l-a,t-b,a+c['w']-r,b+c['h']-bot)>=3,name
                tile=image.crop((a,b,a+c['w'],b+c['h']))
                pages[file].paste(tile,(c['x'],page['height']-c['y']-c['h']))
                changed[name]=file
            pack.writestr(f,data)
    for n,pic in pages.items():pic.save(stage/n,compress_level=4)
    print(len(changed),changed)
    (stage/'改绘.tsv').write_text('sprite\tpage\n'+''.join(n+'\t'+f+'\n' for n,f in changed.items()),encoding='utf8')
if __name__=='__main__':patch(*map(Path,sys.argv[1:3]))

