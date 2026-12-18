"""Check only the new release, including every original GUID. Publication is explicit."""
from perform import *
from records import press,heads,normal,master
from functools import lru_cache
previous=[ROOT.parent/p for p in ('二版/总库校验.csv','全城开麦/发布回读.csv','全城开麦/线路终场/工程回读.csv','全城开麦/零号天井/工程回读.csv','逐日海岸/工程回读.csv')]
def rows(p):
    with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def idx(p):return {r['key']:r for r in rows(p)}
def manifest():
    m={}
    for sheet in ('stage','perform','records','basic'):
        a=read(F/(sheet+'.json'));assert not set(a)&set(m);m.update(a)
    for group in groups:
        for post,title in zip(layers,['底轨','升温','满层']):m[group+post]=['决战配乐',groups[group][0]+' · '+title]
    assert len(m)==200 and set(m)=={p.stem for p in W.glob('*.wav')}
    return m
def importtext(k):
    s=meta(k)
    return s if k not in beds else s.replace('loadType: 0','loadType: 1').replace('compressionFormat: 0','compressionFormat: 1').replace('quality: 1','quality: 0.92')
def audit():
    assert AUDIOS.resolve()==AUDIOS and '2021.3.53f1' in (ROOTGAME/'ProjectSettings/ProjectVersion.txt').read_text()
    oldkeys={k:v for p in previous for k,v in idx(p).items()};assert len(oldkeys)==444
    for k,v in oldkeys.items():
        p=AUDIOS/(k+'.wav')
        assert digest(p)==v['SHA256'] and digest(p.with_suffix('.wav.meta'))==v['metaSHA256'],k
    new=manifest();guids={uid(k) for k in new}
    assert len(guids)==len(new)
    names={k.casefold() for k in [*new,*oldkeys]}
    assert len(names)==len(oldkeys)+len(new)
    assert not {p.stem for p in AUDIOS.glob('*.wav')}-set(new)-set(oldkeys)
    for p in (ROOTGAME/'Assets').rglob('*.meta'):
        with p.open('rb') as f:head=f.read(180)
        m=re.search(rb'guid: ([0-9a-f]{32})',head)
        if m and m[1].decode() in guids:assert p.parent==AUDIOS and p.name[:-9] in new,p
    print('Verified original audio',len(oldkeys),'new',len(new),flush=True)
def install():
    audit();contract()
    plan=[];new=manifest();path=ROOT/'工程回读.csv'
    known=idx(path) if path.exists() else {}
    for k in sorted(new):
        src=W/(k+'.wav');dst=AUDIOS/src.name;meta0=dst.with_suffix('.wav.meta')
        if meta0.exists():assert meta0.read_text('utf8').strip()==importtext(k).strip(),k
        else:assert not dst.exists(),k
        if dst.exists():assert digest(dst) in [known.get(k,{}).get('SHA256'),digest(src)],k
        info=sf.info(src);assert info.samplerate==R and info.channels==2 and info.subtype=='PCM_16'
        plan.append((src,dst,meta0,k,info))
    results=[]
    for src,dst,meta0,k,info in plan:
        if not meta0.exists():
            with meta0.open('x',encoding='utf8') as f:f.write(importtext(k))
        if not dst.exists() or digest(dst)!=digest(src):shutil.copyfile(src,dst)
        assert digest(src)==digest(dst)
        results.append(dict(key=k,group=new[k][0],name=new[k][1],guid=uid(k),frames=info.frames,seconds=info.duration,bytes=dst.stat().st_size,SHA256=digest(dst),metaSHA256=digest(meta0)))
    assert len(set(a['SHA256'] for a in results))==len(new)
    tab(path,results)
    print('installed',len(results),'bytes',sum(r['bytes'] for r in results),'total',len(list(AUDIOS.glob('*.wav'))))
