from film_hit import *
from PIL import ImageDraw
def compare_stills(name,title,items):
 w=1368;top=127;h=308;im=Image.new('RGB',(w,top+len(items)*h+47),ink);d=ImageDraw.Draw(im)
 d.text((27,14),title,font=font(31),fill=paper)
 d.text((w-21,27),'BACKBEAT   /   PLAY   /   60 HZ',anchor='ra',font=font(19,True),fill=dull)
 for i,label in enumerate(['RC4 动作   /   接触','新动作   /   接触','新动作   /   恢复第一帧']):
  d.text((196+i*389,78),label,font=font(21),fill=paper if i!=1 else '#ffbd35')
 data=rows('New')
 for n,(k,hitnum,txt,vx,vy) in enumerate(items):
  y=top+n*h;name_,tint=heroes[k[0]];events=extra(data[k])
  t,hp,ep,kind=events[hitnum]
  d.line((18,y-4,w-20,y-4),grey,2)
  d.text((20,y+24),name_,font=font(20),fill=dull);d.text((20,y+67),txt,font=font(22),fill=tint)
  d.text((20,y+133),f'+{hp} 帧',font=font(25),fill=paper)
  d.text((20,y+182),k,font=font(18,True),fill=dull)
  for i,(roll,f) in enumerate([('Old',t),('New',t),('New',t+hp+1)]):
   x=193+i*389
   im.paste(still(roll,k,f).crop((vx,vy,vx+384,vy+298)),(x,y))
   d.rectangle((x+6,y+5,x+71,y+33),fill=ink);d.text((x+15,y+7),f'F{f:03}',font=font(19,True),fill=paper if i!=1 else tint)
 d.text((23,top+h*len(items)+6),'同一输入与新版命中停顿。F 是本段录像帧号。双方保持接触格后，在下一行动帧继续发力。',font=font(16),fill=dull)
 im.save(dst/(name+'.jpg'),quality=96,subsampling=0)
if __name__=='__main__':
 compare_stills('接触与通过','拳、棒、刃   /   从触点继续发力',[('AJJU',2,'落槌',206,64),('MBeatDrop',1,'正拍挑月',213,60),('MSwing',0,'横贯',181,65),('MArcFull',0,'满蓄长虹',208,65),('RFull',0,'蓄锋拔刀',213,65),('RJump',0,'空中重斩',202,23)])
 compare_stills('角色受力','出手与受击   /   双方一起承力',[('ABreak',2,'破防侧踹',198,65),('MBoss',0,'折光硬扛',206,63),('MFullBoss',0,'折光破势',206,63),('AAirHurt',0,'空中受击',190,46),('MAirHurt',0,'空中受击',190,46),('RGunAirHurt',0,'双枪受击',190,46)])
