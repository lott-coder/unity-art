"""Deploy the new WAVs with stable GUIDs. No writes outside the resources audio directory and this art bank."""
from stunt import *
from listen import tp,signalmargin
from refday import stats
import re,shutil,mido
def rows(p):
    with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def index(p):return {r['key']:r for r in rows(p)}
def csvout(k,items):
    with (DAY/(k+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(items[0]));w.writeheader();w.writerows(items)
def doc(k,items):(DAY/(k+'.json')).write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf8')
def config(nm):return json.loads((cfg/('tb'+nm+'.json')).read_text('utf-8-sig'))
def maps(nm):return {row['id']:row for row in config(nm)}
def registry():
    desc={}
    for x in ('stunt','places','hazards'):
        entries=json.loads((DAY/'源件'/(x+'.json')).read_text('utf8'))
        assert not set(desc)&set(entries)
        desc.update(entries)
    for j,k in enumerate(list(tunes)[:9]):
        for v,l in enumerate(layers):desc[k+l]=['配乐',names[j]+(' · 底轨',' · 升温',' · 满层')[v]]
    desc['DayFM']=['配乐','白昼地图'];desc['SunLive']=['配乐','日轮散开 · 阳光复归']
    assert set(desc)=={p.stem for p in A.glob('*.wav')},set(desc)^{p.stem for p in A.glob('*.wav')}
    return desc
def settings(k):
    s=meta(k)
    if k in music:s=s.replace('loadType: 0','loadType: 1').replace('compressionFormat: 0','compressionFormat: 1').replace('quality: 1','quality: 0.92')
    return s
baseline=[DAY.parent/p for p in ['二版/总库校验.csv','全城开麦/发布回读.csv','全城开麦/线路终场/工程回读.csv','全城开麦/零号天井/工程回读.csv']]
def audit():
    assert AUDIOS.resolve()==AUDIOS and '2021.3.53f1' in (ROOTGAME/'ProjectSettings/ProjectVersion.txt').read_text()
    previous={k:v for p in baseline for k,v in index(p).items()}
    assert len(previous)==290
    for k,row in previous.items():
        p=AUDIOS/(k+'.wav')
        assert digest(p)==row['SHA256'] and digest(p.with_suffix('.wav.meta'))==row['metaSHA256'],k
    print('previous intact',len(previous),flush=True)
    desc=registry();guids={uid(k) for k in desc}
    assert len(guids)==len(desc)
    assert len({k.casefold() for k in [*previous,*desc]})==290+len(desc)
    for p in (ROOTGAME/'Assets').rglob('*.meta'):
        with p.open('rb') as f:head=f.read(160)
        m=re.search(rb'guid: ([0-9a-f]{32})',head)
        if m and m[1].decode() in guids:assert p.parent==AUDIOS and p.name[:-9] in desc,p
    return desc
def install():
    desc=audit();plan=[]
    prior=index(DAY/'工程回读.csv') if (DAY/'工程回读.csv').exists() else {}
    for k in sorted(desc):
        src=A/(k+'.wav');dst=AUDIOS/src.name;m=dst.with_suffix('.wav.meta')
        if m.is_file():assert m.read_text('utf8').strip()==settings(k).strip(),k
        else:assert not dst.exists(),k
        if dst.exists():assert digest(dst) in {prior.get(k,{}).get('SHA256'),digest(src)},k
        info=sf.info(src);assert info.samplerate==R and info.channels==2 and info.subtype=='PCM_16'
        plan.append((k,src,dst,m))
    result=[]
    for k,src,dst,m in plan:
        if not m.exists():
            with m.open('x',encoding='utf8') as f:f.write(settings(k))
        if not dst.exists() or digest(src)!=digest(dst):shutil.copyfile(src,dst)
        assert digest(src)==digest(dst)
        info=sf.info(dst)
        result.append(dict(key=k,group=desc[k][0],name=desc[k][1],guid=uid(k),seconds=info.duration,frames=info.frames,bytes=dst.stat().st_size,SHA256=digest(dst),metaSHA256=digest(m)))
    assert len(set(v['SHA256'] for v in result))==len(desc)
    csvout('工程回读',result)
    print('installed',len(result),sum(r['bytes'] for r in result),'current',len(list(AUDIOS.glob('*.wav'))))
def along(g,d,t=0):
    return sum(sf.read(A/(g+post+'.wav'),start=n(t),frames=n(d))[0] for post in layers)*.54
def peak(x):
    return max(tp(x[max(0,i-64):i+R*4+64]) for i in range(0,len(x),R*4))
def quality(sound=True):
    data=[];joins=[];comp={};joined=[]
    for k in (music if sound else sorted(set(registry())-set(music))):
        p=A/(k+'.wav');x=sf.read(p)[0]
        assert np.isfinite(x).all()
        pk=peak(x)
        assert pk<-1 and pk>-35,k
        data.append(dict(key=k,peak=round(pk,4),mono=round(dB(rms(x.mean(1))/rms(x)),4)))
        if sound:
            assert abs(mido.MidiFile(M/(k+'.mid')).length-len(x)/R)<.003
            if k!='SunLive':
                a=np.concatenate([x[-4800:],x[:4800]])
                delta=abs(x[-1]-x[0]).max();ref=np.quantile(abs(np.diff(a,axis=0)),.999)
                joins.append(dict(key=k,frames=len(x),join=delta,P999=ref,ratio=delta/ref))
        print(k,pk,flush=True)
    if sound:
        for k in list(tunes)[:9]:
            assert len(set(i['frames'] for i in joins if i['key'].startswith(k)))==1
            comp[k]=stats(along(k,1438808/R))
            a=sum(np.concatenate((x[-n(1.25):],x[:n(1.25)])) for l in layers for x in [sf.read(A/(k+l+'.wav'))[0]])*.54
            joined.append(a*env(ts(2.5),.03,.078)[:,None])
        save(P/'九处接缝.wav',np.concatenate(joined))
        csvout('接缝',joins);doc('同窗对照',comp)
    csvout('音乐测量' if sound else '短声测量',data)
    print('highest TP',max(i['peak'] for i in data),'min mono',min(i['mono'] for i in data),'max join',max([i['ratio'] for i in joins] or [0]))
if __name__=='__main__':
    for cmd in sys.argv[1:]:{'install':install,'audit':audit,'music':quality,'sfx':lambda:quality(False)}[cmd]()

