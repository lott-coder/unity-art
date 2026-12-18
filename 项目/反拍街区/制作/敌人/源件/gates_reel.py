"""Edit unmodified Unity camera captures from GateTake. Captions are for the replay only."""
import sys,hashlib,csv,subprocess,shutil
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from PIL import Image,ImageFont,ImageDraw
import imageio_ffmpeg as ff
dst=Path(__file__).resolve().parents[1]/'预览/双关主'
cache=Path(sys.argv[1])
shelf=dst/'取样'
shelf.mkdir(exist_ok=True)
tests=defaultdict(list)
for row in csv.DictReader((dst/'drive.tsv').open(encoding='utf-8-sig'),delimiter='\t'):
    assert len(tests[row['test']])==int(row['tick'])
    tests[row['test']].append(row)
files=sorted({q['shot'] for rs in tests.values()for q in rs})
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest().upper()
(dst/'相机帧SHA256.txt').write_text(''.join(sha(cache/f)+'  '+f+'\n'for f in files),encoding='utf8')
for role in ['Surge','Prism']:
    for test,moments in [('Open',[0,100,122,151]),('Double',[52,63,79,96,110,129,172]),('KO',[17,98]),('Break',[17,83]),('Wall',[20,23,30,90,91]),('MioWall',[22,29]),('FollowBreak',[93,115]),('Guard',[11,56])]:
        for tick in moments:
            title=role+test
            shutil.copyfile(cache/tests[title][tick]['shot'],shelf/(title+f'-{tick}.jpg'))
@lru_cache(4)
def base(f):
    with Image.open(cache/f)as img:
        assert img.size==(1280,720)
        return img.convert('RGB')
@lru_cache(8)
def font(n):
    return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
ink='#120f21';hot='#ff635c';light='#fff0da';grey='#d3c6e4';cool='#77e3e0'
def put(d,x,y,txt,n,col=light,anchor='lm'):d.text((x,y),txt,font=font(n),fill=col,anchor=anchor)
threats={'SurgeRoll':'破堤鼓','SurgeFlood':'回灌','PrismPair':'双曝','PrismRow':'横裁','PrismColumn':'纵裁'}
def label(r):
    k=r['key']
    if k.endswith('Armor'):return '承力   /   起手继续',hot
    if k=='Feint':return '停顿   /   仍有下一拍',hot
    if k.endswith('Windup')or k.endswith('Active'):
        warning=k.endswith('Windup')
        return ('第二拍   /   ' if k.startswith('Second') else '')+threats[r['threat']]+('预告'if warning else'出手'),light if warning else hot
    if k.endswith('Recovery'):return '收招   /   可以反击',cool
    if k=='Out':return '落败   /   第五关通过' if r['result']=='Cleared' else '落败',cool
    return {'Idle':'就位','Walk':'移步','Break':'破势','Broken':'持续失衡','Flung':'横飞','Collision':'碰壁反弹','Down':'落地','HurtJab':'破势硬直','Frenzy':'二阶段','Armored':'硬扛'}.get(k,k),light
def edit(file,seq):
    pipe=subprocess.Popen([ff.get_ffmpeg_exe(),'-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(dst/file)],stdin=subprocess.PIPE)
    count=0;idx=['frame\ttest\tlength\trepeat\tcaption']
    for j,(test,title,repeat)in enumerate(seq):
        rs=tests[test]
        idx.append(f'{count}\t{test}\t{len(rs)}\t{repeat}\t{title}')
        surge=test.startswith('Surge')
        for i,r in enumerate(rs):
            pic=base(r['shot']).copy();d=ImageDraw.Draw(pic)
            col=hot if surge else '#ff7197'
            d.polygon([(0,0),(424,0),(398,52),(0,52)],ink)
            for x in (20,33,46):d.polygon([(x,39),(x+11,12),(x+19,12),(x+7,39)],col)
            put(d,82,25,'怒潮  SURGE' if surge else '折光  PRISM',24)
            put(d,273,25,'泄洪音闸' if surge else '云上棱塔',19,grey)
            d.rectangle((0,638,1279,719),fill=ink)
            d.rectangle((0,638,round((i+1)/len(rs)*1280),641),fill=col)
            put(d,30,677,title,24)
            caption,c=label(r)
            put(d,749,677,caption,22,c,'mm')
            put(d,1252,663,'角色回放   /   '+('原速'if repeat==1 else '半速'),17,grey,'rm')
            put(d,1252,692,f'{j+1:02} / {len(seq):02}    F {i:03}    60 Hz',16,grey,'rm')
            data=pic.tobytes()
            for _ in range(repeat):pipe.stdin.write(data);count+=1
    pipe.stdin.close();assert pipe.wait()==0
    n,time=ff.count_frames_and_secs(str(dst/file));assert count==n
    (dst/(Path(file).stem+'.tsv')).write_text('\n'.join(idx)+'\n',encoding='utf8')
    print(file,n,time,flush=True)
edit('第五关双首领.mp4',[
('SurgeOpen','破堤鼓   /   迎着低浪起跳',1),
('SurgeAlternate','回灌   /   向鼓手靠近',1),
('SurgeDouble','半血追拍   /   跳进内圈',1),
('SurgeWall','阿拍   /   破势后撞墙',1),
('SurgeKO','怒潮   /   终止尚未发出的威胁',1),
('PrismOpen','双曝   /   离开两处落点',1),
('PrismAlternate','横裁   /   沿街面换排',1),
('PrismDouble','半血追拍   /   先换排，再横移',1),
('PrismMioWall','弥音   /   破势后撞墙',1),
('PrismKO','折光   /   终止尚未发出的威胁',1)])
edit('承力与破势.mp4',[(k+test,tag,1) for k in ('Surge','Prism')for test,tag in [('Armor','轻拳受力   /   仍按原时机出手'),('Guard','破浪肩   /   未破势，仍在原位'),('Break','轻拳破势   /   取消第一拍'),('FollowBreak','追拍中破势   /   取消第二拍'),('Wall','阿拍   /   破浪肩碰壁反弹'),('MioWall','弥音   /   滑垒扬棒碰壁反弹'),('KO','未破势击倒   /   完整落败')]])

