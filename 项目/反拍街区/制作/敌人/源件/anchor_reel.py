"""锚王横飞试拍，直接裁切正式 Unity 相机帧。"""
from anchor_check import *
import subprocess,imageio_ffmpeg as ff
from PIL import ImageDraw,ImageFont
from functools import lru_cache
before=read('Before');after=read('After');load_masks()
ink='#161222';paper='#fff2dd';coral='#ff6257';gold='#ffd179';mint='#84e6cd';grey='#c5b8d8'
@lru_cache(8)
def face(n):return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
def txt(d,x,y,value,color=paper,n=25,a='lm'):d.text((x,y),value,fill=color,font=face(n),anchor=a)
def frame(kind,test,tick):
    row=(before if kind=='Before' else after)[test][tick]
    with Image.open(t/kind/row['shot'])as image:return image.convert('RGB')
def cut(test,i,kind='After',size=348):
    x=1280-size if test.endswith('Right')else 0
    return frame(kind,test,i).crop((x,162,x+size,162+350))
def plate():
    title='冷库球场    /    阿拍向右击飞'
    im=Image.new('RGB',(1220,822),ink);d=ImageDraw.Draw(im)
    txt(d,31,44,title,gold,28);txt(d,1187,43,'ANCHOR     /     60 Hz',grey,21,'rm')
    for j,kind in enumerate(['Before','After']):
        for i,tick in enumerate([25,26,32]):
            x=123+i*362;y=118+j*344
            q=cut('RinkApaiRight',tick,kind,348).crop((0,35,348,333))
            im.paste(q,(x,y))
            d.line((x+348,y,x+348,y+298),coral if j==0 and i==0 else mint,2)
            if j==0:txt(d,x+174,92,['25    触墙前','26    触墙','32    弹回'][i],paper,21,'mm')
        txt(d,60,263+j*344,'修前' if j==0 else '修后',coral if j==0 else mint,25,'mm')
    txt(d,122,794,'右侧为实际画幅边缘。碰壁、回弹与原片逐帧一致。',grey,20)
    im.save(o/'锚王贴墙对照.png')
    im=Image.new('RGB',(1220,822),ink);d=ImageDraw.Draw(im)
    txt(d,31,44,'同一面墙    /    反向背击的显示条件',gold,28)
    for j,test in enumerate(['RinkApaiRight','RinkBackRight']):
        for i,tick in enumerate([25,26,28]):
            x=123+i*362;y=118+j*344
            q=cut(test,tick).crop((0,35,348,333))
            im.paste(q,(x,y))
            d.line((x+348,y,x+348,y+298),coral if j==1 and i>=1 else mint,2)
            if j==0:txt(d,x+174,92,['25    横飞末格','26    触墙','28    起弹'][i],paper,21,'mm')
        txt(d,60,263+j*344,'正面' if j==0 else '背击',mint if j==0 else coral,25,'mm')
    txt(d,122,794,'背击测试先锁定向外的钩线。碰壁后仍按出招朝向展开大锚。',grey,20)
    im.save(o/'朝向交接.png')
def encode():
    output=o/'锚王撞墙前后.mp4'
    proc=subprocess.Popen([ff.get_ffmpeg_exe(),'-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-threads','4','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(output)],stdin=subprocess.PIPE)
    log=['frame\ttest\ttick\tbefore\tafter']
    for test,title in [('RinkApaiRight','冷库球场    /    阿拍向右'),('DockMioLeft','船坞擂台    /    弥音向左'),('DockCloseRight','船坞擂台    /    贴墙起手')]:
        hit=next(i for i,r in enumerate(after[test])if 'Collision' in r['event'])
        for rate,seq in [(1,range(0,61)),(5,range(10,hit+19))]:
            for i in seq:
                im=Image.new('RGB',(1280,720),ink);d=ImageDraw.Draw(im)
                txt(d,28,42,title,gold,30);txt(d,1251,42,'原速' if rate==1 else '慢放     × 0.2',grey,22,'rm')
                for j,kind in enumerate(['Before','After']):
                    x=22+j*628
                    patch=cut(test,i,kind,450).resize((605,470),Image.Resampling.LANCZOS)
                    im.paste(patch,(x,129))
                    edge=x+605 if test.endswith('Right')else x-1
                    d.line((edge,129,edge,599),coral if not j else mint,3)
                    txt(d,x,98,'修前' if not j else '修后',coral if not j else mint,24)
                    txt(d,x+604,98,'同一机位     /     相机局部',grey,17,'rm')
                q=after[test][i]
                label='击飞' if q['key']=='Flung' else '触墙' if i==hit else '反弹' if i>hit else '起手'
                txt(d,29,653,label,mint if i>=hit else paper,28)
                txt(d,208,655,'X  '+q['x']+' m',paper,24)
                txt(d,1250,653,f'F {i:02}      /      触墙 F {hit:02}      /      60 Hz',paper,22,'rm')
                for _ in range(rate):
                    proc.stdin.write(im.tobytes());log.append(f"{len(log)-1}\t{test}\t{i}\t{before[test][i]['shot']}\t{after[test][i]['shot']}")
    proc.stdin.close();assert proc.wait()==0
    (o/'锚王撞墙前后.tsv').write_text('\n'.join(log),encoding='utf8')
    n,duration=ff.count_frames_and_secs(str(output));assert n==len(log)-1
    print(n,duration)
if __name__=='__main__':
    plate();encode()
    for test,i,tag in [('RinkApaiRight',25,'修后'),('RinkApaiRight',26,'触墙'),('RinkApaiRight',32,'反弹'),('RinkBackRight',28,'背击起弹'),('DockMioLeft',23,'弥音向左')]:
        shutil.copyfile(t/'After'/after[test][i]['shot'],o/(tag+'.jpg'))
    shutil.copyfile(t/'Before'/before['RinkApaiRight'][25]['shot'],o/'修前.jpg')

