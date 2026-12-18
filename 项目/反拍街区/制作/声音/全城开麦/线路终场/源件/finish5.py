from check5 import *
def verify():
    audit()
    receipts()
    refs=csvrows(HERE/'导入凭据.csv')
    published=csvrows(HERE/'工程回读.csv')
    assert keys==set(refs)==set(published)
    assert len(list(base.glob('*.wav')))==269
    for k in keys:
        p=base/(k+'.wav')
        assert digest(p)==digest(W5/p.name)==published[k]['SHA256']
        assert digest(p.with_suffix('.wav.meta'))==published[k]['metaSHA256']
        assert uid(k)==refs[k]['guid']==published[k]['guid']
    for path in set(r['path'] for r in refs.values()):
        log=root/path;lines=log.read_text('utf8',errors='replace').splitlines();sha=digest(log)
        for key,r in refs.items():
            if r['path']!=path:continue
            line=lines[int(r['line'])-1]
            assert sha==r['sha256'] and r['artifact'] in line and r['guid'] in line and key+'.wav' in line
    cases=list(csv.DictReader((HERE/'程序事件摘记.csv').open(encoding='utf-8-sig')))
    results=[r for r in cases if 'PlayMode-mtlebkkx' in r['file']]
    assert len(results)==23 and all(r['result']=='Passed' for r in results)
    work=HERE.parents[5]
    pages=[HERE/'README.md',HERE/'接入.md',work/'change/反拍街区/声音/2026-12-17-线路终场.md',
       work/'knowledge/反拍街区/线路终场换声.md',work/'spec/反拍街区/声音.md',
       HERE.parent/'README.md',HERE.parent/'接入.md',HERE.parents[1]/'README.md',HERE.parents[1]/'接入.md']
    count=0
    for p in pages:
        for t in re.findall(r'\]\(([^)]+)\)',p.read_text('utf8')):
            if '://' in t:continue
            f,_,id=t.partition('#');item=(p.parent/f).resolve()
            assert item.exists(),(p,item)
            if id:assert id in item.read_text('utf8')
            count+=1
    print('verified',len(keys),'artifact receipts,',len(results),'gate cases,',count,'local links')
if __name__=='__main__':verify()
