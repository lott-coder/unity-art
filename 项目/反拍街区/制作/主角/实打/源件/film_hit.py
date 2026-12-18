"""Side by side, native scale. Output frames always advance by one 60 Hz simulation tick."""
from verify_play import *
from functools import lru_cache
import imageio_ffmpeg as ff
paper='#fff5db';dull='#b4b5cd';ink='#111024';grey='#29283e';rose='#ff79c7'
heroes={'A':('阿拍','#cfff35'),'M':('弥音','#ffba37'),'R':('凌','#89e2ff')}
@lru_cache(None)
def font(pt,mono=False):return ImageFont.truetype('consolab.ttf' if mono else 'msyhbd.ttc',pt)
cases=[
('AJJU','刺拳   →   回肘   →   落槌'),('AFull','过载   /   满蓄重拳'),('ABreak','两次格挡   →   破防'),('AMiss','落槌挥空'),
('MJJ','握柄短打   →   回抽'),('MBeatDrop','正拍挑月   →   落星'),('MBeatSpin','正拍挑月   →   回旋'),('MBeatReel','正拍挑月   →   反打'),('MSwing','横贯   /   地面实打'),('MBoss','横贯   /   折光硬扛'),('MFullBoss','正拍全垒打   /   折光破势'),('MLate','满蓄全垒打'),('MFull','满蓄正拍全垒打'),('MArcFull','满蓄正拍长虹'),
('RSwap','刀 JJ   →   I   →   枪 JJ   →   I   →   刀 U'),('RU','踏斩   /   地面实打'),('RFull','蓄锋   /   拔刀'),('RGunFull','蓄锋   /   并枪'),('RJump','空中重斩'),('RGunJump','空中双枪'),
('AHurtRear','背后受击'),('AAirHurt','空中失衡'),('MAirHurt','持棒受击'),('RAirHurt','持刀受击'),('RGunAirHurt','持枪受击'),
('AMatrix','万象分轨'),('MBatFinal','九局下半   /   正拍'),('MTriple','三垒连杀   /   正拍'),('MStars','星港本垒   /   正拍'),('RFlashGun','瞬狱回鞘   /   枪起枪收'),('RGrid','天幕裁线')]
def extra(seq):
 return [(int(r['f']),freeze(seq,int(r['f']),'hold'),freeze(seq,int(r['f']),'eHold'),cue(r)) for r in seq if cue(r)]
def movie():
 w=1344;h=624;pw=w//2;data=rows('New')
 path=dst/'实打同帧.mp4';writer=ff.write_frames(str(path),(w,h),fps=60,codec='libx264',pix_fmt_in='rgb24',pix_fmt_out='yuv420p',macro_block_size=1,output_params=['-crf','16','-preset','veryfast','-movflags','+faststart','-threads','4'],quality=None,ffmpeg_log_level='error')
 writer.send(None);index=['take\tstartFrame\tendFrame\tfps'];off=0
 for n,(key,title) in enumerate(cases,1):
  seq=data[key];name,tint=heroes[key[0]];events=extra(seq)
  base=Image.new('RGB',(w,h),ink);d=ImageDraw.Draw(base)
  d.text((22,9),f'{n:02} / {len(cases)}',font=font(21,True),fill=tint)
  d.text((129,5),name+'    '+title,font=font(23),fill=paper)
  d.text((w-21,12),'BACKBEAT    /    60 FPS    /    1.0x',font=font(19,True),fill=dull,anchor='ra')
  for i,(txt,color) in enumerate([('RC4    /    原角色动作',dull),('实打    /    更新后',tint)]):
   d.rectangle((i*pw,48,(i+1)*pw-1,88),fill=grey if i==0 else tint)
   d.text((i*pw+20,53),txt,font=font(20),fill=paper if not i else ink)
   d.text((i*pw+pw-21,55),'A' if not i else 'B',font=font(21,True),anchor='ra',fill=paper if not i else ink)
  d.text((22,580),'练习场实录     /     同一输入、敌方动作与停顿表',font=font(17),fill=dull)
  desc='   '.join(str(h) if h else '影' for _,h,e,c in events)
  if not events:summary='挥空    0 帧'
  elif any(not h for _,h,e,c in events):summary='分身命中时本体继续    /    尾击 +'+str(events[-1][1])+' 帧'
  else:summary='双方追加    '+desc+'    帧'
  d.text((22,545),summary,font=font(20),fill=tint)
  frames=seq[4:];index.append(f'{key}\t{off}\t{off+len(frames)-1}\t60')
  for r in frames:
   f=int(r['f']);board=base.copy()
   for i,roll in enumerate(['Old','New']):
    frame=still(roll,key,f);board.paste(frame.crop((84,0,756,450)),(i*pw,89))
   draw=ImageDraw.Draw(board);draw.line((pw,89,pw,538),fill=ink,width=3)
   draw.text((w-20,545),f"F{f:03}    {r['move'] if r['move']!='None' else r['phase']}    {int(r['age']):02}",font=font(21,True),anchor='ra',fill=paper)
   for t,duration,en,kind in events:
    if t<=f<=t+max(duration,en):
     flag={'Hit':'命中','TakeHit':'受击','Armored':'硬扛','Block':'格挡','Break':'破势' if key.endswith('Boss') else '破防'}[kind]
     txt=flag+'   '+('接触' if f==t else f'+{f-t} / {max(duration,en)}')
     draw.text((w-20,578),txt,font=font(18),anchor='ra',fill=tint)
   draw.rectangle((0,615,w-1,623),fill=grey)
   draw.rectangle((0,615,int((f-3)/len(frames)*w)-1,623),fill=tint)
   for t,duration,en,kind in events:
    x=int((t-4)/len(frames)*w);draw.rectangle((x,612,x+4,623),fill=paper)
   writer.send(board.tobytes());off+=1
 writer.close();(dst/'视频索引.tsv').write_text('\n'.join(index)+'\n')
 rd=ff.read_frames(str(path));meta=next(rd);assert meta['fps']==60 and meta['size']==(w,h)
 total=0
 for j,buf in enumerate(rd):
  if j in (8,48,229,733,1100,off-1):Image.frombytes('RGB',(w,h),buf).save(tmp.parent/('proof'+str(j)+'.jpg'),quality=94)
  total+=1
 assert off==total
 print('decoded',total,round(total/60,2),len(cases))
if __name__=='__main__':movie()
