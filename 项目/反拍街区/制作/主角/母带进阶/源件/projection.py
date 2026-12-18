"""Score and check the 60 Hz Unity camera rehearsal. Does not reconstruct combat."""
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg as ff
from pathlib import Path
import csv,sys,shutil
dest=Path(__file__).resolve().parents[1]/'预览'
room=Path(sys.argv[1])/'Room'
font=lambda n:ImageFont.truetype("C:/Windows/Fonts/msyhbd.ttc",n)
mono=lambda n:ImageFont.truetype("C:/Windows/Fonts/consolab.ttf",n)
yellow='#d0ff37';orange='#ffb629';blue='#94ebff';paper='#fff5db';ink='#10102b'
score=[
('母带进阶   /   阿拍   弥音   凌','三人替招与新终场      01 – 09   夜街对练      10 – 21   海岸终场',paper),
('阿拍   /   钻拍与裂轨','左   LJ 钻拍 → J → J → U 拔山      右   K → J → K 裂轨',yellow),
('弥音   /   抢垒与反打','左   LJ 抢垒 → 正拍挑月 → 高位反打      右   J → 横扫 → 地面反打',orange),
('凌   /   逆行与浮标','左   刀逆行 → JJ → 破军      右   枪逆行 → JJ → 浮标',blue),
('凌   /   破军','左   翻身追斩高位目标      右   贴近并枪破甲',blue),
('三人   /   空中重击','流陨   ·   旋身膝砸                 流星棒   ·   双手扣棒                 断桥   ·   翻腕俯斩',paper),
('弥音   /   长虹','普通上挑                         满蓄上挑                         满蓄正拍',orange),
('凌   /   蓄锋','蓄满拔刀                         高位拔斩                         双枪贯线                32 帧蓄满',blue),
('凌   /   提前放开','刀破军                             枪破军                             空中双枪断桥',blue),
('阿拍   /   双面压片','12  向内撞夹      22  反向交错      38  挑起',yellow),
('阿拍   /   双面压片','左   对地出拳      右   腾身追上浮空目标',yellow),
('阿拍   /   万象分轨','10   19   28   37  发出手令      55  倒立砸盘',yellow),
('阿拍   /   万象分轨','左   贴地收腿      右   凌空下压',yellow),
('弥音   /   三垒连杀','左   常规      右   第 38 帧锁拍      正拍窗口 24 – 38      第 44 帧收棒击出',orange),
('弥音   /   三垒连杀   ·   高位','左   常规追身      右   最后一刻锁拍后全力追身',orange),
('弥音   /   星港本垒','左   常规      右   第 39 帧锁拍      正拍窗口 26 – 39      第 42、58 帧加强',orange),
('弥音   /   星港本垒   ·   高位','左   常规追身      右   最后一刻锁拍后全力追身',orange),
('凌   /   瞬狱回鞘','左   刀起回刀        右   枪起回枪                07   15   24   39',blue),
('凌   /   天幕裁线','左   刀起回刀        右   枪起回枪                07   14   21   31   51',blue),
('凌   /   瞬狱回鞘   ·   高位','左   对空追身后回刀        右   对空追身后回枪',blue),
('凌   /   天幕裁线   ·   高位','左   对空追身后回刀        右   对空追身后回枪',blue)]
rows=list(csv.DictReader((room/'Room.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
shutil.copyfile(room/'Room.tsv',dest/'排演.tsv')
length=[max(int(r['frame']) for r in rows if int(r['part'])==i)+1 for i in range(len(score))]
F=font(34);S=font(23);M=mono(23);T=font(18)
def mark(i,t):
 im=Image.open(room/f'{i:02}_{t:03}.jpg').convert('RGB')
 d=ImageDraw.Draw(im,'RGBA');title,brief,col=score[i]
 d.rectangle((0,0,1279,89),fill=(12,10,36,237))
 d.polygon([(42,24),(54,24),(43,69),(31,69)],fill=col)
 d.text((68,18),title,font=F,fill=paper)
 d.text((1242,35),f'BACKBEAT   /   {i+1:02}   +   {t+(15 if i==12 else 0):02} F',font=M,anchor='ra',fill=col)
 d.rectangle((0,608,1279,719),fill=(12,10,36,240))
 d.text((41,623),brief,font=S,fill=paper)
 d.text((40,669),'Unity  原生片排演     /     人物与影子独立取样     /     未加入战斗判定、停顿和外置打击特效',font=T,fill='#bfb5d7')
 d.text((1244,665),'60 FPS',font=M,anchor='ra',fill=col)
 d.rectangle((0,714,round(1279*(t+1)/length[i]),719),fill=col)
 return im
out=dest/'母带进阶.mp4'
writer=ff.write_frames(str(out),(1280,720),fps=60,codec='libx264',quality=None,output_params=['-crf','16','-preset','veryfast','-movflags','+faststart'])
writer.send(None)
for i,n in enumerate(length):
 for t in range(n):
  writer.send(mark(i,t).tobytes())
writer.close()
reader=ff.read_frames(str(out));meta=next(reader)
n=0;still=[(9,12),(11,46),(13,44),(15,42),(17,15),(20,51)]
board=Image.new('RGB',(1280,len(still)*406),ink)
for frame in reader:
 for j,(i,t) in enumerate(still):
  if n!=sum(length[:i])+t:continue
  im=Image.frombytes('RGB',(1280,720),frame)
  y=406*j
  board.paste(im.crop((0,155,1280,515)),(0,y+43))
  d=ImageDraw.Draw(board)
  d.text((34,y+5),score[i][0],font=S,fill=score[i][2])
  d.text((1244,y+11),f'{i+1:02}    /    {t+(15 if i==12 else 0):02} F',font=M,fill=paper,anchor='ra')
 n+=1
coverage={k.split('\t')[1]:int(k.split('\t')[2]) for k in (dest.parent/'源件/timings.tsv').read_text().splitlines()}
seen={r['clip'] for r in rows}
print('unseen',set(coverage)-seen)
assert not set(coverage)-seen
assert n==sum(length) and meta['fps']==60 and meta['size']==(1280,720)
print(n,'frames',meta['size'],meta['fps'])
board.save(dest/'海岸终场.jpg',quality=95,subsampling=0)

