from print_hit import *
from sheet import grid
from PIL import ImageDraw,ImageFont
navy='#111226';pale='#fff6de'
c={A:'#cfff3b',M:'#ffb62a',Rin:'#88e4ff'}
def font(sz):return ImageFont.truetype('msyhbd.ttc',sz)
def mono(sz):return ImageFont.truetype('consolab.ttf',sz)
def body(w,k,t,prior=False):
 d=orig[w,k][2] if prior else revised[w,k]
 return d[max(x for x in d if x<=t)]
def proof(title,name,seq):
 width=1424;rh=223;top=131
 board=Image.new('RGB',(width,top+rh*len(seq)+53),navy)
 d=ImageDraw.Draw(board)
 d.text((28,16),'BACKBEAT     /     '+title,font=font(31),fill=pale)
 d.text((1397,25),'60 HZ     /     CONTACT STUDY',font=mono(21),anchor='ra',fill='#b9b8da')
 for i,label in enumerate(['蓄势','原接触','新接触','恢复第一帧','继续送力']):
  d.text((309+245*i,80),label,font=font(21),anchor='ma',fill='#fff693' if i==2 else '#c0bfd4')
 for j,(w,k,label,t) in enumerate(seq):
  y=top+j*rh;shade=c[w]
  d.line((22,y,width-22,y),'#373656')
  d.rectangle((21,y+27,26,y+54),fill=shade)
  d.text((36,y+24),label,font=font(21),fill=shade)
  d.text((36,y+69),k,font=mono(16),fill='#d3d2e5')
  d.text((36,y+101),'F%02d'%t,font=mono(17),fill='#aaa9c3')
  seq2=[(max(0,t-1),False),(t,True),(t,False),(t+1,False),(t+2,False)]
  frames=[]
  for tick,prior in seq2:
   svg,pt=source(w,body(w,k,tick,prior))
   draw=raster(svg);l,u,r,b=draw.getbbox()
   frames.append((draw.crop((l,u,r,b)),l-pt[0],u-pt[1],tick))
  left=min(l for _,l,_,_ in frames);right=max(im.width+l for im,l,_,_ in frames)
  up=min(u for _,_,u,_ in frames);down=max(0,max(im.height+u for im,_,u,_ in frames))
  s=min(0.6,235/(right-left),180/(down-up))
  for i,(im,l,u,tick) in enumerate(frames):
   mid=309+i*245;ay=y+rh-33-round(down*s);ax=mid-round((left+right)*.5*s)
   if i==2:d.rounded_rectangle((mid-120,y+4,mid+120,y+rh-5),7,fill='#29243c')
   d.line((mid-116,ay,mid+116,ay),'#47405d')
   d.line((ax,ay,ax,ay+4),shade,2)
   im=im.resize((round(im.width*s),round(im.height*s)),Image.Resampling.LANCZOS)
   board.paste(im,(ax+round(l*s),ay+round(u*s)),im)
   d.text((mid,y+rh-26),'%02d'%tick,font=mono(16),fill=shade if i==2 else '#b3b3cf',anchor='ma')
 d.text((24,top+rh*len(seq)+10),'分层原画   /   同一行脚点和比例保持一致。数字为招式行动帧，命中停顿在接触格追加。',font=font(17),fill='#bebabf')
 board.save(home/'预览'/(name+'.png'))
if __name__=='__main__':
 grid([(Rin,k,t) for (w,k),ticks in hits.items() if w==Rin for t in ticks if 'Hurt' not in k and 'Final' not in k and 'Grid' not in k and 'Flash' not in k],'Rin',5,264,217,.59)
 proof('弥音   ·   棒头咬住再通过','棒头与支撑',[(M,'BatJabLive','握柄短打',5),(M,'BatBeatLive','正拍挑月',6),(M,'BatSwing','横贯',10),(M,'BatChargeLive','满蓄全垒打',7),(M,'BatChargeBeat','正拍全垒打',7),(M,'MArcFullBeat','正拍长虹',7)])
 proof('阿拍与凌   ·   触点和卸力','拳锋与刀锋',[(A,'Jab','刺拳',5),(A,'Elbow','回肘',6),(A,'HammerLive','落槌',14),(A,'DriveChargeLive','过载',7),(Rin,'BladeU','踏斩',12),(Rin,'RBladeFull','蓄锋拔刀',8),(Rin,'RGunFull','双枪蓄锋',8)])
