"""Publish the second issue only. Preserve all existing GUIDs and reject unrelated edits."""
from second import *
import csv,re,shutil
def rows():
    with (V2.parent/'音频校验.csv').open('r',encoding='utf-8-sig') as f:return {r['key']:r for r in csv.DictReader(f)}
def install(base):
    assert base.resolve()==Path('D:/やりたい放題/2D肉鸽').resolve() and '2021.3.53f1' in (base/'ProjectSettings/ProjectVersion.txt').read_text()
    folder=base/PREFIX
    earlier=rows()
    receipts=V2/'发布回读.csv'
    approved={r['key']:r['SHA256'] for r in csv.DictReader(receipts.open('r',encoding='utf-8-sig'))} if receipts.exists() else {}
    spec=(V2/'接入.md').read_text('utf8')
    todo=[]
    for p in sorted(OUT.glob('*.wav')):
        k=p.stem
        assert re.search('(?<![A-Za-z])'+k+'(?![A-Za-z])',spec),k
        dst=folder/p.name;m=folder/(p.name+'.meta')
        assert k not in LOOPS
        if m.is_file():assert 'guid: '+uid(k) in m.read_text('utf8'),k
        else:assert not dst.exists() and k not in earlier
        if dst.exists():assert digest(dst) in {approved.get(k),digest(p),earlier.get(k,{}).get('SHA256')},k
        if k in earlier:assert earlier[k]['GUID']==uid(k) and earlier[k]['metaSHA256']==digest(m)
        todo.append((p,k,dst,m))
    check=[]
    for p,k,dst,m in todo:
        if not m.exists():
            with m.open('x',encoding='utf8') as f:f.write(meta(k))
        if not dst.exists() or digest(dst)!=digest(p):shutil.copyfile(p,dst)
        assert digest(dst)==digest(p)
        check.append(dict(key=k,action='修订' if k in earlier else '新增',GUID=uid(k),SHA256=digest(dst),seconds=sf.info(dst).frames/R))
    with receipts.open('w',encoding='utf-8-sig',newline='') as f:
        c=csv.DictWriter(f,fieldnames=list(check[0]));c.writeheader();c.writerows(check)
    print('Updated',len(check),'total',len(list(folder.glob('*.wav'))))
if __name__=='__main__':install(Path(sys.argv[1]))
