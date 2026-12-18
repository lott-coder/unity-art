"""Verify local handoff links, publication hashes, latest available PlayMode *event* evidence."""
from deploy import *
from probe import write,jsonout
from audit import receipts
from xml.etree import ElementTree as ET
def evidence():
    cases=[]
    for f in sorted((project/'Logs/BackbeatPublicCombat').glob('*/results.xml'),key=lambda p:p.stat().st_mtime):
        sha=digest(f)
        for i,line in enumerate(f.read_text('utf-8').splitlines(),1):
            if '<test-case ' in line and ('PublicCombatTests.' in line or 'WarningEndsOnInterruptAndKeepsMusic' in line):
                name=re.search(r' name="([^"]+)"',line)[1]
                cases.append(dict(path=str(f.relative_to(project)),line=i,sha256=sha,name=name,result=re.search(r' result="([^"]+)"',line)[1]))
    if cases:
        write('程序事件摘记',cases)
        latest={r['name']:r['result'] for r in cases}
        print('latest event rows',len(latest),'not passed',[k for k,v in latest.items() if v!='Passed'])
def auditlinks():
    root=HOME.parents[4]
    paths=[HOME/'README.md',HOME/'接入.md',HOME.parent/'README.md',HOME.parent/'接入.md',
           root/'spec/反拍街区/声音.md',root/'change/反拍街区/声音/2026-12-17-全城开麦.md',root/'knowledge/反拍街区/正拍与危险.md']
    count=0
    for p in paths:
        for t in re.findall(r'\]\(([^)]+)\)',p.read_text('utf-8')):
            if '://' in t:continue
            u,_,anchor=t.partition('#')
            item=(p.parent/u).resolve()
            assert item.exists(),(p,item)
            if anchor:assert anchor in item.read_text('utf8'),anchor
            count+=1
    print('checked links',count)
    items=readcsv(HOME/'发布回读.csv')
    assert new==items.keys()
    for k,item in items.items():
        p=base/(k+'.wav');m=p.with_suffix('.wav.meta')
        assert digest(p)==digest(OUT/p.name)==item['SHA256'] and digest(m)==item['metaSHA256']
    logs=readcsv(HOME/'导入凭据.csv')
    assert new==logs.keys()
    for p in set(item['path'] for item in logs.values()):
        source=project/p;sha=digest(source);text=source.read_text('utf8',errors='replace').splitlines()
        for k,row in logs.items():
            if row['path']!=p:continue
            line=text[int(row['line'])-1]
            assert row['sha256']==sha and row['artifact'] in line and row['guid']==uid(k) and row['guid'] in line
    print('artifact IDs verified',len(logs))
if __name__=='__main__':
    check();evidence();receipts();auditlinks()
