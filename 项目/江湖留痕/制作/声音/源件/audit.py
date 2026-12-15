"""Read the published WAV and an existing Unity import log. No writes to Unity."""
from pack import *
import hashlib,re,csv,json,mido
from collections import Counter
project=Path('D:/やりたい放題/HD2DTest')
lib=project/'Assets/Resources/RiverAudio'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def measure(x):
    return max(db(abs(sg.resample_poly(x[max(i-128,0):i+SR*3+128],4,1,axis=0)).max()) for i in range(0,len(x),SR*3))
def check():
    log=Path(sys.argv[1]); lines=log.read_text('utf8',errors='replace').splitlines()
    imp={}
    for i,line in enumerate(lines,1):
        m=re.search(r"Start importing Assets/Resources/RiverAudio/(\w+)\.wav using Guid\(([a-f0-9]+)\).*artifact id: '([a-f0-9]+)'",line)
        if m:imp[m[1]]=(i,m[2],m[3])
    counts=Counter()
    for file in (project/'Assets').rglob('*.meta'):
        m=re.search(rb'^guid: (\w+)',file.read_bytes(),re.M)
        if m:counts[m[1].decode()]+=1
    assert counts[guid("RiverAudio")]==1
    rows=[]
    for f in sorted(lib.glob("*.wav")):
        k=f.stem
        assert sha(f)==sha(OUT/f.name)
        assert imp[k][1]==guid(k) and counts[guid(k)]==1
        meta=f.with_suffix('.wav.meta'); text=meta.read_text()
        assert guid(k) in text and 'forceToMono: 0' in text
        x,s=sf.read(f,dtype='float32')
        assert s==SR and x.shape[1]==2 and np.isfinite(x).all() and sf.info(f).subtype=='PCM_16'
        m=x.mean(1); fold=db(rms(m)/rms(x));assert fold>-2.5 and rms(m)>.005
        tp=measure(x);assert tp<-3.9
        if k in loops:
            assert 'loadType: 2' in text and 'compressionFormat: 1' in text
            # Largest channel step at the seam relative to the 99.9th percentile inside.
            ratio=abs(x[0]-x[-1]).max()/np.quantile(abs(np.diff(x,axis=0)),.999)
            assert ratio<1.5,(k,ratio)
        else:
            assert 'loadType: 0' in text and 'compressionFormat: 0' in text
            assert abs(x[0]).max()<1.e-4 and abs(x[-1]).max()<1.e-4
            ratio=''
        midi=ROOT/'分谱'/(k+'.mid')
        if midi.exists():assert abs(mido.MidiFile(midi).length-len(x)/SR)<.001
        rows.append(['RiverAudio/'+k,len(x),len(x)/s,'loop' if k in loops else 'once',round(tp,2),round(fold,2),
             round(M.integrated_loudness(x),2) if len(x)>=n(.4) else '',round(float(ratio),4) if ratio!='' else '',
             round(np.searchsorted(np.cumsum(m*m),np.sum(m*m)*.95)*1000/SR,1),*imp[k],sha(f),sha(meta)])
    assert len(set(z[-2] for z in rows))==len(rows)==37
    with open(ROOT/'核验.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow('Key Samples Seconds Mode dBTP4x MonoDelta_dB LUFS StepOverP999 Energy95_ms LogLine GUID Artifact SHA256 MetaSHA256'.split());w.writerows(rows)
    print('clips, s, max dBTP, min mono delta:',len(rows),sum(q[2] for q in rows),max(q[4] for q in rows),min(q[5] for q in rows))
    for r in rows:
        if r[3]=='loop' or r[0].split('/')[-1] in ['Warning','Touch','Touch2','Touch3','Break']:print(*r[:10])
    sources=[log,ROOT/'破势验证.xml',lib.with_suffix('.meta'),*[project/('Assets/River/'+k+'.cs') for k in ['Chapter','Battle','Sound','Journey']],project/'Assets/Tests/CrossingTests.cs',project/'ProjectSettings/ProjectVersion.txt']
    old=project.parent/'驮春记/Assets'
    sources.extend([old/v for v in ('Scripts/Combat/CombatEnemy.cs','Scripts/Combat/CombatSound.cs','Scripts/Journey/JourneyAudio.cs','Tests/Combat/PlayMode/CombatPresentationTests.cs',
        'Resources/CombatAudio/Peel.wav','Resources/CombatAudio/Break.wav','Resources/CombatAudio/Contact.wav','Resources/CombatAudio/Windup.wav','Resources/JourneyAudio/Battle.wav','Resources/JourneyAudio/Stage1.wav')])
    sources.append(ROOT.parents[2]/'驮春记/制作/原声/终验.xml')
    (ROOT/'版本.json').write_text(json.dumps({f.as_posix():sha(f) for f in sources},ensure_ascii=False,indent=2),encoding='utf8')
if __name__=='__main__':check()

