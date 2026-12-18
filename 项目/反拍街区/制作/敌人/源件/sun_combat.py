"""Unity相机帧原速合辑。仅添加复看说明。"""
from pathlib import Path
import sys,subprocess,csv,hashlib
from functools import lru_cache
from collections import defaultdict
import imageio_ffmpeg as ff
from PIL import Image,ImageDraw,ImageFont
src=Path(sys.argv[1])
dst=Path(__file__).resolve().parents[1]/'预览/晴昼'
tests=defaultdict(list)
for q in csv.DictReader((dst/'drive.tsv').open(encoding='utf-8-sig'),delimiter='\t'):
    assert len(tests[q['test']])==int(q['tick'])
    tests[q['test']].append(q)
@lru_cache(4)
def photo(f):
    with Image.open(src/f) as raw:
        assert raw.size==(1280,720)
        return raw.convert('RGB')
@lru_cache(10)
def face(n):return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
ink='#110f1d';gold='#ffc476';ivory='#fff5dd';hot='#ff5366';dim='#cec0dd';aqua='#78e5e1'
def put(d,x,y,s,n,tint=ivory,anchor='lm'):d.text((x,y),s,font=face(n),fill=tint,anchor=anchor)
def status(q):
    k=q['key'];age=int(q['age'])
    if k.endswith('Armor'):return '受力   /   攻势保持',hot
    if k=='Feint':return '追拍间隔   /   还有一击',gold
    if k=='SkipWheelActive':
        return ('去程' if age<24 else '抬腕   /   等待折返' if age<36 else '回程',hot if age<24 or age>=36 else gold)
    if k.endswith('Windup') or k.endswith('Active'):
        name={'SkipWheel':'飞轮折返','FlagPress':'落旗','HelioRoll':'逐日','HelioEclipse':'合蚀','HelioFlare':'日珥'}[q['threat']]
        if k.endswith('Windup'):return name+('   /   再次预告' if q['second']=='True' else '   /   预告'),gold
        return name+'   /   出手',hot
    if k.endswith('Recovery'):return '收招',aqua
    return {'Idle':'就位','Walk':'走位','Frenzy':'分环','Break':'破势','Broken':'失衡','HurtJab':'破势后硬直','Fall':'空中回落','Flung':'横飞','Collision':'碰壁反弹','Down':'倒地','Out':'落败'}.get(k,k),ivory
def edit(name,seq):
    encoder=subprocess.Popen([ff.get_ffmpeg_exe(),'-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(dst/(name+'.mp4'))],stdin=subprocess.PIPE)
    timeline=['frame\ttest\tlength\ttitle'];count=0
    for j,(test,title) in enumerate(seq):
        segment=tests[test];timeline.append(f'{count}\t{test}\t{len(segment)}\t{title}')
        for i,q in enumerate(segment):
            im=photo(q['shot']).copy();d=ImageDraw.Draw(im)
            tag={'Skip':'飞轮手','Flag':'旗手','Helio':'日轮','Anchor':'锚王','Twin':'双频'}[q['role']]
            color=gold if q['role']=='Helio' else aqua if q['role']=='Skip' else hot
            d.polygon([(0,0),(417,0),(393,52),(0,52)],ink)
            for x in [20,33,46]:d.polygon([(x,39),(x+11,12),(x+19,12),(x+7,39)],color)
            put(d,85,25,tag+'   '+q['role'].upper(),23)
            put(d,268,26,'角色驱动回放',17,dim)
            d.rectangle((0,643,1280,720),fill=ink);d.rectangle((0,643,round(1280*(i+1)/len(segment)),646),fill=color)
            put(d,28,680,title,24)
            label,accent=status(q);put(d,731,680,label,23,accent,'mm')
            put(d,1253,668,'原速   /   无场地特效',16,dim,'rm')
            put(d,1253,694,f'{j+1:02} / {len(seq):02}   F {i:03}   60 Hz',17,ivory,'rm')
            encoder.stdin.write(im.tobytes());count+=1
    encoder.stdin.close();assert encoder.wait()==0
    (dst/(name+'.tsv')).write_text('\n'.join(timeline)+'\n',encoding='utf8')
    n,sec=ff.count_frames_and_secs(str(dst/(name+'.mp4')))
    print(name,n,sec,flush=True);assert count==n
edit('海岸交手',[('SkipCast','飞轮手   /   留在原排'),('SkipReturn','飞轮手   /   躲开去程又走回原排'),('SkipSidestep','飞轮手   /   换排'),('FlagCast','旗手   /   留在纵列'),('FlagSidestep','旗手   /   横移'),('HelioOpen','日轮   /   自然起手'),('HelioRoll','逐日   /   换排'),('HelioEclipse','合蚀   /   向场心靠近'),('HelioFlare','日珥   /   原地跳'),('HelioDouble','分环追拍   /   先移动，再起跳')])
edit('精英与破势',[('AnchorWall','锚王   /   阿拍破浪肩'),('TwinMioWall','双频   /   弥音滑垒扬棒'),('SkipWall','飞轮手   /   击飞'),('FlagWall','旗手   /   击飞'),('HelioGuard','日轮   /   未破势，合蚀继续'),('HelioBreak','日轮   /   首次预告中破势'),('HelioCancel','日轮   /   追拍预告中破势'),('HelioWall','日轮   /   破势后撞墙'),('HelioKO','日轮   /   最后一击')])
