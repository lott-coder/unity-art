"""Encode Unity readback and key moments for the City Press delivery."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from imageio_ffmpeg import get_ffmpeg_exe
import subprocess,sys,re
from hashlib import sha256
c,o=map(Path,sys.argv[1:3]); frames=sorted((c/'Frames').glob('tour*.jpg'));v=o/'全城频图与双人切台.mp4'; ff=get_ffmpeg_exe()
assert len(frames)==673,len(frames)
subprocess.run([ff,'-hide_banner','-loglevel','error','-y','-framerate','30','-i',str(c/'Frames/tour%05d.jpg'),'-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','-an',str(v)],check=True)
d=subprocess.run([ff,'-hide_banner','-stats','-i',str(v),'-f','null','-'],check=True,capture_output=True).stderr
assert re.search(rb'frame=\s*673\b',d)
f=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',23)
for name,data in [('从盘上看见城市',[(208,'01 暂选唱片保留盘面'),(229,'02 刻纹倾下来，先过前景桥架'),(235,'03 唱针引出水岸与街区'),(242,'04 频图接住选项'),(282,'05 潮汐聚焦'),(330,'06 天际聚焦'),(351,'07 反向收回原盘'),(371,'08 原卡、原选项')]),('从唱盘走进擂台',[(26,'01 新开巡演，沿标题唱盘入场'),(42,'02 盘面推开两侧台面'),(51,'03 纸幕在人物前缘交接'),(67,'04 两个落脚错开'),(96,'05 阿拍主麦'),(118,'06 弥音接台'),(153,'07 快拨回身'),(175,'08 确认后去选片')])]:
    im=Image.new('RGB',(1178,1488),'#11182e'); q=ImageDraw.Draw(im)
    for j,(i,label) in enumerate(data):
        x=20+(j%2)*579;y=15+(j//2)*366; im.paste(Image.open(frames[i]).resize((560,315),Image.Resampling.LANCZOS),(x,y));q.text((x+5,y+321),label,fill='#deff42',font=f)
    im.save(o/(name+'.jpg'),quality=94)
(o/'样片信息.txt').write_text(f'1280×720 · 30 fps · 673 帧 · {len(frames)/30:.2f} 秒 · 静音\nSHA256 {sha256(v.read_bytes()).hexdigest()}\nUnity 独立可编辑资源回读。输入和声音由总装负责；此样片用示例数据排演。\n',encoding='utf-8')
