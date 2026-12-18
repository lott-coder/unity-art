"""Align eight combat excerpts by contact, using sprite names and stop frames captured from CastView."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg
from functools import lru_cache
import csv,sys
asset=Path(sys.argv[1])/'Assets'/'Backbeat'/'Art'/'Apai'
here=Path(__file__).resolve().parent
out=here.parent/'预览'
atlas=[Image.open(x).convert('RGBA') for x in sorted(asset.glob("Apai_*.png"))]
cells={s[1]:tuple(map(int,s[:1]+s[2:])) for s in csv.reader(open(here/'sprites.tsv'),delimiter='\t')}
rows=list(csv.DictReader(open(out/'Take.tsv',encoding='utf-8-sig'),delimiter='\t'))
takes=[[r for r in rows if int(r['take'])==k] for k in range(10)]
clips=[(5,'Jab','J','刺拳'),(6,'Hammer','U','落槌'),(0,'RushPunch','L J','抢拍'),(9,'Scoop','L K','抄底'),(1,'AirLeft','J','空中前踢'),(7,'Slam','K','脚砸'),(1,'Bounce','J J K','跟砸'),(3,'AirHammer','U','空中落槌')]
white='#fff9eb';acid='#d6fc21';cyan='#59eef9';lilac='#aba5cb';bg='#131026'
title=ImageFont.truetype('msyhbd.ttc',27);label=ImageFont.truetype('msyhbd.ttc',22)
notes=ImageFont.truetype('msyh.ttc',17);mono=ImageFont.truetype('consolab.ttf',22)
@lru_cache(None)
def cell(name):
 j,x,y,w,h,ax,ay=cells[name]
 tex=atlas[j];im=tex.crop((x,tex.height-y-h,x+w,tex.height-y))
 return im.resize((round(w*.6),round(h*.6)),Image.Resampling.LANCZOS),round(ax*.6),round((h-ay)*.6)
def render(t,speed):
 im=Image.new("RGB",(1280,720),bg);pen=ImageDraw.Draw(im)
 pen.text((21,14),'阿拍   /   接触姿势',font=title,fill=white)
 pen.text((361,23),'战斗逐帧取样    ·    脚点固定    ·    保留停顿    ·    720p 原尺寸',font=notes,fill=lilac)
 pen.text((1100,21),f'1/{speed} x   {t:+03} F' if speed>1 else f'1 x     {t:+03} F',font=mono,fill=cyan)
 for j,(k,a,keys,cn) in enumerate(clips):
  x=(j%4)*320;y=70+(j//4)*305
  c=cyan if j>=4 else acid
  stream=takes[k]
  anchor=next(int(r['frame']) for r in stream if r['cues']=='Hit.'+a)
  line=stream[min(max(0,anchor+t),len(stream)-1)]
  hold=int(line['freeze'])>0 and line['move']==a
  pen.rectangle((x+7,y,x+313,y+297),fill='#2a2a47' if hold else '#211d36')
  pen.rectangle((x+7,y,x+313,y+2),fill=c if hold else '#393650')
  pen.text((x+24,y+18),cn,font=label,fill=white)
  pen.text((x+291,y+21),keys,font=mono,fill=c,anchor='ra')
  Y=y+229
  if j<4:pen.line((x+30,Y,x+290,Y),fill='#5b557b')
  cel,ax,ay=cell(line['sprite'])
  im.paste(cel,(x+141-ax,Y-ay),cel)
  caption='停顿' if hold else '出招' if anchor+t<anchor else '继续'
  if hold:pen.text((x+21,y+259),caption,font=notes,fill=c)
  pen.text((x+292,y+257),f"{a.upper()}   {int(line['age']):02} F" if line['move']==a else '...',font=mono,fill=lilac,anchor='ra')
 pen.text((21,682),'BACKBEAT   /   A-PAI     +     60 HZ',font=mono,fill=white)
 pen.text((811,685),'四组地面、四组空中动作，按命中瞬间对齐',font=notes,fill=lilac)
 return im
def run():
 dest=out/'拳脚对拍.mp4'
 w=imageio_ffmpeg.write_frames(str(dest),(1280,720),fps=60,codec='libx264',pix_fmt_out='yuv420p',quality=8,output_params=['-preset','veryfast','-movflags','+faststart']);w.send(None)
 n=0
 for speed in [1,1,4,4,1,1]:
  for t in range(-15,33):
   b=render(t,speed).tobytes()
   for q in range(speed):w.send(b);n+=1
 w.close()
 render(0,1).save(out/'拳脚对拍.png')
 assert imageio_ffmpeg.count_frames_and_secs(str(dest))[0]==n
 print(n)
if __name__=='__main__':run()
