from pathlib import Path
import os,subprocess,json,imageio_ffmpeg as ff
from itertools import repeat
source=Path(__file__).resolve().parents[1];folder=Path(os.environ['RAN_CACHE']);preview=source/'预览'
m=json.loads((folder/'model.json').read_text('utf8'))
chapters=[
 ('01   /   就位与风向','Intro Idle WalkF WalkF WalkB WalkB DashF DashB CrouchIn Crouch JumpStart Jump Land'),
 ('02   /   断雨','Charge Full FH Charge Feint Charge HitCharge'),
 ('03   /   站立六键','LP MP HP LK MK HK'),
 ('04   /   下段','CrouchIn CLP CMP CHP CLK CMK CHK'),
 ('05   /   空中','JLP JMP JHP JLK JMK JHK'),
 ('06   /   推摔与拆投','Throw Caught Tech'),
 ('07   /   断雨 · 点按','TapQL TapQM TapQH'),
 ('08   /   断雨 · 提前释放','Charge/17 QL Charge/22 QM Charge/31 QH'),
 ('09   /   断雨 · 满蓄','Charge Full/8 FL Charge Full/8 FM Charge Full/8 FH'),
 ('10   /   挑雷 · 退汐','DL DM DH BL BM BH'),
 ('11   /   防守与失衡','Guard GuardLow HitLight HitHeavy Fallen Rise Lose'),
 ('12   /   胜利','Win'),
 ('13   /   断雨 · 慢放','Charge Full/10 FH'),
]
zh=dict(zip('Intro Idle WalkF WalkB DashF DashB CrouchIn Crouch JumpStart Jump Land Guard GuardLow HitLight HitHeavy HitCharge Caught Tech Fallen Rise Lose Win Charge Full Feint'.split(),'开场 待机 前走 后走 前冲 后冲 蹲下 蹲姿 离地 腾空 落地 站防 蹲防 轻受击 重受击 蓄势被抢断 被抓 拆投 击倒 起身 败北 取胜 纳刀 锁鞘 佯收'.split()))
ass=r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Big,Microsoft YaHei,32,&H00342911,&H00000000,&H00000000,&H00000000,-1,0,0,0,100,100,1,0,1,0,0,7,42,42,25,1
Style: Mid,Microsoft YaHei,24,&H00342911,&H00000000,&H00000000,&H00000000,-1,0,0,0,100,100,1,0,1,0,0,9,42,42,31,1
Style: Tag,Microsoft YaHei,23,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,1,0,1,0,0,1,42,42,21,1
Style: Num,Consolas,21,&H00E2F4A2,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,1,0,1,0,0,3,42,42,22,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def time(f):
 a=round(f*100/60);return '0:%02d:%02d.%02d'%(a//6000,a//100%60,a%100)
def label(style,t,s,e):return f'Dialogue: 0,{time(s)},{time(e)},{style},,0,0,0,,{t}\n'
stream=[];used=set()
for j,(title,s) in enumerate(chapters):
 begin=len(stream)
 for code in s.split():
  name=code.split('/')[0];n,zhname=m['info'][name];k=5 if j==12 else 1
  if '/' in code:n=int(code.split('/')[1])
  start=len(stream);used.add(name)
  for f in range(n):
   stream.extend(repeat(folder/'reel'/('%s%03d.png'%(name,f)),k))
  ass+=label('Tag',f'{name}    /    {zhname or zh.get(name,name)}',start,len(stream))
  event=m['hits'].get(name)
  ass+=label('Num',('20%    ' if k==5 else '1x    ')+('F%02d - %02d      '%tuple(event[:2]) if event else '')+'60 FPS  /  UNITY',start,len(stream))
 ass+=label('Mid',title,begin,len(stream))
ass+=label('Big','暴风警报    /    岚     RAN',0,len(stream))
(folder/'titles.ass').write_text(ass,encoding='utf-8-sig')
assert used==set(m['info'])
print(len(stream),'frames',len(stream)/60,'s')
cmd=[ff.get_ffmpeg_exe(),'-loglevel','error','-y','-framerate','60','-f','image2pipe','-vcodec','png','-i','-','-vf','drawbox=x=0:y=654:w=iw:h=66:color=0x112533:t=fill,drawbox=x=0:y=654:w=15:h=66:color=0x00EDDD:t=fill,ass=titles.ass','-an','-vcodec','libx264','-crf','15','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart',str(preview/'Ran.mp4')]
proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,cwd=folder)
for p in stream:proc.stdin.write(p.read_bytes())
proc.stdin.close()
assert proc.wait()==0

