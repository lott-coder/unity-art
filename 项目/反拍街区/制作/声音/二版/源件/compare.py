"""Study published fragments in memory. Record energy shapes only, never write reference audio."""
from pathlib import Path
import io,subprocess,hashlib,json
from urllib.request import urlopen
import imageio_ffmpeg as ff
import numpy as np
from scipy.signal import butter,sosfilt
out=Path(__file__).resolve().parents[1]
root='https://fabiensanglard.net/sf2_sound_system/'
def shape(x):
    x=x[:,0] if x.ndim>1 and x.shape[1]==1 else x.mean(1) if x.ndim==2 else x
    start=np.where(abs(x)>abs(x).max()*.08)[0][0]
    y=x[start:];z=np.cumsum(y*y)
    return dict(length_ms=len(x)/48,offset_ms=start/48,T50_ms=np.argmax(z>=.5*z[-1])/48,T95_ms=np.argmax(z>=.95*z[-1])/48,
        crest_db=20*np.log10(abs(y).max()/np.sqrt(np.mean(y[:4800]**2))),
        bands_db=[float(10*np.log10(np.sum(sosfilt(butter(3,[a,b],btype='bandpass',fs=48000,output='sos'),y)**2)/z[-1])) for a,b in [(45,150),(150,480),(480,1550),(1550,4050),(4050,9800)]])
if __name__=='__main__':
    data={}
    for k in ['s22.oki.raw.mp3','select.mp3']:
        import base64;raw=base64.b64decode(input().strip())
        x=subprocess.run([ff.get_ffmpeg_exe(),'-loglevel','error','-i','pipe:0','-ar','48000','-ac','1','-f','f32le','pipe:1'],input=raw,stdout=subprocess.PIPE,check=True).stdout
        data[k]=dict(sha256=hashlib.sha256(raw).hexdigest(),**shape(np.frombuffer(x,'<f4').astype(float)))
    print(data);(out/'外部短声.json').write_text(json.dumps(data,indent=2),encoding='utf-8')


