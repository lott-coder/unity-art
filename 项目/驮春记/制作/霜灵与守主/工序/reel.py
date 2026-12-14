from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys
from functools import lru_cache
from design import names
p=Path(sys.argv[1])/'film'
r=[(p/(str(i)+'.txt')).read_text(encoding='utf-8-sig').splitlines() for i in range(6)]
ch=['寒团','雪雀','壳獾','石背狛','断线鸢','霜冠鹿']
state=dict(Move='行进',Idle='观察',Ice='落冰',Shock='震圈',Pounce='扑击',FrostRing='外圈封冻',Dive='俯冲',Charge='直冲',Dissolve='消散',Crack='角裂',Break='破壳',Exposed='卸力',Wake='重新覆霜',Purify='净化',Free='回春',Hit='受击',Track='蓄势',Lock='锁定',Strike='兑现',Recover='收势')
def translate(c):
 return '  ·  '.join(state[w.rstrip('123')]+(w[-1] if w[-1].isdigit() else '') for w in c.split('_'))
@lru_cache(None)
def font(size):return ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',size)
def text(d,x,y,s,size,color='#efe9d4'):d.text((x,y),s,font=font(size),fill=color)
def get(i,k):
 k=min(k,len(r[i])-1);return Image.open(p/f'{i}_{k:04d}.jpg'),translate(r[i][k])
def sample(i,t):
 if t>=len(r[i]) and i>=3:t=len(r[i])-66+(t-len(r[i]))%66
 return get(i,t)
w=1776;h=664
def frame(j,t):
 out=Image.new('RGB',(w,h),'#142e37');d=ImageDraw.Draw(out)
 text(d,24,19,'驮春记    /    '+('霜灵' if not j else '守主'),32)
 text(d,1178,25,'Unity 独立样场    ·    原地片段    /    30 fps',23,'#c1c9c2')
 for idx in range(3):
  i=idx+j*3;pic,label=sample(i,t);x=16+584*idx
  out.paste(pic,(x,88));text(d,x+7,526,ch[i],34);text(d,x+136,530,label,25,'#ecc47e')
  d.line((x,600,x+571,600),'#456169',3);d.line((x,600,x+571*min(t/len(r[i]),1),600),'#e6b169',4)
 text(d,26,616,'锁定段轻震为带壳受击试样。落冰和两扑按拍分开，破壳截断余拍。',20,'#aac4bc')
 return out
if __name__=='__main__':
 proc=subprocess.Popen([sys.argv[2],'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-r','30','-s',f'{w}x{h}','-i','-','-c:v','libx264','-preset','fast','-threads','4','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','校验/Fauna.mp4'],stdin=subprocess.PIPE)
 for j in range(2):
  for k in range(len(r[2+j*3])):proc.stdin.write(frame(j,k).tobytes())
 proc.stdin.close();print(proc.wait())

