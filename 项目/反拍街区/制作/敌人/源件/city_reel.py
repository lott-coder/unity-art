"""Edit review copies of real Unity camera renders. No retiming except the labelled replay."""
import sys,subprocess,csv,shutil,hashlib
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from PIL import Image,ImageFont,ImageDraw
import imageio_ffmpeg as ff
base=Path(__file__).resolve().parents[1]
dest=base/'预览/公测'
work=Path(sys.argv[1])
proof=dest/'Take'
shots={}
poses=defaultdict(list)
for f in csv.DictReader((proof/'takes.tsv').open(encoding='utf-8-sig'),delimiter='\t'):
    shots[f['test'],int(f['tick'])]=f['shot']
for row in csv.DictReader((proof/'drive.tsv').open(encoding='utf-8-sig'),delimiter='\t'):
    poses[row['test'],int(row['tick'])].append(row)
raw=sorted(set(shots.values()))
assert len(shots)==3581
for f in raw:
    with Image.open(work/f)as im:assert im.size==(1280,720) and im.mode=='RGB'
(proof/'帧摘要.txt').write_text(''.join(hashlib.sha256((work/f).read_bytes()).hexdigest().upper()+'  '+f+'\n' for f in raw),encoding='utf8')
@lru_cache(4)
def frame(f):
    with Image.open(work/f)as im:return im.convert('RGB')
def get(n,t):return frame(shots[n,t]).copy()
for n,t in [('Hooker',52),('Hooker',81),('Cutter',40),('Cutter',55),('Anchor',109),('Anchor2',49),('Twin',136),('Twin2',157),('ZeroRush',66),('ZeroRush',120),('ZeroRush',155),('ZeroKO',95),('DropKO',95),('ApaiBody',23),('MioBody',21),('ApaiWall',24),('MioWall',22)]:
    shutil.copyfile(work/shots[n,t],proof/f'{n}-{t}.jpg')
hot='#ff575b';white='#fff2dc';soft='#d3c9e9';cyan='#57ece1';ink='#160f23'
@lru_cache(None)
def font(n):
    return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
def put(d,x,y,label,size,col=white,side='lm'):
    d.text((x,y),label,font=font(size),anchor=side,fill=col)
moves={'Hook':'横甩','Cut':'切落','AnchorHook':'长钩','AnchorSlam':'重锚震地','TwinCut':'定点高切','TwinWave':'低波','ZeroRing':'低环','ZeroCut':'静音柱','ZeroRush':'穿线冲刺'}
def caption(rows):
    r=rows[0];k=r['key']
    if k=='Feint':return ('掉拍  /  转身指向回程' if r['actor']=='Zero' else '停一拍  /  蓄势未解',hot)
    if k.endswith('Recovery'):return ('收招  /  追击空档',cyan)
    if k.endswith(('Windup','Active')):
        action=moves[r['threat']]
        second=k.startswith('Second')
        if second and r['actor']=='Zero':action='反向回冲'
        return (('第二拍  /  'if second else '')+action+('预告' if k.endswith('Windup')else '出手'),white if k.endswith('Windup')else hot)
    if k=='Collision':return ('撞人折返  /  后者受力' if len(rows)>1 else '撞到边界  /  折返',hot)
    return {'Armored':('硬扛  /  站稳',white),'Flung':('横向击飞',hot),'Idle':('就位',white),'Break':('破势  /  重心散开',hot),
            'Broken':('持续失衡',cyan),'Frenzy':('二阶段',white),'Walk':('移动',white),'Out':('落败',white),'Down':('落地',cyan),'HurtJab':('破势后受击',white)}[k]
route=[
 ('Hooker','霓潮码头','拖钩手    /    锁线甩钩',122),
 ('Cutter','霓虹高架','切光手    /    锁定脚位',114),
 ('Anchor','冷库球场','锚王  ANCHOR    /    先钩后砸',220),
 ('Anchor2','船坞擂台','锚王  ANCHOR    /    先砸后钩',215),
 ('Twin','镜幕影棚','双频  TWIN    /    先切后波',216),
 ('Twin2','天线剧场','双频  TWIN    /    先波后切',222),
 ('ApaiBody','汇流广场','阿拍    /    破浪肩撞人',86),
 ('ApaiWall','汇流广场','阿拍    /    破浪肩撞墙',86),
 ('MioBody','汇流广场','弥音    /    滑垒扬棒撞人',86),
 ('MioWall','汇流广场','弥音    /    滑垒扬棒撞墙',86),
 ('ZeroRing','天穹总台','静默  ZERO    /    低环',130),
 ('ZeroCut','天穹总台','静默  ZERO    /    静音柱',121),
 ('ZeroRush','天穹总台','静默  ZERO    /    掉拍回冲',233)]
tests=[('DropKO','电台总控','总控  DROP    /    未破势落败',97)]
for code,stage,name in [('Anchor','冷库球场','锚王  ANCHOR'),('Twin','镜幕影棚','双频  TWIN'),('Zero','天穹总台','静默  ZERO')]:
    for suf,label,n in [('Tank','未破势承受破浪肩',55),('Broken','破势',97),('KO','未破势落败',97)]:
        tests.append((code+suf,stage,name+'    /    '+label,n))
def render(filename,sequence):
    enc=subprocess.Popen([ff.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(dest/filename)],stdin=subprocess.PIPE)
    idx=0;outline=['frame\ttest\ttitle\tfirstTick\tlength\trepeat']
    for j,(key,stage,name,first,n,repeat) in enumerate(sequence):
        outline.append(f'{idx}\t{key}\t{name}\t{first}\t{n}\t{repeat}')
        for s in range(n):
            t=s+first
            pic=get(key,t);d=ImageDraw.Draw(pic)
            d.polygon([(0,0),(440,0),(416,53),(0,53)],ink)
            for a in (24,37,50):d.polygon([(a,39),(a+10,13),(a+17,13),(a+7,39)],hot)
            put(d,87,25,'BACKBEAT',23)
            put(d,245,26,stage,20,soft)
            d.rectangle((0,632,1279,719),fill=ink)
            d.rectangle((0,632,round(1280*(s+1)/n),635),fill=hot)
            put(d,28,673,name,25)
            label,col=caption(poses[key,t])
            put(d,753,674,label,22,col,'mm')
            put(d,1250,661,'隔离回放   /   '+('原速' if repeat==1 else '1/3 速'),17,soft,'rm')
            put(d,1250,693,f'{j+1:02} / {len(sequence):02}     F {t:03}     60 Hz',16,soft,'rm')
            b=pic.tobytes()
            for i in range(repeat):enc.stdin.write(b);idx+=1
    enc.stdin.close()
    assert enc.wait()==0
    actual,secs=ff.count_frames_and_secs(str(dest/filename))
    assert actual==idx,(actual,idx)
    (proof/(Path(filename).stem+'.tsv')).write_text('\n'.join(outline)+'\n',encoding='utf8')
    print(filename,idx,secs,flush=True)
def full(seq):
    return [(k,s,name,0,n,1) for k,s,name,n in seq]
render('全城开麦.mp4',full(route))
render('破势与退场.mp4',full(tests))
render('撞飞慢放.mp4',[(k,s,name,4,68,3) for k,s,name,n in route[6:10]])

