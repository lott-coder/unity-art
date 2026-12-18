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
('深夜开场','阿拍   /   弥音   /   凌',yellow),
('刀与枪','左   收刀拔枪再切回       右   收枪拔刀再切回',blue),
('命中换武器','左   刀 JJ  →  I  →  枪 JJ  →  I  →  刀 U       右   挑空追跳后双射',blue),
('滑步与追击','左   滑斩  ·  回身聚怪       右   滑射  ·  扫射       最后同接 KJK',blue),
('弥音听拍','左   J  →  挑月  →  落星       右   LJ  →  横扫  →  回旋',orange),
('母带工坊','倒钩   /   线驱   /   穿云',paper),
('踏步加重','左   落槌与过载       中   满蓄横挥       右   正拍全垒打',orange),
('街区合围','两侧轮换  08   15   22   29       本人压地  46',yellow),
('九局下半','左   普通       右   正拍       10  颠起    34 – 51  锁拍    58  挥出',orange),
('刀枪协奏','06   12   18  连射       35  穿斩       左   回刀       右   对空后回枪',blue),
('胜场','三人谢幕',paper)]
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
 d.text((1242,35),f'BACKBEAT   /   {i+1:02}   +   {t:02} F',font=M,anchor='ra',fill=col)
 d.rectangle((0,608,1279,719),fill=(12,10,36,240))
 d.text((41,623),brief,font=S,fill=paper)
 d.text((40,669),'Unity  原生片排演     /     人物与影子独立取样     /     未加入战斗判定、停顿和外置打击特效',font=T,fill='#bfb5d7')
 d.text((1244,665),'60 FPS',font=M,anchor='ra',fill=col)
 d.rectangle((0,714,round(1279*(t+1)/length[i]),719),fill=col)
 return im
out=dest/'三人动作.mp4'
writer=ff.write_frames(str(out),(1280,720),fps=60,codec='libx264',quality=None,output_params=['-crf','16','-preset','veryfast','-movflags','+faststart'])
writer.send(None)
for i,n in enumerate(length):
 for t in range(n):
  writer.send(mark(i,t).tobytes())
writer.close()
reader=ff.read_frames(str(out));meta=next(reader)
n=0;still=[(0,31),(2,44),(4,50),(5,28),(6,50),(7,29),(8,58),(9,35)]
board=Image.new('RGB',(1280,8*319),ink)
for frame in reader:
 for j,(i,t) in enumerate(still):
  if n!=sum(length[:i])+t:continue
  im=Image.frombytes('RGB',(1280,720),frame)
  y=319*j
  board.paste(im.crop((0,241,1280,515)),(0,y+43))
  d=ImageDraw.Draw(board)
  d.text((34,y+5),score[i][0],font=S,fill=score[i][2])
  d.text((1244,y+11),f'{i+1:02}    /    {t:02} F',font=M,fill=paper,anchor='ra')
 n+=1
assert n==sum(length) and meta['fps']==60 and meta['size']==(1280,720)
print(n,'frames',meta['size'],meta['fps'])
board.save(dest/'合排.jpg',quality=95,subsampling=0)

