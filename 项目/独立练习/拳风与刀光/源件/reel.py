"""Encode Unity 60 fps capture and the two direct Play samples."""
from pathlib import Path
import sys,subprocess as sp,imageio_ffmpeg as ff
from PIL import Image
dest=Path(__file__).resolve().parents[1];V=dest/'验证'
frames=Path(sys.argv[1])
def encode(dst,names):
    proc=sp.Popen([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-f','image2pipe','-framerate','60','-vcodec','mjpeg','-i','-','-an','-c:v','libx264','-threads','6','-preset','fast','-crf','15','-pix_fmt','yuv420p','-vf','scale=in_range=full:out_range=limited:in_color_matrix=bt601:out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(dst)],stdin=sp.PIPE)
    for name in names:proc.stdin.write((frames/(name+'.jpg')).read_bytes())
    proc.stdin.close()
    if proc.wait():raise RuntimeError(dst)
    print(dst,ff.count_frames_and_secs(str(dst)),flush=True)
def take(prefix,n):return [f'{prefix}{i:03d}' for i in range(n)]
encode(dest/'拳风与刀光.mp4',take('Play',240)+[f'A{n:03d}' for n in range(12,102) for _ in range(4)])
encode(V/'实时刀尖.mp4',take('Tip',240))
# Comparison contact sheet with matching framing and pose time.
out=Image.new('RGB',(1440,1080))
for y,name in enumerate(('Play','Tip')):
    for x,n in enumerate((28,37,77)):
        with Image.open(frames/f'{name}{n:03d}.jpg') as im:
            out.paste(im.crop((960,0,1920,1080)).resize((480,540),Image.Resampling.LANCZOS),(x*480,y*540))
out.save(V/'刀尖对照.jpg',quality=95,subsampling=0)

