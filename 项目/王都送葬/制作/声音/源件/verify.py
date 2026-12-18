from publish import *
import mido
def inspect(root):
    folder=root/'Assets/Procession/Resources/Procession/Audio'
    rows=[]
    cues=set(re.search(r'enum Cue\s*\{([^}]+)\}',(root/'Assets/Procession/Runtime/Campaign.cs').read_text(encoding='utf8')).group(1).replace(' ','').split(','))
    assert cues<=set(f.stem for f in folder.glob('*.wav')),cues
    # Repeat the cheap checks across the project. Only compare audio keys exposed through Resources.
    from collections import Counter
    ids=Counter()
    for m in (root/'Assets').rglob('*.meta'):
        with m.open('rb') as file: data=file.read(256)
        key=re.search(rb'guid: ([a-f0-9]{32})',data)
        if key:ids[key[1].decode()]+=1
    resources=Counter()
    for file in (root/'Assets').rglob('*'):
        if file.suffix=='.meta' or not file.is_file():continue
        key=file.with_suffix('').as_posix().lower().split('/resources/')
        if len(key)>1:resources[key[-1]]+=1
    for f in sorted(OUT.glob('*.wav')):
        k=f.stem;src=folder/f.name;meta=src.with_suffix('.wav.meta').read_text()
        h=code(src);assert h==code(f)
        assert guid(k) in meta and ids[guid(k)]==1 and resources['procession/audio/'+k.lower()]==1,k
        assert 'loadType: '+('2' if k in MUSIC+BEDS else '0') in meta
        assert 'compressionFormat: '+('1' if k in MUSIC+BEDS else '0') in meta
        x,sr=sf.read(src,always_2d=True)
        assert sf.info(src).subtype=='PCM_16' and sr==S and peak(x)>.03 and np.isfinite(x).all()
        loop=k in LOOPS; duration=len(x)/S
        mono=x.mean(1)
        p=dB(peak(sg.resample_poly(x,4,1,axis=0)))
        assert p<-.9,(k,p)
        duty=np.cumsum(mono**2)
        t95=np.searchsorted(duty,duty[-1]*.95)/S
        dt=np.where(np.abs(mono)>peak(mono)*.035)[0][0]/S
        if k in MUSIC:
            midi=mido.MidiFile(ROOT/'总谱'/(k+'.mid'))
            assert abs(midi.length-duration)<.001
        if not loop:assert np.max(abs(x[[0,-1]]))<=1/32768,k
        gap=dB(peak(x[0]-x[-1]))
        ratio=peak(x[0]-x[-1])/np.percentile(np.abs(np.diff(np.vstack([x[-4800:],x[:4800]]),axis=0)),99.9)
        if loop:assert ratio<2.6,(k,ratio)
        rows.append(dict(key=k,channels=x.shape[1],frames=len(x),seconds=round(duration,6),loop=int(loop),peak_dBFS=round(dB(peak(x)),3),peak_4x_dBTP=round(p,3),
        LUFS_I=round(loud(x),2) if duration>.41 else '',monoRMS=round(dB(rms(mono)),2),start35permille_ms=round(dt*1000,2),E95ms=round(1000*t95,2),join_dBFS=round(gap,2) if loop else '',join_over_local_p999=round(float(ratio),3) if loop else '',LR=round(np.corrcoef(x.T)[0,1],3) if x.shape[1]>1 else '',guid=guid(k),sha256=h))
    assert len(set(row['sha256'] for row in rows))==len(rows)
    with (ROOT/'音频校验.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    print('Verified',len(rows),len(cues),'cues',sum(r['seconds'] for r in rows),'sec. Highest peak',max(r['peak_4x_dBTP'] for r in rows))
    print('PCM decoded estimate',sum(r['frames']*r['channels']*4 for r in rows if r['key'] not in MUSIC+BEDS))
    for r in rows:
        if r['key'] in LOOPS|set('Glance1 Glance2 Glance3 Block Borrow Parry Break Swing Chain Quake FarBell Land Kneel Fall Release'.split()):
            print(*list(r.values())[:14])
if __name__=='__main__':inspect(Path(sys.argv[1]))
