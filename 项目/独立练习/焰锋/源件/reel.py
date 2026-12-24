"""Encode the original Unity frames. No compositing or interpolating between rendered images."""
from pathlib import Path
import sys,subprocess as sp
import imageio_ffmpeg as ff
root=Path(__file__).resolve().parents[1]
stage=root/'回放'
stage.mkdir(exist_ok=True)
src=Path(sys.argv[1])/'Frames'
def seq(k):
    n={'Glow':144,'Slow':168,'L':192}.get(k,96)
    return [src/(k+str(i).zfill(3 if n>96 else 2)+'.jpg') for i in range(n)]
def encode(path,files,crf=15,gop=10):
    p=sp.Popen([ff.get_ffmpeg_exe(),'-v','error','-y','-f','image2pipe','-framerate','60','-c:v','mjpeg','-i','pipe:0',
        '-an','-c:v','libx264','-preset','veryfast','-threads','6','-crf',str(crf),'-g',str(gop),'-bf','0',
        '-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
        '-vf','scale=in_range=full:out_range=limited:in_color_matrix=bt601:out_color_matrix=bt709',
        '-movflags','+faststart',str(path)],stdin=sp.PIPE)
    for v in files:p.stdin.write(v.read_bytes())
    p.stdin.close()
    assert p.wait()==0
    print(path.name,len(files),path.stat().st_size,flush=True)
if len(sys.argv)>2 and sys.argv[2]=='play':
    encode(root/'验证'/'Play.mp4',seq('L'),14,15)
else:
    for k in ['P','F','D','S','Glow']:encode(stage/(k+'.mp4'),seq(k))
    encode(root/'焰锋.mp4',sum((seq(k) for k in ['Glow','P','S','Slow','D']),[]),14,30)

