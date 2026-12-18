"""Read back duration, first/last and interior frames from the actual H.264 exports."""
import sys,csv,subprocess
from pathlib import Path
from imageio_ffmpeg import get_ffmpeg_exe
from PIL import Image
root=Path(__file__).resolve().parents[1];out=root/'预览';tmp=Path(sys.argv[1])
names='Combat Stage Reverse Final Empty Substitute Vinyl'.split()
strip=Image.new('RGB',(1200,len(names)*180),'#121423');report=['File\tWidth\tHeight\tFps\tFrames\tSeconds']
for j,k in enumerate(names):
    w,h=(1920,540) if k=='BeforeAfter' else (1280,720)
    with open(out/(k+'.tsv')) as f:rows=list(csv.DictReader(f,delimiter='\t'))
    last=rows[-1];n=int(last['Frame'])+round((int(last['EndExclusive'])-int(last['Start']))/float(last['Speed']))
    cmd=[get_ffmpeg_exe(),'-hide_banner','-nostdin','-i',str(out/(k+'.mp4')),'-vf','scale=300:'+str(round(300*h/w)),'-pix_fmt','rgb24','-f','rawvideo','-']
    p=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    samples=[0,n//3,2*n//3,n-1];tiny=(300,round(300*h/w));nbytes=tiny[0]*tiny[1]*3
    for f in range(n):
        image=p.stdout.read(nbytes);assert len(image)==nbytes
        if f in samples:
            assert max(image)-min(image)>60
            strip.paste(Image.frombytes('RGB',tiny,image),(300*samples.index(f),180*j+(180-tiny[1])//2))
    assert not p.stdout.read() and not p.wait()
    log=p.stderr.read().decode(errors='ignore');assert '60 fps' in log and str(w)+'x'+str(h) in log
    report.append('\t'.join(map(str,[k+'.mp4',w,h,60,n,round(n/60,3)])))
strip.save(tmp/'filmcheck.png')
(out/'Films.tsv').write_text('\n'.join(report)+'\n',encoding='utf8')
print(*report,sep='\n')

