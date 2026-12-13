from pathlib import Path
import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
lab=Path(sys.argv[1])
work=Path(__file__).resolve().parents[1]
proof=work/'Proof'
fontdir=Path('C:/Windows/Fonts')
def font(size,bold=False):
    return ImageFont.truetype(str(fontdir/('msyhbd.ttc' if bold else 'msyh.ttc')),size)
def face(size):
    return ImageFont.truetype(str(fontdir/'consolab.ttf'),size)
navy='#101f34'; sky='#7ac2ce'; pearl='#fff2d2'; coral='#ff7440'; aqua='#57e8ce'
notes=[
('截击二连','白幕鲸 · 取片一次，间隔 550 毫秒返冲两次',coral),
('截出一格','白金切线 → 齿孔反弹 → 片盘收片',coral),
('青浪横扫','右侧出招 · 只闪不弹',aqua),
('脚下错帧','沿让位方向留三张底片',aqua),
('胶片鞭','侧机位 · 抽片命中左侧，重抽命中右侧',coral),
('承接力度','架盘格挡  /  普通命中  /  重击',pearl),
('破势','折断，向外崩开，再下坠',pearl),
('收片','绿光绕身回升 · 恢复',aqua),
('红片 · 灼印','投向右侧单体，片框烧穿','#ff6040'),
('蓝片 · 回流','命中左侧单体，回卷成盾','#79cbff'),
('黄片 · 漏光','一束横向铺开，两处独立落点','#ffce5e'),
('敌方演出','护持  /  首领转场 · 低机位',pearl)]
def title(d,y,text,sub):
    d.text((38,y),text,font=font(32,True),fill=pearl,anchor='lm')
    d.text((1524,y+2),sub,font=font(18),fill=sky,anchor='rm')
def movie():
    proc=subprocess.Popen([sys.argv[2],'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-an','-c:v','libx264','-threads','4','-preset','fast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(proof/'Splice.mp4')],stdin=subprocess.PIPE)
    total=sum(1 for f in (lab/'Frames').glob('*.jpg'))
    cnt=0
    for i,(name,desc,c) in enumerate(notes):
        frames=sorted((lab/'Frames').glob(f'{i:02}_*.jpg'))
        top=Image.new('RGB',(1280,66),navy);d=ImageDraw.Draw(top)
        d.rectangle((24,16,75,49),fill=c)
        d.text((50,33),f'{i+1:02}',font=face(24),fill=navy,anchor='mm')
        d.text((95,31),name,font=font(26,True),fill=pearl,anchor='lm')
        d.text((332,32),desc,font=font(19),fill='#b7d3dc',anchor='lm')
        speed='0.5 ×' if i in [1,3,6] else '1.0 ×'
        d.text((1246,32),speed,font=font(22,True),fill=c,anchor='rm')
        bot=Image.new('RGB',(1280,48),navy);d=ImageDraw.Draw(bot)
        d.text((27,23),'潮痕放映社    /    战斗特效独立样场',font=font(16),fill=sky,anchor='lm')
        d.text((1250,24),'UNITY   /   2021.3.29f1     •     60 FPS',font=face(17),fill=sky,anchor='rm')
        for j,f in enumerate(frames):
            frame=Image.open(f);frame.paste(top,(0,0));frame.paste(bot,(0,672))
            g=ImageDraw.Draw(frame)
            for k in range(12):
                x0=389+k*42
                g.rectangle((x0,692,x0+30,699),fill=sky if k<i else '#2b4356')
                if k==i:g.rectangle((x0,692,x0+int(30*(j+1)/len(frames)),699),fill=c)
            proc.stdin.write(frame.tobytes());cnt+=1
    proc.stdin.close()
    assert proc.wait()==0 and cnt==total
    print('Reel',cnt,cnt/60)
def sheet():
    plates=[
        ('EnemyTicket1','朱橙票痕',coral),('Parry0','左盘弹反',pearl),('Capture2','取片',coral),
        ('EnemySweep1','青浪横扫',aqua),('Dodge2','错帧闪避',aqua),('Break1','破势',pearl),
        ('RedMark1','红片灼印','#ff7658'),('BlueShield1','蓝片回流','#83d7ff'),('YellowSweep1','黄片漏光','#ffda6d')]
    page=Image.new('RGB',(1560,1148),navy);d=ImageDraw.Draw(page)
    title(d,53,'潮痕放映社   /   把来招剪进下一回合','战斗特效    ·    Unity 独立样场    /    01')
    for i,(stem,name,c) in enumerate(plates):
        x=36+(i%3)*500;y=104+(i//3)*341
        pic=Image.open(lab/'Captures'/(stem+'.png'))
        page.paste(pic.resize((488,275),Image.Resampling.LANCZOS),(x,y))
        d.rectangle((x,y+294,x+5,y+311),fill=c)
        d.text((x+16,y+300),name,font=font(19,True),fill=c,anchor='lm')
        d.text((x+482,y+302),stem[:-1],font=face(17),fill=sky,anchor='rm')
    page.save(proof/'Keyframes.png')
def compare():
    page=Image.new('RGB',(1560,1360),navy);d=ImageDraw.Draw(page)
    title(d,52,'连击   /   第一拍接触为零点','左偏 1.5 m   ·   高 1.82 m   ·   两拍相隔 550 ms')
    for i,t in enumerate([-84,0,56,152,342,385,505,550]):
        x=36+(i%2)*750;y=109+(i//2)*312
        pic=Image.open(lab/'Captures'/f'pair_main_{t}_0.png').crop((230,200,1690,732))
        page.paste(pic.resize((731,266),Image.Resampling.LANCZOS),(x,y))
        d.text((x+7,y+286),f'{t:+} ms',font=face(20),fill=aqua if t not in [0,550] else coral,anchor='lm')
        d.text((x+728,y+284),['第一拍来招','弹反与返冲','片盘取片','一格定影','第二次发射前','第二拍来招','第二拍将到','第二次弹反'][i],font=font(16),fill=pearl,anchor='rm')
    page.save(proof/'Pair.png')
if __name__=='__main__':
    sheet();compare();movie()

