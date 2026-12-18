"""离线证据整理。三个参数依次为隔离输出目录、UI 目录、上一轮实录帧目录。"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg,subprocess,sys,numpy as np
out,ui,old=map(Path,sys.argv[1:4])
raw=out/'Delivery'
proof=out/'Readback'
if not proof.exists():proof=raw
dst=Path(__file__).parent/'预览'
dst.mkdir(exist_ok=True)
ink='#080918';cream='#fff6df';cyan='#25f6ed';lime='#dcff14'
def font(sz):return ImageFont.truetype(str(ui/'Type'/'BackbeatSans.ttf'),sz)
def snap(k):
 if isinstance(k,int):return raw/f'F{k:04d}.png'
 if isinstance(k,Path):return k
 name='dual-'+k+'.png'
 return (proof/name if (proof/name).exists() else raw/name)
def grid(title,keys,name,w=704,n=2):
 gap=10;h=round(w*9/16)
 sheet=Image.new('RGB',(gap+(w+gap)*n,74+gap+(h+gap)*((len(keys)+n-1)//n)),ink)
 draw=ImageDraw.Draw(sheet)
 draw.text((18,33),title,font=font(31),anchor="lm",fill=cream)
 draw.text((sheet.width-26,33),'BACKBEAT    /    97.9   FM',font=font(22),fill=lime,anchor='rm')
 for j,k in enumerate(keys):
  img=Image.open(snap(k)).convert('RGB');assert img.width*9==img.height*16
  sheet.paste(img.resize((w,h),Image.Resampling.LANCZOS),(gap+(j%n)*(w+gap),74+j//n*(h+gap)))
 sheet.save(dst/(name+'.jpg'),quality=94,subsampling=0)
def boards():
 pairs=['Alley-Platform','Harbor-Overpass','Rink-Dock','Mirror-Theater','Market-Ridge','Sail-Surf','Depot-Bloom']
 grid('逐日海岸    /    左为分路途中，右为选第二处后的地图',[v+'-'+k for k in pairs for v in ('fork','map')],'七对岔路',816)
 grid('母带工坊    /    选档、锁定与三人切台',['rank2','locked','studio','price','equipped','apai','mio','rinIdle'],'入口与三人')
 grid('弥音两拍、九局下半与凌换武    /    实际场景',['beat1','beat2','ninth','practice-gun','sheath-ready','notice-1280x720','pier','helio'],'战斗增量')
 grid('巡演复盘    /    原压印、第二页和留票',['win-1','win-2','ending2','crate2','defeat','pier-map'],'翻页与结局')
 grid('同一场景取帧    /    左为返工前，右为本次',[j for k in ['rank','studio','rin','fork-Depot-Bloom','map-Market-Ridge','dawn'] for j in (old/('dual-'+k+'.png'),k)],'同场景前后',688)
 grid('开播与过海    /    连续操作中抽帧',[341,345,349,355,359,363,366,370,478,482,485,490,496,501,507,514],'确认与过海',464,4)
 grid('工坊焦点    /    左为当前输入，右为单独采样的待接片段',['gate','sample-air-studio'],'工坊焦点待接',774)
 labels=['背拍','底鼓','连谱','界外','轮舞','扫街','残刃','曳光','快匣','收鞘']
 sheet=Image.new('RGB',(1560,850),ink);d=ImageDraw.Draw(sheet)
 d.text((38,53),'唱片 22–31    /    逐日海岸',font=font(36),fill=cream,anchor='lm')
 d.text((1520,52),'BACKBEAT    /    97.9   FM',font=font(26),fill=lime,anchor='rm')
 for j,t in enumerate(labels):
  img=Image.open(ui/'Art'/f'Disc{22+j}.png').convert('RGBA').resize((270,270),Image.Resampling.LANCZOS)
  x=178+j%5*301;y=115+j//5*360
  sheet.paste(img,(x-135,y),img);d.text((x,y+303),f'{22+j}   {t}',font=font(30),anchor='mm',fill=cyan if j<4 else cream)
 sheet.save(dst/'十张新盘.jpg',quality=96,subsampling=0)
def render():
 ff=imageio_ffmpeg.get_ffmpeg_exe()
 def run(args):subprocess.run([ff,'-loglevel','error','-y']+args,check=True)
 def export(inputs,name,rate,num):
  path=dst/(name+'.mp4')
  run(inputs+(['-an'] if rate==30 else [])+['-c:v','libx264','-threads','5','-preset','fast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(path)])
  run(['-i',str(path),'-f','null','-'])
  frames,duration=imageio_ffmpeg.count_frames_and_secs(str(path))
  print(name,frames,duration,flush=True)
  assert frames==num
 if 'sound-only' not in sys.argv and len(list(raw.glob('F????.png')))==663:
  export(['-framerate','30','-i',str(raw/'F%04d.png')],'工坊与回拨-连续输入',30,663)
 f=out/'SoundFilm';audio=f/'entry.f32'
 if audio.exists():
  num=len(list(f.glob('shot????.jpg')));wave=np.fromfile(audio,np.float32)
  print('source:',num,len(wave),np.max(abs(wave)),np.mean(wave**2)**.5,flush=True)
  assert num==1671 and abs(len(wave)-num*1600)<3200 and np.isfinite(wave).all() and np.max(abs(wave))>0
  export(['-framerate','60','-i',str(f/'shot%04d.jpg'),'-f','f32le','-ar','48000','-ac','2','-i',str(audio),'-c:a','aac','-b:a','256k','-af','apad=whole_len=1336800,volume=-2dB,afade=t=out:st=27.55:d=0.30'],'逐日海岸-增量实机',60,num)
if __name__=='__main__':
 if 'render' in sys.argv:render()
 else:boards()
