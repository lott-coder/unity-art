"""Read-only audit of published WAV, Unity GUID, references, seams, gain and mono."""
from loom import *
from score import songs
import csv,hashlib,re,mido,json
from concurrent.futures import ThreadPoolExecutor
GAME=Path(r'D:\やりたい放題\驮春记')
RES=GAME/'Assets/Resources'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def dbv(v):return 20*np.log10(max(1e-9,v))
def rms(x):return np.mean(x**2)**.5
def exporter(out,rows):
    with (P/out).open('w',newline='',encoding='utf-8-sig') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys())
        writer.writeheader();writer.writerows(rows)
def audit(row):
    key=row['key']
    master=OUT/(key+'.wav');asset=RES/(key+'.wav');meta=asset.with_suffix('.wav.meta')
    audio_hash=sha(asset)
    assert sha(master)==audio_hash,key
    data=meta.read_text()
    assert ('guid: '+row['guid']) in data
    stream=row['load']=='Streaming'
    assert 'loadType: '+('2' if stream else '0') in data
    assert 'preloadAudioData: '+('0' if stream else '1') in data
    assert 'compressionFormat: '+('1' if stream else '0') in data
    assert 'forceToMono: 0' in data and 'sampleRateSetting: 0' in data
    x,sr=sf.read(asset,dtype='float32')
    assert sr==R==int(row['frequency']) and x.shape==(int(row['frames']),2) and sf.info(master).subtype=='PCM_16',key
    loop=key.startswith('Ambience/') or asset.stem in songs
    if asset.stem in songs:
        midi=mido.MidiFile(P/'MIDI'/(asset.stem+'.mid'))
        assert abs(midi.length-len(x)/sr)<.0001
    # Fourfold oversampling. Compare a loop after wrapping one block either side.
    y=np.concatenate((x[-1024:],x,x[:1024])) if loop else x
    tp=max(dbv(np.max(abs(sp.resample_poly(y[:,i],4,1,window=('kaiser',9))))) for i in range(2))
    lu=pyln.Meter(R).integrated_loudness(x) if len(x)>=.4*R else None
    delta=float(abs(x[0]-x[-1]).max())
    mono=dbv(rms(x.mean(axis=1))/rms(x))
    assert abs(x).max()>.02 and np.isfinite(x).all() and tp<-.8 and mono>-4
    if not loop:assert delta<.0001
    jump=''
    if loop:
        edge=np.r_[x[-R//2:],x[:R//2]]
        jump=round(delta/max(1e-6,float(np.quantile(abs(np.diff(edge,axis=0)),.999))),4)
        assert jump<1.45,(key,jump)
    return dict(key=key,mode='loop' if loop else 'once',seconds=round(len(x)/R,5),frames=len(x),
                LUFS=round(lu,2) if lu is not None else '',dBTP4=round(tp,2),mono_dB=round(mono,2),
                seam=round(delta,7) if loop else '',seam_vs_p999=jump,guid=row['guid'],sha256=audio_hash,meta_hash=sha(meta))
def bindings(rows):
    files={}
    for name in ['Combat/CombatSound','Combat/CombatView','Combat/CombatEnemy','Combat/CombatDirector','Combat/CombatMotion',
                 'Journey/JourneyAudio','Journey/JourneyDirector','Journey/JourneyPages','Journey/JourneyMenus','World/WorldEnding']:
        p=GAME/('Assets/Scripts/'+name+'.cs')
        files[name.split('/')[-1]]=p
    src={k:path.read_text(encoding='utf-8-sig') for k,path in files.items()}
    assert '"CombatAudio/" + (Cue)i' in src['CombatSound'] and "Resources.Load<AudioClip>(key)" in src["CombatSound"]
    assert 'Clip("JourneyAudio/" + key)' in src['JourneyAudio']
    combat=re.search(r'enum Cue\s*\{([^}]+)',src['CombatSound'])[1]
    keys=['CombatAudio/'+k.strip() for k in combat.split(',') if k.strip()]
    for name in ['JourneyDirector','JourneyPages','JourneyMenus']:
        for expr in re.findall(r'audioBus\.(?:Cue|Music)\((.*?)\);',src[name],re.S):
            for string in re.findall(r'"([A-Za-z0-9]+)"',expr):
                for stem in (['Stage1','Stage2','Stage3'] if string=='Stage' else [string]):
                    keys.append('JourneyAudio/'+stem)
    keys += re.findall(r'Clip\("([A-Za-z]+/[A-Za-z]+)"\)',src['JourneyAudio'])
    if 'Clip("EndingAudio/" + choice)' in src['JourneyAudio']:
        keys+=['EndingAudio/Travel','EndingAudio/Stay']
    keys += ['Ambience/'+s for s in re.findall(r'audioBus.Local\(\d, "([a-zA-Z]+)"',src['JourneyDirector'])]
    called=set(keys)
    available=set(r['key'] for r in rows)
    assert not called-available,called-available
    files.update({k:GAME/('Assets/SpringTown/Motion/'+k+'.anim') for k in ['EndingTravel','EndingStay']})
    evidence={str(path.relative_to(GAME)):sha(path) for path in files.values()}
    (P/'程序对照.json').write_text(json.dumps(dict(hashes=evidence,requested=sorted(called),supplement=sorted(available-called)),ensure_ascii=False,indent=2),encoding='utf-8')
    print(len(called),'current keys',len(available-called),'extensions')
if __name__=='__main__':
    rows=list(csv.DictReader((P/'UnityAudio.csv').open()))
    assert len(set(r['guid'] for r in rows))==len(rows)==len(list(OUT.rglob('*.wav')))
    candidates=set(r['guid'] for r in rows)
    hits=[]
    for meta in (GAME/'Assets').rglob('*.meta'):
        with meta.open('rb') as f:header=f.read(160)
        m=re.search(rb'guid: (\w+)',header)
        if m and m[1].decode() in candidates:hits.append(m[1])
    assert len(hits)==len(candidates)
    bindings(rows)
    with ThreadPoolExecutor(2) as pool:stats=list(pool.map(audit,rows))
    exporter('逐件复核.csv',stats)
    assert len(set(d['sha256'] for d in stats))==len(rows)
    print('files',len(stats),'seconds',sum(d['seconds'] for d in stats),'music seconds',sum(d['seconds'] for d in stats if d['mode']=='loop' and d['key'].startswith('Journey')))
    print('TP',max(d['dBTP4'] for d in stats),'mono',min(d['mono_dB'] for d in stats),'seam',max(d['seam_vs_p999'] for d in stats if d['mode']=='loop'))

