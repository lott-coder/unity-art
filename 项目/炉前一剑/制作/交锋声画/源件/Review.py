"""Measure native render captures, assemble the private test reel and sync project WAVs."""
from pathlib import Path
import sys,json,wave,subprocess,math,csv
from PIL import Image
import numpy as np
import imageio_ffmpeg
import soundfile as sf
lab,content=map(Path,sys.argv[1:3]); proof=Path(__file__).resolve().parents[1]/'验证'
play=lab/'Play'
stats={}
def load(p):return np.array(Image.open(p).convert('RGB'),dtype='int16')
def diff(a,b,box=None,threshold=20):
 x=load(a);y=load(b);d=abs(x-y).max(axis=2)
 if box:
  l,t,r,b=box;d=d[t:b,l:r]
 return [int((d>threshold).sum()),int(d.max())]
for t in (16,47,91,148,230):
 stats['parryAt'+str(t)]=diff(lab/'proof'/f'Parry{t}.png', lab/'proof'/'Parry810.png',threshold=8)
for t in (74,84,87,96,117):
 file=lambda name:play/f'{name}{t}.jpg'
 stats['layers'+str(t)]={'flames':diff(file('Fire'),file('Bare')),'wake':diff(file('Wake'),file('Bare'))}
stats['ground_1_vs_14']=diff(play/'Soft376.jpg',play/'376.jpg',(507,475,685,635))
stats['hotCore_1_vs_14']=diff(play/'Soft121.jpg',play/'121.jpg',(601,222,870,485))
track=list(csv.DictReader(open(play/'Track.csv')))
stats['frames']=len(track)
stats['maxAnchorErrorMM']=max(float(row[n]) for n in ['rootErrorMM','tipErrorMM'] for row in track)
stats['maxEmitted']=max(int(row['flames']) for row in track)
stats['changePoints']=[(row['frame'],row['fx'],row['flames']) for row in track if row['frame'] in ['60','85','117','118','262','273','299','310','311']]
stats['texRGBAbytes']=sum(math.prod(Image.open(p).size)*4 for p in (content/'Maps').glob('*.png'))
stats['pcmBytes']=sum(sf.info(p).frames*2 for p in (content/'Audio').glob('*.wav'))
assert all((int(row['flames'])>0)==(row['fx']=='True') for row in track)
assert stats['parryAt230']==[0,0]
print(stats)
R=48000;steps=[(6,'PairOne'),(11,'Parry'),(42,'PairTwo'),(47,'Parry'),(60,'Ignite'),(81,'Slash'),(85,'Block'),(85,'FireHit'),(114,'Return'),(118,'Cut'),(118,'FireHit'),(118,'Break'),(178,'Slash'),(182,'Finish')]
wav=np.zeros(round(R*262/60))
for f,key in steps:
 k=round(R*f/60);w,r=sf.read(content/'Audio'/('Sfx'+key+'.wav'));assert r==R
 wav[k:k+len(w)]+=w
stats['cueFrames']=steps;stats['peakDB']=20*np.log10(abs(wav).max());assert stats['peakDB']<0
(proof/'复核.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')
sf.write(lab/'sync.wav',wav,R)
exe=imageio_ffmpeg.get_ffmpeg_exe()
def trans(cmd):subprocess.run([exe,'-v','error','-y']+list(map(str,cmd)),check=True)
mov=proof/'双弹反与引火.mp4'
trans(['-framerate',60,'-i',play/'%03d.jpg','-i',lab/'sync.wav','-t','4.366667','-c:v','libx264','-crf',15,'-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart','-c:a','aac','-b:a','196k',mov])
trans(['-xerror','-i',mov,'-map','0:v','-map','0:a','-f','null','-'])