def contract():
    a=catalog('action');h=catalog('hazard');mix0=catalog('mix');venues=book('venue');tour=catalog('tour')
    m=manifest()
    rules={'BeatOpen':14,'BeatClose':30,'BeatNextOpen':13,'BeatNextClose':28,'ChargeFull':32,'ChargePerfectEnd':44,'BatOOpen':34,'BatOClose':51,'TripleOpen':24,'TripleClose':38,'StarsOpen':26,'StarsClose':39,'CoastFollow':20,'DiscMax':3}
    for k,v in rules.items():assert mix0[k]['value']==v,k
    assert len(book('talent'))==45 and len({(r['hero'],r['lane'],r['tier']) for r in book('talent')})==45
    assert {v['id'] for v in book('press')}==set(range(1,44))
    assert len(book('extra'))==12
    for i in range(1,44):
        assert master(i) in m and (normal(i) in m if i>=32 else (AUDIOS/(normal(i)+'.wav')).exists())
    for i,k in enumerate(groups,24):
        v=[p for p in venues if p['stage']==i]
        assert len(v)==1 and v[0]['centerX']==0 and tour[i]['scene']==groups[k][1]
        assert tour[i]['nextA']==22 and tour[i]['chapter']==11 and tour[i]['step']==13
        assert [x for x,y in tour.items() if y['nextA']==i]==([18,19] if i==24 else [20,21])
    ah=[];wh=[]
    def frames(k):return sf.info(W/(k+'.wav')).frames/800
    for k,(title,role,w,v,_) in haz.items():
        assert (h[k]['windup'],h[k]['active'])==(w,v) and h[k]['enemy']==['Ink','Axle','Baffle','Kite','Lyra','Volt'].index(role)+15
        assert frames('Warn'+k)==w-4 and frames('Fire'+k)<v
        wh.append(dict(key=k,name=title,role=role,windup=w,warnFrames=frames('Warn'+k),active=v,fireFrames=frames('Fire'+k),hit=role+'Hit'))
    for r in ('Lyra','Volt'):assert frames(r+'Gap')<20
    def add(k,f,total,alt='',on='',off=''):
        assert (a[k]['strike'],a[k]['length'])==(f,total),k
        assert k in m and (not alt or alt in m)
        ah.append(dict(move=k,name=a[k]['name'],frames=total,contact=f,stop=a[k]['stop'],key=k,sweet=alt,gesture=on,release=off))
    for k,(_,f,t,*_) in moves.items():add(k,f,t,'MArcSweet' if k=='MArcFull' else '')
    for k,(_,beats,t) in acts.items():
        wp=['Blade','Gun'] if k[0]=='R' else ['']
        for s in wp:
            assert frames(k+'Start'+s)==beats[-1]+2 and frames(k+'End'+s)==t-beats[-1]-3
        for i,f in enumerate(beats,1):
            key=k+str(i)
            add(key,f,t,key+'Sweet' if key+'Sweet' in m else '', '/'.join(k+'Start'+s for s in wp) if i==1 else '', '/'.join(k+'End'+s for s in wp) if i==len(beats) else '')
    tab(ROOT/'动作时点.csv',ah);tab(ROOT/'预警时点.csv',wh);data(ROOT/'拍窗复读.json',rules)
    print('verified',len(ah),'hits',len(wh),'attacks',len(press),'discs')
def peak(y):return max(float(tp(y[max(0,i-60):i+4*R+60])) for i in range(0,len(y),R*4))
def full(g,d,t=0):
    base=W if g in groups else AUDIOS
    return sum(sf.read(base/(g+l+'.wav'),start=n(t),frames=n(d))[0] for l in layers)*.54
def quality(long=False):
    table=[];seams=[];comp={};sample=[]
    for k in beds if long else sorted(set(manifest())-set(beds)):
        x=sf.read(W/(k+'.wav'))[0];pk=peak(x)
        assert -30<pk<-1,(k,pk)
        table.append(dict(key=k,duration=len(x)/R,peak=pk,mono=dB(rms(x.mean(1))/rms(x))))
        if long:
            assert abs(mido.MidiFile(S/(k+'.mid')).length-len(x)/R)<.003
            delta=abs(x[0]-x[-1]).max();window=np.vstack((x[-4800:],x[:4800]))
            ref=np.quantile(abs(np.diff(window,axis=0)),.999)
            seams.append(dict(key=k,frames=len(x),delta=delta,P999=ref,ratio=delta/ref))
        del x
    if long:
        for g in groups:
            lengths={r['frames'] for r in seams if r['key'].startswith(g)};assert len(lengths)==1
            x=full(g,lengths.pop()/R)
            comp[g]=dict(peak=peak(x),seconds=len(x)/R,first=stats(x[:1438808]))
            sample.append(np.vstack((x[-n(1.8):],x[:n(1.8)]))*env(ts(3.6),.032,.096)[:,None])
            del x
        tab(ROOT/'接缝.csv',seams);data(ROOT/'两场混音.json',comp)
        save(D/'三轨接缝.wav',np.vstack(sample))
    tab(ROOT/('配乐测量.csv' if long else '短声测量.csv'),table)
    print('quality',len(table),max(r['peak'] for r in table),min(r['mono'] for r in table),'join',max([r['ratio'] for r in seams] or [0]))
@lru_cache(350)
def snd(k):
    path=W/(k+'.wav')
    return sf.read(path if path.exists() else AUDIOS/path.name)[0]
def mix(x,events):
    for t,k,v in events:put(x,t,snd(k) if isinstance(k,str) else k,v)
    return x
def demo(k,x):
    gain=min(1,.862/np.max(np.abs(x)))
    save(D/(k+'.wav'),x*gain)
    print(k,round(len(x)/R,3),'peak',round(tp(x),2),'gain',round(gain,3),flush=True)
if __name__=='__main__':
    for k in sys.argv[1:]:{'audit':audit,'contract':contract,'install':install,'long':lambda:quality(True),'short':quality}[k]()
