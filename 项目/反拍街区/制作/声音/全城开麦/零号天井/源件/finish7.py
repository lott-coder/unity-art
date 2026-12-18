"""Read-only check of Unity's audio folder, linked records, import artifacts and test receipts."""
from cues7 import *
def verify():
    audit()
    status()
    receipts()
    refs=csvrows(D7/'导入凭据.csv')
    published=csvrows(D7/'工程回读.csv')
    assert keys==set(refs)==set(published)
    all_files=list(base.glob('*.wav'))
    assert len(all_files)==290 and sum(p.stat().st_size for p in all_files)==802431444
    assert len({re.search('guid: (.+)',p.with_suffix('.wav.meta').read_text('utf8'))[1] for p in all_files})==290
    assert len([p for p in all_files if 'compressionFormat: 1' in p.with_suffix('.wav.meta').read_text('utf8')])==40
    for k in keys:
        p=base/(k+'.wav')
        assert digest(p)==digest(W7/p.name)==published[k]['SHA256']
        assert digest(p.with_suffix('.wav.meta'))==published[k]['metaSHA256']
        assert uid(k)==refs[k]['guid']==published[k]['guid']
    for path in set(r['path'] for r in refs.values()):
        log=root/path;lines=log.read_text('utf8',errors='replace').splitlines();sha=digest(log)
        for key,r in refs.items():
            if r['path']!=path:continue
            line=lines[int(r['line'])-1]
            assert sha==r['sha256'] and r['artifact'] in line and r['guid'] in line and key+'.wav' in line
    cases=list(csv.DictReader((D7/'程序事件摘记.csv').open(encoding='utf-8-sig')))
    finale=[c for c in cases if 'PlayMode-lbx5rkr_' in c['file']]
    assert len(finale)==7 and all(c['result']=='Passed' for c in finale)
    xml=(root/finale[0]['file']).read_text('utf8').splitlines()
    for num,evade,hp in [(23,'False',140),(28,'True',190)]:
        assert f'Zero pair, evade={evade}: Warn/Fire 825/897, 925/973, HP {hp}' in xml[num-1]
    for code,loghash in [('lbx5rkr_','0BC0337B1B8CAF61CC63CC2B4B99F012B29ADEBA9E35E11190AF08707D786AB7'),('z7s0n25g','E41CE045EBB5E1E29B1D1D5E72E5DF6D9663D949A634D04C79AF6D1A26AA288B')]:
        p=root/('Logs/BackbeatZeroFinale/PlayMode-'+code+'/Editor.log')
        assert digest(p).upper()==loghash and str(root)+'_clone_0' in p.read_text('utf8',errors='replace').splitlines()[30]
    for row in cases:
        path=root/row['file'];assert digest(path)==row['SHA256']
        line=path.read_text('utf8',errors='replace').splitlines()[int(row['line'])-1]
        assert row['name'] in line and row['result'] in line
    for row in csv.DictReader((D7/'接入截面.csv').open(encoding='utf-8-sig')):
        path=root/row['path']
        assert digest(path)==row['SHA256'] and row['excerpt'] in path.read_text('utf-8-sig').splitlines()[int(row['line'])-1]
    work=D7.parents[5]
    pages=[D7/'README.md',D7/'接入.md',work/'change/反拍街区/声音/2026-12-24-零号天井.md',
       work/'knowledge/反拍街区/零号天井换形.md',work/'spec/反拍街区/声音.md',
       D7.parent/'README.md',D7.parent/'接入.md',D7.parents[1]/'README.md',D7.parents[1]/'接入.md']
    count=0
    for p in pages:
        for t in re.findall(r'\]\(([^)]+)\)',p.read_text('utf8')):
            if '://' in t:continue
            f,_,anchor=t.partition('#');item=(p.parent/f).resolve()
            assert item.exists(),(p,item)
            if anchor:assert anchor in item.read_text('utf8')
            count+=1
    version=json.loads((D7/'版本.json').read_text('utf8'))
    for p,v in version.items():assert digest(Path(p))==v['SHA256'],p
    play=json.loads((P7/'播放核查.json').read_text('utf8'))
    assert len(play['decode'])==50 and len(play['moves'])==15
    print('verified',len(keys),'Unity imports,',len(cases),'matching tests,',count,'links,',len(version),'source/preview hashes')
if __name__=='__main__':verify()
