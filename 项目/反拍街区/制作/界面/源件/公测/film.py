"""Encode the independent Unity readback and assemble proof sheets, using no game inputs."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from imageio_ffmpeg import get_ffmpeg_exe
import subprocess,sys,re
from hashlib import sha256
cache, out=map(Path,sys.argv[1:3]); clips=cache/'Frames'; dest=out/'公测-全城开麦.mp4'; exe=get_ffmpeg_exe()
frames=sorted(clips.glob('tour*.jpg')); assert len(frames)==736
subprocess.run([exe,'-hide_banner','-loglevel','error','-y','-framerate','30','-i',str(clips/'tour%05d.jpg'),'-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','-an',str(dest)],check=True)
info=subprocess.run([exe,'-hide_banner','-stats','-i',str(dest),'-f','null','-'],check=True,capture_output=True).stderr
assert re.search(rb'frame=\s*736\b',info),info
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',25)
minor=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',21)

def make(name, names):
    thumb=(560,315); pad=24; w=(thumb[0]+pad)*2+pad;h=((len(names)+1)//2)*(thumb[1]+51)+pad
    sheet=Image.new('RGB',(w,h),'#0c1328');d=ImageDraw.Draw(sheet)
    for i,(lab,img) in enumerate(names):
        pos=(pad+(i%2)*(thumb[0]+pad),pad+(i//2)*(thumb[1]+51));im=Image.open(img).convert('RGB').resize(thumb,Image.Resampling.LANCZOS);sheet.paste(im,pos);d.text((pos[0]+5,pos[1]+thumb[1]+4),lab,fill='#defe31',font=minor)
    sheet.save(out/(name+'.jpg'),quality=95)
make('公测界面总览',[(lab,out/(f+'.jpg')) for lab,f in [('继续巡演 / 尚有存档','01-继续巡演'),('新开覆盖 / 默认取消','03-可取消的覆盖确认'),('头牌切台 / 阿拍','04-阿拍'),('头牌切台 / 弥音','05-弥音'),('13 个地点 / 潮汐线','07-城市频图-潮汐待确认'),('13 个地点 / 天际线','08-城市频图-天际待确认'),('终场就绪 / 试音','试音-Sweet'),('八个地点 / 全城开麦','19-ZERO全城开麦')]])
# The two path shots sample the same sleeve and disc around the page swap.
make('双路线接续',[(lab,frames[i]) for lab,i in [('暂选唱片',291),('潮汐 · 进入换底',303),('潮汐 · 盘与翼分开',310),('潮汐 · 频图接收',325),('天际 · 返回前',401),('天际 · 反向收翼',411),('天际 · 回卡途中',422),('回到原唱片',434)]])
(out/'样片信息.txt').write_text(f'1280×720 / 30 fps / {len(frames)} frames / {len(frames)/30:.2f}s / 静音\nSHA256 {sha256(dest.read_bytes()).hexdigest()}\n仅 Unity 独立原生校样。包含主角岗透明 Select 帧，菜单输入、存档、配表示例状态由校样摆设。\n',encoding='utf-8')
