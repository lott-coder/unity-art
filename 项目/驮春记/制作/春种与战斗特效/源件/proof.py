from pathlib import Path
import shutil,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageOps
src=Path(sys.argv[1]);f=src/'frames';p=Path(__file__).resolve().parent.parent/'预览'
ff=next((src/'lib/imageio_ffmpeg/binaries').glob('ffmpeg*.exe'))
bg='#142c30'; gold='#eebd78'; ivory='#fff1d7'; mint='#91d5be'
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
def txt(a,x,y,s,n=27,clr=ivory): ImageDraw.Draw(a).text((x,y),s,font=font(n),fill=clr)
def fetch(k):
 if str(k).startswith('first'):return Image.open(p/(k.replace('first','Gone')+'.png')).convert('RGB')
 return Image.open(f/('F%04d.jpg'%k if isinstance(k,int) else k+'.png')).convert('RGB')
def place(a,k,x,y,w,h):
 im=fetch(k);im.thumbnail((w,h),Image.Resampling.LANCZOS);a.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
def page(w,h,title,sub):
 a=Image.new('RGB',(w,h),bg)
 txt(a,42,24,title,44);txt(a,44,96,sub,25,mint)
 ImageDraw.Draw(a).line((42,153,w-42,153),gold,width=2)
 return a
def matrix(name,heading,note,items,n,w=640,h=360):
 a=page(n*(w+19)+67,180+(h+70)*((len(items)+n-1)//n),heading,note)
 for i,(k,s)in enumerate(items):
  x=43+i%n*(w+19);y=177+i//n*(h+70)
  place(a,k,x,y,w,h);txt(a,x,y+h+11,s,22,gold)
 a.save(p/name,quality=96)
matrix('归种.jpg','交给满满   /   杏核的最后一段路','Unity 近景采样    ·    青禾 ReturnSeed 使用原动作，离手后以同一网格续接。', [('InHand','动作 3.06 秒    手中原件'),('InFlight','动作 3.08 秒    已交到特效'),('Above','动作 3.68 秒    核与花瓣分离'),(675,'满满站起    老杏与镇面上空同时见花')],2,807,454)
matrix('回线与危险.jpg','春种    /    谁会被回春穿过','青绿杏花印指可命中者。地面按落脚点判定。壳獾横穿时，朱红锁向盖在暖地和回线上方。',[('Quiet','仅春种    两只在线内，右侧寒团在线外'),('InBattle','冲锋锁定    危险边缘在最上层'),('Less','关暖地    对照行动区留白'),('Solo','关回线    验证敌首花印独立可读')],2,842,474)
matrix('动作与反馈.jpg','拂花与入霜    /    受击不等于破壳','前三格对齐各段 31% 进度。后两排为独立事件采样，鹿的余拍只在真正破壳时撤下。', [('Brush1','试探    挥掌后 105 毫秒'),('Brush2','换侧    挥掌后 105 毫秒'),('Brush3','双掌    出手后 161 毫秒'),('Contact','普通接触    短金星'),('Peel','壳层削减    裂纹与第二扑同时可见'),('Break','真正中断    外崩、内露花瓣'),('Recoat','覆壳    霜片内收'),('Purify','净化    枝条复苏，霜解花升'),(452,'桥上新枝跟随桥面向前')],3,624,351)
matrix('杏枝实模.jpg','杏枝    /    五瓣、红萼与侧枝','按同一单位对照正侧背。草模之后减弱花瓣纵纹，留出花芯与叶脉间的距离。',[('Twig0','正面'),('Twig90','侧面'),('Twig180','背面'),('Pit','花托与核    暖地中心近景')],2,716,450)
a=page(1862,2015,'霜迹    /    预警、锁定和兑现','依次为圆头路径、落冰、实心震圈、外圈封冻。最右侧鹿的位置偏离场心，牙尖指向危险侧。')
for i,(k,s) in enumerate([('Track','01   跟随    断缘和一重箭'),('Lock','02   锁定    连续外沿和双箭'),('Strike','03   实击    冰蓝反白，消失时清场')]):
 txt(a,43,171+609*i,s,24,gold);place(a,'Warnings'+k,43,217+609*i,1776,544)
a.save(p/'预警三态.jpg',quality=96)
matrix('裁切复验.jpg','失效与贴墙    /    只保留实际范围','锁定时裁到战场和墙面。固定机位回查最后生效帧与结束时刻，单独核对扫过的内环。',[('Wall','左侧弧线是场地裁切，右侧是墙面'),('Band','鹿锁定后偏心 8.36 米，贴墙一侧无红区'),('firstIce','落冰初版    结束帧有残圈'),('firstShock','震圈初版    结束帧有残圈'),('Live','路径    进度 99.9%'),('Gone','路径    进度 100%')],2,670,335)
for source,k in [('InBattle','杏溪埠.png'),('Rule','回线边界.png'),('Haven','外圈封冻.png'),('Edge','脚点.png')]:shutil.copy2(f/(source+'.png'),p/k)
for source in ('audit.txt','manifest.csv','playproof/proof.txt','playproof/play.png'):shutil.copy2(src/source,p)
for k in ('Blank','Radius','Zero','Warm0','Warm4','Wall','Band','Plain','Gone','Live','GoneIce','GoneShock','GoneFreeze','Twig0','Peel','Brush3','Awake','Boundary'):
 (p/'复验').mkdir(exist_ok=True);shutil.copy2(f/(k+'.png'),p/'复验')
segments=[(0,120,'杏溪埠    /    亮花印的敌人可穿过，按下回春即结算'),(120,165,'拂花    /    三段渐强'),(165,244,'霜冠鹿    /    第一扑只裂壳，第二扑继续'),(244,327,'反馈分件    /    破壳、覆壳、净化    ·    事件间隔压缩'),(327,441,'冻星台    /    贴近鹿避开外圈'),(817,922,'落点与实心震圈    /    跟随、锁定、生效'),(712,817,'近景分件    /    可用、饮茶、短闪、拾物'),(441,486,'枯根    /    花桥接到对岸'),(922,988,'净化之后    /    收回春脉'),(486,608,'青禾    /    托起最后一颗杏核'),(608,712,'归春    /    满满醒来')]
proc=subprocess.Popen([str(ff),'-v','error','-y','-f','rawvideo','-s','1152x720','-pix_fmt','rgb24','-framerate','30','-i','pipe:0','-pix_fmt','yuv420p','-c:v','libx264','-crf','16','-preset','veryfast','-movflags','+faststart',str(p/'春种与战斗特效.mp4')],stdin=subprocess.PIPE)
for x,y,note in segments:
 frame=Image.new('RGB',(1152,720),bg);txt(frame,29,665,note,23);txt(frame,890,668,'驮春记    /    特效分镜',20,mint)
 for i in range(x,y):
  frame.paste(fetch(i));proc.stdin.write(frame.tobytes())
proc.stdin.close();assert proc.wait()==0
subprocess.run([str(ff),'-v','error','-i',str(p/'春种与战斗特效.mp4'),'-f','null','-'],check=True)

