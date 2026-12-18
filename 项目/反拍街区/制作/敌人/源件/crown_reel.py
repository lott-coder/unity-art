"""Unity相机帧原速合辑。仅添加复看说明。"""
from pathlib import Path
import sys,subprocess,csv,hashlib
from functools import lru_cache
from collections import defaultdict
import imageio_ffmpeg as ff
from PIL import Image,ImageDraw,ImageFont
src=Path(sys.argv[1])
dst=Path(__file__).resolve().parents[1]/'预览/绝响'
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
    k=q['key'];age=int(q['shift'])
    if k=='ZeroShift':
        return ('发射环崩开' if age<23 else '四臂展开' if age<47 else '绝响就位')+f'    {age+1:02} / 78',gold
    if k.endswith('Armor'):return '硬扛   /   攻势保持',hot
    if k=='Feint':return ('停顿   /   回冲在即' if q['threat']=='ZeroRush' else '收掌   /   还有一拍'),gold
    if k.endswith('Windup') or k.endswith('Active'):
        name={'ZeroMute':'万籁禁区','ZeroCrash':'归零崩拍','ZeroRing':'贴地低环','ZeroCut':'静音柱','ZeroRush':'反向回冲' if q['second']=='True' else '穿线冲刺'}[q['threat']]
        if k.endswith('Windup'):return name+'   /   预告',gold
        if q['test']=='Hit' and q['threat']in ('ZeroMute','ZeroCrash'):return name+'   /   命中',hot
        return name+'   /   出手',hot
    if k.endswith('Recovery'):return '收势   /   可以还手',aqua
    if k=='Out':
        return ('全城复播' if q['stage']=='ZeroCourtLive' else '真正落败'),aqua
    return {'Idle':'就位','Walk':'逼近','Frenzy':'第一条生命将尽','Break':'破势','Broken':'失衡','HurtJab':'破势后硬直','Fall':'空中回落','Flung':'横飞','Collision':'反向弹墙','Down':'落地'}.get(k,k),ivory
def edit(name,seq):
    encoder=subprocess.Popen([ff.get_ffmpeg_exe(),'-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(dst/(name+'.mp4'))],stdin=subprocess.PIPE)
    timeline=['frame\ttest\tlength\ttitle'];count=0
    for j,(test,title) in enumerate(seq):
        segment=tests[test];timeline.append(f'{count}\t{test}\t{len(segment)}\t{title}')
        for i,q in enumerate(segment):
            im=photo(q['shot']).copy();d=ImageDraw.Draw(im)
            tag={'Silence':'静默','Shifting':'转形','Crown':'绝响'}[q['form']]
            color=hot if q['form']=='Silence' else gold if q['stage']!='ZeroCourtLive' else aqua
            d.polygon([(0,0),(377,0),(351,52),(0,52)],ink)
            for x in [20,33,46]:d.polygon([(x,39),(x+11,12),(x+19,12),(x+7,39)],color)
            put(d,85,25,tag+'   ZERO',24)
            put(d,244,26,'零号天井',19,dim)
            d.rectangle((0,643,1280,720),fill=ink);d.rectangle((0,643,round(1280*(i+1)/len(segment)),646),fill=color)
            put(d,28,680,title,24)
            label,accent=status(q);put(d,731,680,label,23,accent,'mm')
            put(d,1253,668,'角色回放   /   原速',16,dim,'rm')
            put(d,1253,694,f'{j+1:02} / {len(seq):02}   F {i:03}   60 Hz',17,ivory,'rm')
            encoder.stdin.write(im.tobytes());count+=1
    encoder.stdin.close();assert encoder.wait()==0
    (dst/(name+'.tsv')).write_text('\n'.join(timeline)+'\n',encoding='utf8')
    n,sec=ff.count_frames_and_secs(str(dst/(name+'.mp4')))
    print(name,n,sec,flush=True);assert count==n
edit('零号天井双形态',[('Open','第一形态   /   静默入场'),('SilenceRush','静默   /   半血掉拍回冲'),('Shift','转形与二拍   /   先换排，再起跳'),('Cut','绝响   /   定点下切'),('Rush','绝响   /   穿线再反冲'),('Out','最后一击   /   夺回天井')])
edit('绝响承力与打断',[('Close','阿拍   /   贴身换排，迎拍起跳'),('Hit','弥音   /   原地跳与落地受击'),('Guard','破浪肩   /   未破势时仍能开幕'),('Break','轻拳   /   取消第一拍'),('MioBreak','弥音   /   追拍预告中破势挑飞'),('Wall','阿拍   /   破浪肩撞墙'),('MioWall','弥音   /   滑垒扬棒撞墙'),('Out','未破势击倒   /   冠冕落地')])
