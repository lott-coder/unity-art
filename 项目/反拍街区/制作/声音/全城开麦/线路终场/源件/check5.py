"""Offline pressure probes, timing and Unity asset readback. Does not touch scenes or player code."""
from foley5 import *
from publish import PREFIX,uid,digest,meta
from listen import tp,signalmargin
from preview5 import stats
from functools import lru_cache
import csv,json,shutil,re,mido
root=Path('D:/やりたい放題/2D肉鸽')
base=root/PREFIX
cfg=root/'Assets/Resources/Backbeat/Config'
def config(k):return json.loads((cfg/('tb'+k+'.json')).read_text('utf-8-sig'))
def csvrows(f):return {row['key']:row for row in csv.DictReader(f.open(encoding='utf-8-sig'))}
def write(name,items):
    with (HERE/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(items[0]));w.writeheader();w.writerows(items)
def report(name,items):(HERE/(name+'.json')).write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf8')
def old():
    previous=csvrows(HERE.parents[1]/'二版/总库校验.csv')
    first=csvrows(HERE.parent/'发布回读.csv')
    assert len(previous)==113 and len(first)==126
    return {**previous,**first}
keys=set(beds+['Sluice','Spire']+[k+s for k in scores for s in ('Intro','Phase','Gap','Break','Down','Hit')]+[p+k for k in ev for p in ('Warn','Fire')])
def settings(k):
    s=meta(k)
    if k in beds:s=s.replace('loadType: 0','loadType: 1').replace('compressionFormat: 0','compressionFormat: 1').replace('quality: 1','quality: 0.92')
    return s
def audit():
    assert len(keys)==30 and keys=={p.stem for p in W5.glob('*.wav')}
    assert base.resolve()==base and '2021.3.53f1' in (root/'ProjectSettings/ProjectVersion.txt').read_text()
    timing={r['id']:r for r in config('hazard')};table=[]
    for k,(w,a,_) in ev.items():
        row=timing[k]
        assert (row['windup'],row['active'])==(w,a) and row['enemy']==(10 if k.startswith('Surge') else 11)
        wd=sf.info(W5/('Warn'+k+'.wav')).frames/800;ad=sf.info(W5/('Fire'+k+'.wav')).frames/800
        assert 0<wd<w and 0<ad<a
        table.append(dict(key=k,windup=w,warningFrames=wd,active=a,releaseFrames=ad,recovery=row['recovery']))
    write('招式时序',table)
    rules={r['id']:r['value'] for r in config('mix')}
    for k in scores:assert sf.info(W5/(k+'Gap.wav')).frames < rules['GateFollow']*800
    early=np.ceil((8.1+rules['RollHalf'])*60/rules['RollSpeed'])
    assert sf.info(W5/'FireSurgeRoll.wav').frames<800*early
    script=(HERE/'接入.md').read_text('utf8')
    for k in keys:assert re.search('(?<![A-Za-z])'+k+'(?![A-Za-z])',script),k
    previous=old()
    assert not set(previous)&keys and len(set(k.casefold() for k in (set(previous)|keys)))==269
    for k,row in previous.items():
        p=base/(k+'.wav')
        assert digest(p)==row['SHA256'] and digest(p.with_suffix('.wav.meta'))==row['metaSHA256'],k
    print('previous intact',len(previous),flush=True)
def install():
    audit()
    prior=csvrows(HERE/'工程回读.csv') if (HERE/'工程回读.csv').exists() else {}
    plan=[]
    for k in sorted(keys):
        src=W5/(k+'.wav');dst=base/src.name;m=dst.with_suffix('.wav.meta')
        if m.is_file():assert m.read_text('utf8').strip()==settings(k).strip()
        else:assert not dst.exists(),k
        if dst.exists():assert digest(dst) in {prior.get(k,{}).get('SHA256'),digest(src)},k
        plan.append((k,src,dst,m))
    rows=[]
    for k,src,dst,m in plan:
        if not m.exists():
            with m.open('x',encoding='utf8') as f:f.write(settings(k))
        if not dst.exists() or digest(src)!=digest(dst):shutil.copyfile(src,dst)
        assert digest(src)==digest(dst)
        info=sf.info(dst)
        assert info.samplerate==48000 and info.channels==2 and info.subtype=='PCM_16'
        rows.append(dict(key=k,guid=uid(k),seconds=info.duration,frames=info.frames,bytes=dst.stat().st_size,SHA256=digest(dst),metaSHA256=digest(m)))
    assert len(set(v['SHA256'] for v in rows))==len(keys)
    write('工程回读',rows)
    print('installed',len(rows),'bytes',sum(r['bytes'] for r in rows),'current',len(list(base.glob('*.wav'))))
def mix(x,seq):
    for t,k,v in seq:put(x,t,small(k) if isinstance(k,str) else k,v)
    return x
@lru_cache(None)
def small(k):return read5(k)
def bed(group,d,s=0):
    return sum(sf.read(W5/(group+post+'.wav'),start=n(s),frames=n(d))[0] for post in layers)*.54
