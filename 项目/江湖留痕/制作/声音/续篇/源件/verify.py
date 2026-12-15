"""Publication verifies every destination before creating a new file exclusively.
python verify.py --publish  only at first issue. Default mode is read-only in Unity.
"""
from return_home import *
import re,hashlib,csv,mido
from audit import measure,sha
from collections import Counter
def original():
    m=list(csv.DictReader((HERE.parent/'核验.csv').open(encoding='utf-8-sig')))
    assert len(m)==37
    for entry in m:
        f=lib.parent/(entry['Key']+'.wav')
        assert sha(f)==entry['SHA256'] and sha(f.with_suffix('.wav.meta'))==entry['MetaSHA256'],str(f)
    print('Original set unchanged:',len(m))
def metadata(key):
    ref='Travel' if key in loops else 'Break'
    contents=(lib/(ref+'.wav.meta')).read_bytes()
    assert contents.count(guid(ref).encode())==1
    return contents.replace(guid(ref).encode(),guid(key).encode())
def counter():
    return Counter(z[1].decode() for f in (project/'Assets').rglob('*.meta') if (z:=re.search(rb'(?m)^guid: (\w+)',f.read_bytes())))
def publish():
    counts=counter()
    for k in keys:
        assert counts[guid(k)]==0 and not (lib/(k+'.wav')).exists() and not (lib/(k+'.wav.meta')).exists()
        assert (OUT/(k+'.wav')).exists() and len(metadata(k))>200
    for k in keys:
        with (lib/(k+'.wav.meta')).open('xb') as f:f.write(metadata(k))
    for k in keys:
        with (lib/(k+'.wav')).open('xb') as f:f.write((OUT/(k+'.wav')).read_bytes())
def audit(root):
    rows=[]
    for k in keys:
        f=root/(k+'.wav')
        if root==lib:
            meta=f.with_suffix('.wav.meta')
            assert sha(f)==sha(OUT/f.name) and meta.read_bytes()==metadata(k),f
        x,s=sf.read(f,dtype='float32')
        assert s==48000 and x.shape[1]==2 and sf.info(f).subtype=='PCM_16' and np.isfinite(x).all()
        fold=db(rms(x.mean(1))/rms(x));tp=measure(x)
        assert fold>-2.49 and tp<-4.2 and rms(x)>.005,(k,fold,tp)
        ratio=''
        if k in loops:
            ratio=round(float(abs(x[0]-x[-1]).max()/np.quantile(abs(np.diff(x,axis=0)),.999)),5)
            assert ratio<1.2,(k,ratio)
        else:assert max(abs(x[0]).max(),abs(x[-1]).max())<1.e-4
        midi=HERE/'分谱'/(k+'.mid')
        if midi.exists():assert abs(mido.MidiFile(midi).length-len(x)/SR)<.001
        lu=round(M.integrated_loudness(x),2) if len(x)>=n(.4) else ''
        rows.append(['RiverAudio/'+k,len(x),len(x)/s,'loop' if k in loops else 'once',round(tp,2),round(fold,2),lu,ratio,guid(k),sha(f),hashlib.sha256(metadata(k)).hexdigest()])
    assert len({q[-2] for q in rows})==len(keys) and len(rows)==23
    print('count, seconds, max dBTP, min mono, max seam',len(rows),sum(r[2] for r in rows),max(r[4] for r in rows),min(r[5] for r in rows),max(r[7] for r in rows if r[7]!=''))
    if root!=lib:return
    c=counter()
    for r in rows:assert c[r[8]]==1
    with (HERE/'核验.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow('Key Frames Seconds Mode dBTP4x MonoDelta_dB LUFS StepOverP999 GUID SHA256 MetaSHA256'.split())
        w.writerows(rows)
if __name__=='__main__':
    original()
    if '--publish' in sys.argv:
        audit(OUT)
        publish()
    audit(lib)
    original()

