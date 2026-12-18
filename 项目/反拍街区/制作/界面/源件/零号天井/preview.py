"""Composite an isolated HUD over the scene team's read-only draft for legibility only."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageChops
import subprocess, sys
import imageio_ffmpeg
c,out=map(Path,sys.argv[1:3]); source=Image.open(c/'court-study.png').convert('RGB')
W,H=1280,720; hw,hh=source.width//2,source.height//2
# The scene montage is a draft in upper-left, lower-right, upper-right order.
coords=[(0,0,hw,hh),(hw,hh,source.width,source.height),(hw,0,source.width,hh)]
court=[source.crop(box).resize((W,H),Image.Resampling.LANCZOS) for box in coords]
fill=Image.new('RGB',(W,H),Image.open(out/'第一体-静默.jpg').getpixel((32,390)))
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',19)
folder=c/'Composite';folder.mkdir(exist_ok=True)
def overlay(frame,context):
    a=Image.open(frame).convert('RGB'); base=court[context].copy()
    # Unity screen camera uses one known flat backing. Remove only pixels matching that matte.
    dr=ImageChops.difference(a,fill); mr,mg,mb=dr.split(); mask=ImageChops.lighter(ImageChops.lighter(mr,mg),mb).point(lambda x:255 if x>=11 else max(0,(x-3)*28))
    base.paste(a,(0,0),mask); d=ImageDraw.Draw(base);d.rectangle((15,679,428,712),fill=(19,16,35));d.text((25,684),'HUD 校样叠图 · 场景组结构试排 · 无实战',font=font,fill=(232,222,238))
    return base
frames=sorted((c/'Frames').glob('*.jpg')); assert len(frames)==144,len(frames)
for i,f in enumerate(frames):
    context=0 if i<47 else 1 if i<86 else 2
    overlay(f,context).save(folder/f'{i:04d}.jpg',quality=94)
for name,context in [('第一体-静默',0),('切换-绝响展开',1),('第二体-独立满槽',2),('第二体-破势',2)]:
    overlay(out/(name+'.jpg'),context).save(out/(name+'-叠图.jpg'),quality=95)
ff=imageio_ffmpeg.get_ffmpeg_exe();dst=out/'零号天井-HUD形态切换.mp4'
subprocess.run([ff,'-hide_banner','-loglevel','error','-y','-framerate','30','-i',str(folder/'%04d.jpg'),'-an','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(dst)],check=True)
subprocess.run([ff,'-v','error','-i',str(dst),'-f','null','NUL'],check=True)