def pressure():
    rows=[]
    for i,k in enumerate(ev):
        g='Surge' if k.startswith('Surge') else 'Prism'
        warn=mix(blank(.343),[(.04,'Warn'+k,.7)])
        for j,(strike,v,ext) in enumerate([('Hammer',.67,['ProcAmplifier']),('DriveCharge',.67,['ProcOverload','ProcAmplifier']),('BatPerfect',.67,['ProcAmplifier']),('BatBeat',.58,['ProcAmplifier','ProcSustain','Launch']),('BatReturn',.58,['ProcReturnTicket','ProcLowCut','ProcAmplifier','Launch']),('BatO3',.58,[]),('DriveO3',.58,[]),('HammerArmor',.54,[])]):
            for pos in (0,19.7,58.68):
                music=bed(g,.343,pos+i*.79+j*.41)
                for delay in (-.013,0,.013,.049):
                    t=.04+delay
                    other=mix(music.copy(),[(t,strike,v),(t,'RankS',.42)]+[(t,e,.45 if e=='Launch' else .3) for e in ext])
                    x=warn+other
                    rows.append(dict(warn=k,hit=strike,delay=delay,offset=pos,peak=tp(x),**signalmargin(warn,other,.04)))
    write('同场压力',rows)
    for k in ev:
        sub=[r for r in rows if r['warn']==k];print(k,'peak',max(r['peak'] for r in sub),'min',min(r['mono_1.5_4k'] for r in sub))
    print('max',max(rows,key=lambda r:r['peak']),'min',min(rows,key=lambda r:r['mono_1.5_4k']),'over',sum(r['peak']>=0 for r in rows))
def quality():
    rows=[];comp={};seams=[]
    for k in sorted(keys):
        p=W5/(k+'.wav');x=sf.read(p)[0]
        assert np.isfinite(x).all() and digest(p)==digest(base/p.name)
        pk=max(tp(x[max(0,i-48):i+R*5+48]) for i in range(0,len(x),R*5))
        assert pk<-1
        rows.append(dict(key=k,peak=round(pk,4),mono=round(dB(rms(x.mean(1))/rms(x)),4)))
        if k in beds:
            assert abs(mido.MidiFile(S5/(k+'.mid')).length-len(x)/R)<.003
            a=np.concatenate([x[-4800:],x[:4800]])
            delta=abs(x[-1]-x[0]).max();ref=np.quantile(abs(np.diff(a,axis=0)),.999)
            seams.append(dict(key=k,frames=len(x),join=delta,P999=ref,ratio=delta/ref))
    for k in scores:
        assert len(set(i['frames'] for i in seams if i['key'].startswith(k)))==1
        comp[k]=stats(sf.read(W5/(k+'.wav'),frames=1438808)[0])
        comp[k+'All']=stats(bed(k,1438808/R))
    write('文件校验',rows);write('接缝',seams);report('本作对照',comp)
    print('max sample TP',max(i['peak'] for i in rows),'min mono',min(i['mono'] for i in rows),'worst seam',max(i['ratio'] for i in seams))
def receipts():
    logs={};v={}
    def record(p):
        if p.is_file():v[str(p)]={'SHA256':digest(p),'lines':len(p.read_text('utf8',errors='replace').splitlines())}
    for p in (HERE/'源件').glob('*'):record(p)
    for p in (HERE.parent/'源件').glob('*.py'):record(p)
    for p in (HERE.parents[1]/'源件').glob('*.py'):record(p)
    record(HERE.parents[1]/'二版/源件/second.py')
    for k in ['hazard','mix','rival','lineup','venue','tour']:record(cfg/('tb'+k+'.json'))
    for p in (root/'Assets/Backbeat/Battle').rglob('*.cs'):record(p)
    record(root/'Assets/Backbeat/Adventure/Encounter.cs')
    since=min(p.stat().st_mtime for p in (base/(k+'.wav') for k in keys))
    traces=[]
    for p in sorted((root/'Logs').rglob('*.*'),key=lambda p:p.stat().st_mtime):
        if not p.is_file() or p.stat().st_mtime<since:continue
        if p.name=='results.xml':
            for i,line in enumerate(p.read_text('utf8',errors='replace').splitlines(),1):
                if '<test-case ' in line and re.search('Surge|Prism|Sluice|Spire|RouteBoss|GateBossTests',line):
                    traces.append(dict(file=str(p.relative_to(root)),line=i,name=re.search(' name="([^"]+)"',line)[1],result=re.search(' result="([^"]+)"',line)[1],SHA256=digest(p)))
        if p.suffix!='.log':continue
        text=p.read_text('utf8',errors='replace')
        if PREFIX.as_posix()+'/' not in text:continue
        path=re.search(r'Successfully changed project path to: (.+)',text);h=digest(p)
        for i,line in enumerate(text.splitlines(),1):
            m=re.search(r"Start importing "+PREFIX.as_posix()+r"/(\w+)\.wav using Guid\((\w+)\).*artifact id: '(\w+)'",line)
            if not m:continue
            k,u,aid=m.groups()
            if k in keys and u==uid(k) and p.stat().st_mtime>=(base/(k+'.wav')).stat().st_mtime:
                logs[k]=dict(key=k,guid=u,artifact=aid,projectPath=path[1].strip() if path else '',path=str(p.relative_to(root)),line=i,sha256=h)
    if logs:write('导入凭据',list(logs.values()))
    if traces:write('程序事件摘记',traces)
    for p in HERE.glob('*.csv'):record(p)
    for p in HERE.glob('*.json'):
        if p.name!='版本.json':record(p)
    record(P5/'播放核查.json');record(HERE.parent/'源件/city.html')
    for p in HERE.glob('*.md'):record(p)
    report('版本',v)
    print('matched imports',len(logs),'cases',len(traces),'missing',sorted(keys-set(logs)))
if __name__=='__main__':
    for cmd in sys.argv[1:]:{'install':install,'qc':quality,'probe':pressure,'log':receipts,'audit':audit}[cmd]()

