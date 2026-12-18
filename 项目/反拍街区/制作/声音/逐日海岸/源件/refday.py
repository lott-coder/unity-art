"""Read only public previews into memory, retain measurements only. No production use."""
import json,hashlib,subprocess,urllib.request as r, imageio_ffmpeg as ff, numpy as np
from pathlib import Path
from scipy.signal import butter,sosfilt
import pyloudnorm as pyln
def stats(y):
    mono=y.mean(1)
    def rms(x):return 10*np.log10(np.mean(x*x)+1e-12)
    return dict(seconds=len(y)/48000,LUFS=pyln.Meter(48000).integrated_loudness(y),
        sideMid=rms((y[:,0]-y[:,1])/2)-rms(mono),crest=20*np.log10(abs(y).max())-rms(y),
        levels=[rms(sosfilt(butter(3,[a,b],fs=48000,btype='bandpass',output='sos'),mono))-rms(mono) for a,b in [(35,120),(120,420),(420,1800),(1800,3600),(3600,10500)]])
if __name__=='__main__':
    meta=json.load(r.urlopen('https://itunes.apple.com/lookup?id=1508391417&entity=song',timeout=10))
    data=[]
    for d in [meta['results'][i] for i in (8,12,20,24,33)]:
        raw=r.urlopen(d['previewUrl'],timeout=10).read()
        out=subprocess.run([ff.get_ffmpeg_exe(),'-loglevel','error','-i','pipe:0','-f','f32le','-ac','2','-ar','48000','pipe:1'],input=raw,stdout=subprocess.PIPE,check=True)
        a=np.frombuffer(out.stdout,dtype='<f4').reshape(-1,2).astype(float)
        row=dict(id=d['trackId'],name=d['trackName'],artist=d['artistName'],SHA256=hashlib.sha256(raw).hexdigest(),**stats(a))
        print(row,flush=True)
        data.append(row)
    Path(__file__).resolve().parents[1].joinpath('公开片段测量.json').write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf-8')
