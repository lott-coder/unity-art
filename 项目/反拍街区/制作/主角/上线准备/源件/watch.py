"""Edit original 720p frames, never composite new actor poses onto the screen."""
from readplay import *
from PIL import Image, ImageFont, ImageDraw
import imageio_ffmpeg as ff
font=lambda n:ImageFont.truetype('msyhbd.ttc',n)
mono=lambda n:ImageFont.truetype('consolab.ttf',n)
f=font(29);s=font(19);l=mono(22);a=font(22)
ice='#9eefff';gold='#ffbf38';lime='#d4ff42';white='#fff6df'
score=[
 ('RinChain','刀枪切换','刀 JJ   /   I 托住   /   枪 JJ   /   I 斜挑   /   刀 U'),
 ('RinLeap','空中取消','挑空追跳    空 J 换枪双射    空中补枪后击落'),
 ('RinFreeAir','空中收拔','无命中时收刀与拔枪    同一跳中切回'),
 ('MioFirst','弥音  ·  起拍','J 后第 14 帧按 K    挑月后第 13 帧再按 K'),
 ('MioLast','弥音  ·  末拍','J 后第 30 帧按 K    挑月后第 28 帧再按 K'),
 ('MioSpin','快速横扫','提前按 K 先横扫    续拍按 J 回旋'),
 ('MioAirSpin','追身回旋','踩中两拍    抬腕追上浮空目标'),
 ('MioDash','滑入挑月','LJ 后第 30 帧按 K    挑月后再等 20 帧接落星'),
 ('ApaiAlt','倒钩','阿拍    J K K    后翻勾起'),
 ('MioAlt','线驱','弥音    J K K    跳起横挥'),
 ('RinAlt','穿云','凌    刀 J J K    穿身再转腕'),
 ('ApaiHeavy','落槌','第 14 帧砸实    额外停留 5 帧'),
 ('MioCharge','正拍满蓄','放棒后第 7 帧打实    额外停留 7 帧'),
 ('MioLate','满蓄','错过正拍后释放    对照随挥与收势'),
 ('ApaiShow','街区合围','两侧交替夹收    第 46 帧本人压地'),
 ('ApaiBoss','街区合围  /  折光','站地硬扛    第三拍破势    本人收尾'),
 ('MioMiss','九局下半','未复按 O    仍然完整挥出'),
 ('MioShow','九局下半  /  锁拍','锁拍窗口 34 – 51    第 58 帧对空长打'),
 ('MioBoss','九局下半  /  折光','硬扛时棒头走胸口高度'),
 ('RinShow','刀枪协奏','标记后三次枪响    第 35 帧穿斩    回刀'),
 ('RinGunBoss','刀枪协奏  /  折光','以双枪起手    收刀后回到枪姿'),
 ('RinPop','刀枪协奏  /  追身','上挑后开启演出    浮空末斩')]
def pic(p,key,t):return Image.open(p/key/f'{t:03}.jpg').convert('RGB')
def proof():
 before=folder.parent/'Earlier';after=folder.parent/'OldClock'
 pairs=[('RinChain',85,'踏斩'),('MioDrop',78,'落星'),('MioAirSpin',65,'回旋'),('MioAlt',67,'线驱'),('ApaiShow',56,'压地')]
 board=Image.new('RGB',(1240,5*360+85),'#14132a')
 d=ImageDraw.Draw(board);d.text((27,19),'首测   /   实际选片',fill=white,font=f);d.text((644,19),'复测   /   同行动帧',fill=ice,font=f)
 for i,(k,t,name) in enumerate(pairs):
  for j,p in enumerate([before,after]):
   tile=pic(p,k,t).crop((338,155,950,510))
   x,y=j*620,i*360+80
   board.paste(tile,(x,y))
   d.rectangle((x+8,y+7,x+161,y+47),fill='#161331')
   d.text((x+18,y+11),name+'   F '+str(t),font=a,fill=gold if not j else ice)
 board.save(dest/'高位实测.jpg',quality=96,subsampling=0)
def run():
 assert len(data)>=33
 writer=ff.write_frames(str(dest/'三人实战.mp4'),(1280,720),fps=60,codec='libx264',quality=None,output_params=['-crf','17','-preset','veryfast','-movflags','+faststart'])
 writer.send(None)
 count=0
 for idx,(k,title,detail) in enumerate(score):
  color=gold if k.startswith('Mio') else ice if k.startswith('Rin') else lime
  for t,r in enumerate(data[k]):
   if t<6:continue
   im=pic(folder,k,t)
   d=ImageDraw.Draw(im,'RGBA')
   d.rectangle((0,0,1279,79),fill=(15,12,37,239));d.rectangle((0,619,1279,719),fill=(15,12,37,241))
   d.polygon([(42,19),(55,19),(44,60),(31,60)],fill=color)
   d.text((74,15),title,font=f,fill=white)
   d.text((1240,25),f"{idx+1:02} / {len(score)}      {r['move']}   + {int(r['age']):02}",anchor='ra',font=l,fill=color)
   d.text((37,637),detail,font=a,fill=white)
   d.text((37,677),'Unity 独立 Play    /    固定站位起手    /    按原战斗时钟播放    /    60 Hz',font=s,fill='#bdb4db')
   if int(r['beat'])>=0:
    n=int(r['beat']);part=2 if r['second']=='True' else 1
    hit=(13<=n<=28) if part==2 else (14<=n<=30)
    d.text((1234,643),f'第 {part} 拍      {n:02}',anchor='ra',font=a,fill=color if hit else white)
   elif r['lock']=='True':d.text((1234,643),'正拍已锁定',anchor='ra',font=a,fill=gold)
   elif r['held']=='True':d.text((1234,643),'接触停留',anchor='ra',font=a,fill=color)
   d.rectangle((0,715,round(1279*(t-5)/105),719),fill=color)
   writer.send(im.tobytes());count+=1
 writer.close()
 stream=ff.read_frames(str(dest/'三人实战.mp4'));meta=next(stream)
 assert meta['fps']==60 and meta['size']==(1280,720) and sum(1 for _ in stream)==count
 print(count,'frames decoded')
if __name__=='__main__':proof();run()
