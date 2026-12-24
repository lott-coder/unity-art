"""python Check.py <RailImpact> <review directory>"""
import sys,re,hashlib,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from PIL import Image
from pathlib import Path
a,v=map(Path,sys.argv[1:])
r={}
files=sorted(x for x in a.rglob('*') if x.is_file())+[a.with_suffix('.meta')]
hashlist={str(x.relative_to(a.parent)):hashlib.sha256(x.read_bytes()).hexdigest() for x in files}
(v/'工程SHA256.json').write_text(json.dumps(hashlist,indent=1),encoding='utf8')
guids={re.search('^guid: (.+)$',x.read_text(),re.M)[1] for x in files if x.suffix=='.meta'}
assert len(guids)==84
for x in files:
    if x.suffix in ['.prefab','.anim','.controller']:
        deps=set(re.findall('guid: ([a-f0-9]{32})',x.read_text()))
        assert not deps-guids-{'fe87c0e1cc204ed48ad3b37840f39efc','0000000000000000f000000000000000'},(x,deps-guids)
assert len({x.stem for x in files if x.suffix!='.meta'})==80
frames={}
for x in sorted((a/'Frames').glob('*.png')):
    im=Image.open(x)
    b=np.array(im)[:,:,3]
    assert max(b[:,[0,-1]].max(),b[[0,-1],:].max())<=8,x
    n=b.shape[0]//2
    frames.setdefault(x.stem[:-2],[]).append([round(b.sum()/255),int(b[n,n])])
r['area_px_and_center_alpha']=frames
sr=48000
sounds={}
for path in (a/'Audio').glob('*.wav'):
    y,s=sf.read(path);assert s==sr
    sounds[path.stem[4:]]=y
def db(x):return round(float(20*np.log10(x+1e-10)),2)
def stats(y):
    energy=np.cumsum(y**2)
    return {'95pct_ms':round(1000*np.searchsorted(energy,energy[-1]*.95)/sr,1),'dBpk':db(abs(y).max()),'RMS_80ms':db(np.sqrt(np.mean(y[:3840]**2))),'first_over_40dB_ms':round(np.argmax(abs(y)>.01)/48,2)}
r['audio']={k:stats(y) for k,y in sorted(sounds.items()) if y.ndim==1}
bed=sounds['Platform']
r['loop_seam_dB']=db(abs(bed[-1]-bed[0]).max())
r['loop_p99_step_dB']=db(np.percentile(abs(np.diff(bed,axis=0)),99))
mix=np.roll(bed,sr*3,axis=0)[:sr*9].copy()
events=[(0.12,'Start'),(.98,'SwingJinLight'),(1.03,'HitJinLight'),(1.29,'SwingJinHeavy'),(1.34,'HitJinHeavy'),(2.27,'SwingXiHeavy'),(2.32,'HitGuard'),(2.73,'SwingJinAir'),(2.78,'HitJinAir'),(3.52,'SwingJinHeavy'),(4.2,'SwingXiLight'),(4.25,'HitXiLight'),(4.59,'SwingXiHeavy'),(4.64,'HitXiHeavy'),(5.25,'SwingXiAir'),(5.3,'HitXiAir'),(5.91,'SwingJinLight'),(5.96,'HitGuard'),(6.57,'SwingXiHeavy'),(6.57,'SwingJinHeavy'),(6.62,'HitXiHeavy'),(6.62,'HitJinHeavy'),(6.62,'KO'),(7.25,'Result')]
for at,key in events:
    y=sounds[key];i=round(at*sr)
    mix[i:i+len(y)]+=y[:,None]
mix[:1500]*=np.linspace(0,1,1500)[:,None]
mix[-9000:]*=np.linspace(1,0,9000)[:,None]
r['demo_4x_dBTP']=db(np.max(abs(resample_poly(mix,4,1,axis=0))))
r['mono_peak_dB']=db(abs(mix.mean(axis=1)).max())
sf.write(v/'全电平压力.wav',mix,sr)
mix=np.roll(bed,sr*3,axis=0)[:sr*9].copy()*.55
for at,key in events:
    if key=='Result':continue
    y=sounds[key];i=round(at*sr)
    gain=.55 if key.startswith('Swing') else .72 if key=='Start' else .8 if key=='KO' else 1
    mix[i:i+len(y)]+=gain*y[:,None]
mix[:1500]*=np.linspace(0,1,1500)[:,None]
mix[-9000:]*=np.linspace(1,0,9000)[:,None]
r['stage_4x_dBTP']=db(np.max(abs(resample_poly(mix,4,1,axis=0))))
sf.write(v/'末班交锋.wav',mix,sr)
order=['SwingJinLight','SwingXiLight','SwingJinHeavy','SwingXiHeavy','SwingJinAir','SwingXiAir','HitJinLight','HitXiLight','HitGuard','HitJinHeavy','HitXiHeavy','HitJinAir','HitXiAir']
solo=np.zeros((len(order),24000))
for i,k in enumerate(order):
    y=sounds[k];solo[i,:len(y)]=y*.033/np.sqrt(np.sum(y*y)/24000)
assert np.max(abs(solo))<1
sf.write(v/'等能量.wav',solo.flatten(),sr)
r['solo_order']=order
(v/'测量.json').write_text(json.dumps(r,indent=2),encoding='utf8')
print({k:v for k,v in r.items() if k not in ['audio','area_px_and_center_alpha']})
print({k:val['95pct_ms'] for k,val in r['audio'].items()})
print(frames)

