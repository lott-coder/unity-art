"""Cut footage captured in Unity at 1:1. Added navigation captions do not enter the game."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys,csv
import imageio_ffmpeg
src=Path(sys.argv[1])
out=Path(__file__).resolve().parents[1]/'预览'
def rows(f):return list(csv.DictReader(open(f,encoding='utf-8-sig'),delimiter='\t'))
data=rows(src/'Take.tsv')
takes=[[r for r in data if int(r['take'])==k] for k in range(10)]
keys={'Kick':'K','Punch':'J','Jump':'SPACE','Slide':'L','Heavy':'U'}
labels=['回肘接落槌，抢拍追上踢起','弹地后抄底，追跳接空中落槌','落槌挥空，收拳回稳','空中落槌','纯滑步','刺拳接落槌','单按落槌','空中脚砸','贴近地面再落槌','抄底接追跳']
fr=ImageFont.truetype('msyhbd.ttc',28)
small=ImageFont.truetype('msyh.ttc',17)
mono=ImageFont.truetype('consolab.ttf',23)
ink='#110e24';lime='#d6fc21';cream='#fff9e9';cold='#55ecf3'
def frame(k,t,slow=1):
 im=Image.open(src/f'take{k}'/f'{t:03}.jpg').convert('RGB')
 d=ImageDraw.Draw(im)
 track=takes[k];line=track[t]
 d.polygon([(0,0),(522,0),(481,108),(0,108)],fill=ink)
 d.rectangle((0,0,8,107),fill=lime)
 d.text((29,12),labels[k],font=fr,fill=cream)
 left=31
 for tag in track:
  if tag['press']=='None':continue
  key=keys[tag['press']]
  d.text((left,64),key,font=mono,fill=lime if t>=int(tag['frame']) else '#8e85ad')
  left+=d.textlength(key,font=mono)+19
 d.rectangle((0,657,1280,719),fill=ink)
 d.rectangle((0,654,round((t+1)*1280/len(track)),657),fill=lime if slow==1 else cold)
 d.text((31,678),'BACKBEAT    /    A-PAI',font=mono,fill=cream)
 d.text((375,678),'Unity 独立战斗回放   ·   '+('原速' if slow==1 else '三分之一速度'),font=small,fill='#d1cbe9')
 tag=line['move'] if line['move']!='None' else 'Slide' if int(line['slide']) else 'Air' if float(line['Z']) else 'Ground'
 d.text((739,678),f"{tag.upper():>10}    {int(line['combo']):02} HIT    {t:03} F",font=mono,fill=cold if int(line['freeze']) else lime)
 return im
def export():
 dest=out/'落槌与追击.mp4'
 write=imageio_ffmpeg.write_frames(str(dest),(1280,720),fps=60,codec='libx264',pix_fmt_out='yuv420p',quality=8,output_params=['-preset','veryfast','-movflags','+faststart'])
 write.send(None);n=0
 for k,speed,begin,end in [(k,1,0,len(takes[k])) for k in [0,1,6,2,5,4,9,7,3,8]]+[(0,3,28,91),(1,3,85,162)]:
  print(k,n/60);assert all(int(v['frame'])==j for j,v in enumerate(takes[k]))
  for t in range(begin,end):
   buf=frame(k,t,speed).tobytes()
   for q in range(speed):write.send(buf);n+=1
 write.close()
 print(dest,n,n/60)
 assert imageio_ffmpeg.count_frames_and_secs(str(dest))[0]==n
 frame(0,50).save(out/'落槌命中.png')
def transitions():
 im=Image.new('RGB',(1600,652),ink);draw=ImageDraw.Draw(im)
 draw.text((20,14),'挑飞追跳后立即出脚',font=fr,fill=cream)
 draw.text((374,24),'UNITY   /   60 HZ    /   1280 x 720    /   1 : 1',font=mono,fill=cold)
 for i,(label,seq) in enumerate([('pre',[-106,-99,-106,11,11]),('post',[-106,-99,-65,-28,11])]):
  y=62+i*295
  row=Image.open(out/(label+'jump.jpg')).crop((0,0,1600,238))
  im.paste(row,(0,y))
  for j,(tick,angle) in enumerate(zip([45,52,53,54,56],seq)):
   draw.text((j*320+14,y+251),('调整前' if i==0 else '交付版') if j==0 else ('起跳' if j==1 else '出脚' if j==3 else ''),font=small,fill=cream if i==0 else lime)
   draw.text((j*320+114,y+251),f'{tick} F    {angle:4}°',font=mono,fill=cream if i==0 else lime)
 im.save(out/'追跳接脚.png')
if __name__=='__main__':
 transitions();export()
