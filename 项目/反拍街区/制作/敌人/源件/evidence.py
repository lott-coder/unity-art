"""Assemble unchanged Unity captures in logged order. No simulated poses or timing."""
import csv,sys,subprocess,re
from pathlib import Path
import imageio_ffmpeg
from PIL import Image,ImageDraw,ImageFont
out=Path(__file__).resolve().parents[1]/'预览/R02'
cache=Path(sys.argv[1])
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
font=lambda n: ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
main,detail,head=font(22),font(17),font(28)
fg,muted,red='#fff2df','#bcafcd','#ff5265'
def rows(name):
    return list(csv.DictReader((out/(name+'.tsv')).read_text(encoding='utf-8-sig').splitlines(),delimiter='\t'))
def pic(key,n):
    row=clips[key][n]
    assert int(row['frame'])==n
    f=cache/key/row['capture']
    im=Image.open(f).convert('RGB')
    assert im.size==(1280,720)
    return im
clips={k:rows(k)for k in ['Chase','AirHammer']}
assert len(clips['Chase'])==197 and len(clips['AirHammer'])==92
for k,ls in clips.items():
    assert [int(r['combo'])for i,r in enumerate(ls) if i and int(r['combo'])>int(ls[i-1]['combo'])]==list(range(1,12 if k=='Chase' else 5))
def movie():
    proc=subprocess.Popen([ffmpeg,'-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(out/'战斗驱动回放.mp4')],stdin=subprocess.PIPE)
    for speed in [1,3]:
        for k,ls in clips.items():
            for i,r in enumerate(ls):
                im=pic(k,i)
                d=ImageDraw.Draw(im)
                d.rectangle((0,647,1279,719),'#171327')
                d.rectangle((32,666,38,703),red)
                d.text((54,682),'原速' if speed==1 else '1/3 速度',fg,main,anchor='lm')
                d.text((193,682),'JJU   ›   LJ   ›   JJK   ›   空中 JJK   ›   LK' if k=='Chase' else 'JJK   ›   空中 U',fg,main,anchor='lm')
                d.text((1005,682),f"{int(r['combo']):02} 连击     /     f{i:03}",red,main,anchor='rm')
                d.text((1247,682),'Unity   ·   无特效回放',muted,detail,anchor='rm')
                proc.stdin.write(im.tobytes()*speed)
    proc.stdin.close()
    assert proc.wait()==0
def board():
    im=Image.new('RGB',(1280,1060),'#171327')
    d=ImageDraw.Draw(im)
    d.text((24,41),'落槌追身与空中砸落',fg,head,anchor='lm')
    d.text((1253,41),'UNITY     /     战斗驱动原画面截取      ·      60 Hz',muted,detail,anchor='rm')
    for n,(i,label,cy) in enumerate([(40,'落槌压身',403),(59,'退开失衡',403),(65,'抢拍追上',403),(149,'空中终结踢',294),(165,'触地反弹',403),(176,'低位捞回',403),(52,'空中落槌',347),(67,'向下砸',405),(68,'触地压身',403)]):
        key='Chase' if n<6 else 'AirHammer'
        x,y=22+(n%3)*415,80+(n//3)*325
        cx=int(640+72*float(clips[key][i]['x']))-55
        raw=pic(key,i)
        im.paste(raw.crop((cx-203,cy-134,cx+203,cy+134)),(x,y))
        d.text((x+2,y+290),label,fg,main,anchor='lm')
        d.text((x+402,y+290),('A' if n<6 else 'B')+f'    /    f{i:03}',red,detail,anchor='rm')
    im.save(out/'战斗定格.png')
    im=Image.new('RGB',(1280,718),'#171327')
    d=ImageDraw.Draw(im)
    d.text((25,42),'打中了，对手还会出招吗？',fg,head,anchor='lm')
    d.text((1249,42),'UNITY     /     预设起手后由战斗驱动      ·      60 Hz',muted,detail,anchor='rm')
    for n,(src,title,info) in enumerate([('Guard9','挡住','双箱合拢'),('Heavy5','硬扛','举箱未停'),('Guard44','破防','肘外翻'),('Feint5','假停','双指留拍'),('Second5','第二拍','继续蓄力'),('Broken5','破势','耳罩滑脱')]):
        x,y=22+(n%3)*415,73+(n//3)*317
        raw=Image.open(out/'Probes'/(src+'.png'))
        im.paste(raw.crop((45,27,451,295)),(x,y))
        d.text((x+2,y+290),title,fg,main,anchor='lm')
        d.text((x+402,y+290),info,red,detail,anchor='rm')
    im.save(out/'防守定格.png')
def audit():
    for name,count in [('战斗驱动回放',1156),('命中反应对照',956)]:
        n,d=imageio_ffmpeg.count_frames_and_secs(str(out/(name+'.mp4')))
        assert n==count and abs(d-n/60)<.04,(n,d)
        print(name,n,d)
if __name__=='__main__':
    board()
    if 'board' not in sys.argv:
        movie()
        audit()
