"""Offline viewing and frame analysis for native Unity Play captures."""
import sys, csv, subprocess, json, collections,io,hashlib,math
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import numpy as np
import imageio_ffmpeg as encoder
ff=encoder.get_ffmpeg_exe()
root=Path(__file__).resolve().parents[1]
out=root/'预览'
tmp=Path(sys.argv[1]);src=tmp/'Review'
W,H=1280,720
size=W*H*3
def read(name,path=src):
    with open(path/(name+'.tsv'),encoding='utf-8-sig') as file:return list(csv.DictReader(file,delimiter='\t'))
def capture(k,i,path=src):
    with (path/(k+'.rgb')).open('rb') as raw:
        raw.seek(size*i);return Image.frombytes('RGB',(W,H),raw.read(size),'raw','RGB',0,-1)
def cut(k,i,x=640,y=370,w=536,h=302,path=src):
    x=min(W-w//2,max(w//2,x));y=min(H-h//2,max(h//2,y))
    return capture(k,i,path).crop((x-w//2,y-h//2,x+w//2,y+h//2))
def font(px):return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',px)
def label(im,x,y,strng,size=17,c='#f6f3ff'):
    ImageDraw.Draw(im).text((x,y),strng,font=font(size),fill=c,anchor='lm')
def grid(rows,cols=3,w=426,h=268,title='',file=None,gray=False):
    band=42 if title else 0;gap=8;bar=32 if title else 0
    bg=Image.new('RGB',((w+gap)*cols+gap,(h+bar+gap)*math.ceil(len(rows)/cols)+band+gap),'#0f0e1d')
    if title:label(bg,14,25,'BACKBEAT    /    '+title,23,'#ddff2e')
    for j,point in enumerate(rows):
        k,i,x,y=point[:4];blurb=point[4] if len(point)>4 else k
        tile=cut(k,i,x,y,w,h)
        if gray and j%2:tile=ImageOps.grayscale(tile).convert('RGB')
        u=gap+j%cols*(w+gap);v=band+gap+j//cols*(h+gap+bar)
        bg.paste(tile,(u,v+bar))
        if bar:label(bg,u+4,v+16,blurb,16);label(bg,u+w-62,v+16,f'F{i:03}',15,'#74fff3')
        else:ImageDraw.Draw(bg).text((u+4,v+2),k+' '+str(i),fill='white',font=font(13),stroke_width=2,stroke_fill='black')
    bg.save((out/(file+'.png')) if file else tmp/'Check.png')
def report():
    rows=read('OnCamera');ledger={r['key']:r for r in json.loads((root/'源件/Cels.json').read_text())['items']}
    frames=collections.defaultdict(dict)
    for r in rows:frames[r['Take']][int(r['Local'])]=r
    found=set();table=['Take\tKey\tStart\tEnd\tConcurrency']
    for k,ticks in frames.items():
        active=collections.defaultdict(list)
        for f,r in ticks.items():
            for v in filter(None,r['Active'].split(',')):active[v].append(f);found.add(v)
        print(k,' '.join(f'{v}[{min(vals)},{max(vals)}]' for v,vals in active.items() if v!='WallEdge'))
        for v,vals in active.items():table.append(f'{k}\t{v}\t{min(vals)}\t{max(vals)}\t{max(collections.Counter(vals).values())}')
    print('not seen',set(ledger)-found)
    print('seen',len(set(ledger)&found),len(frames),len(rows))
    (out/'Visible.tsv').write_text('\n'.join(table)+'\n',encoding='utf8')
if __name__=='__main__' and sys.argv[-1]=='report':report()


def frames(k):
    total=(src/(k+'.rgb')).stat().st_size
    assert total%size==0
    return total//size
def record_movies():
    takes={
        'CityLive.mp4':'Beat Charge Perfect Wall Body Return Power Rush Slide DriveO MioO Follow Mix Hook LowEscape Cut Anchor Dock Twin Theater Ring Mute Reverse'.split(),
        'Trials.mp4':'Early Late K15 K16 K28 K29 Tap Charge31 Charge32 Charge44 Charge45 MissU MissJ MissO DriveO MissBatO MioO DriveLeft MioLeft Edge Air AirHeavy AirK LJ Rise Sweep DropHold JJK SkipHook JumpWave JumpCut Cut Ring'.split()}
    times=['File\tFirstFrame\tStartSeconds\tTake\tFrames']
    samples=['File\tFrames\tSeconds\tSource\tFilmFrame\tSourceFrame\tMeanAbsRGB8']
    for movie,groups in takes.items():
        output=str(out/movie)
        cmd=[ff,'-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','1280x720','-framerate','60','-i','-','-vf','vflip','-an','-c:v','libx264','-crf','14','-preset','veryfast','-threads','5','-pix_fmt','yuv420p','-movflags','+faststart',output]
        count=0;spot=[]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as enc:
            for key in groups:
                length=frames(key)
                if key in ('Beat','DriveO','MioO','Reverse','K28','Wall','JumpCut'):
                    idx=dict(Beat=38,DriveO=56,MioO=58,Reverse=151,K28=40,Wall=69,JumpCut=59)[key]
                    spot.append((count+idx,key,idx))
                times.append(f'{movie}\t{count}\t{count/60:.3f}\t{key}\t{length}')
                with open(src/(key+'.rgb'),'rb') as raw:
                    while buf:=raw.read(size*2):enc.stdin.write(buf)
                count+=length
            enc.stdin.close()
        assert not enc.returncode
        n,sec=encoder.count_frames_and_secs(output)
        assert count==n,(movie,n,count)
        for no,k,loc in spot:
            rgb=subprocess.check_output([ff,'-loglevel','error','-ss',f'{no/60:.8f}','-i',output,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','pipe:1'])
            mae=np.abs(np.frombuffer(rgb,'u1').reshape((H,W,3)).astype('i2')-np.asarray(capture(k,loc))).mean()
            assert mae<8,(k,loc,mae)
            samples.append(f'{movie}\t{count}\t{sec:.4f}\t{k}\t{no}\t{loc}\t{mae:.3f}')
        print(movie,n,sec,flush=True)
    (out/'Edit.tsv').write_text('\n'.join(times)+'\n',encoding='utf8')
    (out/'Media.tsv').write_text('\n'.join(samples)+'\n',encoding='utf8')
if __name__=='__main__' and sys.argv[-1]=='film':record_movies()

def proof():
    grid([('DriveO',36,633,323),('DriveO',56,622,316),('DriveO',60,622,316),('MioO',36,622,321),('MioO',58,633,300),('MioO',62,633,300),('Mix',18,641,376),('Mix',36,641,331),('Mix',58,641,320)],3,442,272,'追击后两拍  ·  调整墨芯后','PoseAfter')
    grid([('Sweep',18,540,398),('Power',56,548,394),('Wall',71,1120,365),('Beat',49,563,366),('Return',34,660,377),('MioO',82,767,418)],3,402,242,'唱片复验  ·  移出接触点后','ProcAfter')
    grid([(k,i,632,y,who+'    /    '+msg) for who,k,tick in [('阿拍','DriveO',56),('弥音','MioO',58)] for i,y,msg in [(18,378,'08   起手'),(36,318,'24   追击'),(tick,311,'44   决胜')]],3,512,330,'全城开麦   /   三拍终场    ·    60 Hz   /   画面帧含停顿','Finals')
    grid([(k,i,640,y,who+'    /    '+msg) for who,k,tick in [('阿拍','DriveLeft',56),('弥音','MioLeft',58)] for i,y,msg in [(18,378,'08   起手'),(36,318,'24   追击'),(tick,311,'44   决胜')]],3,480,302,'汇流广场   /   三拍终场   ·   反向','FinalsLeft')
    grid([('Beat',11,526,360,'首个 J 起手'),('Beat',29,525,368,'两音汇合'),('Beat',32,534,365,'准确按 K'),('Beat',38,600,365,'挑月实打和延音'),
          ('K15',34,573,367,'第 15 帧按 K  ·  横扫'),('K16',34,603,367,'第 16 帧按 K  ·  挑月'),('K28',46,603,367,'第 28 帧按 K  ·  挑月'),('K29',42,524,367,'第 29 帧按 K  ·  错过'),
          ('Charge',23,526,359,'蓄力中'),('Charge',52,526,366,'正拍满蓄'),('Charge',58,526,366,'过窗仍满蓄'),('MissU',53,547,366,'松手打空'),
          ('Charge31',42,601,386,'第 31 帧松  ·  普通'),('Charge32',50,600,368,'第 32 帧松  ·  正拍'),('Charge44',62,600,368,'第 44 帧松  ·  正拍'),('Charge45',63,600,368,'第 45 帧松  ·  强击')],4,382,270,'弥音   /   自起手计行动帧   ·   右侧为本段录像帧','BeatChecks')
    grid([('MissO',18,554,379,'阿拍 O 空挥'),('MissO',34,710,309,'空挥   /   影子入场'),('MissBatO',54,613,325,'弥音 O 空挥'),
          ('Wall',53,1023,385,'全垒打'),('Wall',69,1062,364,'撞实墙   /   响板'),('Edge',69,202,364,'反向撞墙'),
          ('Body',66,809,377,'撞人   /   街垒'),('Return',21,625,367,'真人换侧'),('Return',32,652,353,'抽打邻线   /   回场券'),
          ('Mix',18,622,396,'汇流广场   /   双目标和定点'),('Mix',36,622,370,'击中时仍留落点'),('Mix',58,673,340,'第三拍打断切光')],3,554,380,'命中、空挥、实墙与多人同屏','Layers')
    grid([('Hook',41,632,401,'拖钩手   /   锁窄线'),('Hook',56,515,401,'出钩'),('LowEscape',58,539,389,'错开纵深'),
          ('Anchor',58,538,399,'冷库   /   首钩'),('Anchor',151,767,391,'冷库   /   次砸'),('Dock',87,664,395,'船坞   /   首砸'),
          ('Twin',54,496,382,'影棚   /   首切'),('Twin',155,531,398,'影棚   /   次波'),('Theater',64,522,403,'剧场   /   首波'),
          ('Ring',49,693,415,'低环   /   起跳'),('Ring',62,693,350,'越过低环'),('Mute',56,498,376,'落点静音柱'),
          ('Reverse',54,613,400,'冲刺'),('Reverse',78,227,371,'掉拍   /   反向预兆'),('Reverse',155,395,403,'回冲')],3,556,392,'警戒与生效   /   按正式地点切换首招','Routes')
    cases=[('JumpCut',59,485,370,'跳起仍被切光击中'),('Cut',59,477,408,'移开落点无伤'),('JumpWave',66,516,347,'越过低波'),('Ring',60,674,367,'越过低环'),('Reverse',78,227,350,'掉拍与回冲方向')]
    grid([part for sample in cases for part in (sample,sample)],2,634,398,'同帧彩色与灰度   /   落点、低位、掉拍','Mono',True)
    pairs=[('Power',56,560,388,'过载'),('Rush',23,672,377,'破浪'),('Slide',23,668,398,'滑垒'),('Beat',42,601,354,'延音'),('Beat',50,605,362,'返调'),('Return',30,654,360,'低切'),('Return',35,679,360,'回场券'),('Wall',71,1100,371,'响板'),('Sweep',19,540,402,'放大器'),('MioO',81,783,389,'余响'),('Follow',70,663,350,'返场秀'),('Body',68,818,389,'街垒')]
    for col,suffix in [(0,'A'),(6,'B')]:
        grid([(k+tag,i,x,y,title+desc) for k,i,x,y,title in pairs[col:col+6] for tag,desc in [('_off','   /   未装盘'),('','   /   装盘')]],4,386,296,'十二张新增唱片  '+suffix+'     /   同输入、同一帧   ·   联装组见事件表','Records'+suffix)
if __name__=='__main__' and sys.argv[-1]=='proof':proof()


def audit():
    rows=read('OnCamera');objs=read('Cels');cues=read('Events')
    ledger={r['key']:r for r in json.loads((root/'源件/Cels.json').read_text())['items']}
    by=collections.defaultdict(list)
    for r in rows:by[r['Take']].append(r)
    def get(k,frame):return by[k][int(frame)]
    def in_view(k,f):return get(k,f)['Active'].split(',')
    def events(k,what):return [r for r in cues if r['Take']==k and r['Cue']==what]
    def keys(k):return {s for r in by[k] for s in r['Active'].split(',')}
    def cel(k,f,key):return next(o for o in objs if o['Take']==k and int(o['Local'])==f and o['Key']==key)
    output=[]
    def test(msg,ok,required=True):
        output.append(('PASS' if ok else 'OBSERVED' if not required else 'FAILED')+'\t'+msg)
    seen=set(o['Key'] for o in objs)
    test(f'{len(rows)} frames / {len(by)} takes, intact raw frames, actor visible',all(len(v)==frames(k) and all(r['Pose']!='-' for r in v) for k,v in by.items()))
    test(f'{len(set(ledger)&seen)} / {len(ledger)} keys',set(ledger)<=seen)
    test('13 venues',len({r['Stage'] for r in rows})==13)
    for k in ('DriveO','DriveLeft','MioO','MioLeft'):
        stem='Drive' if k.startswith('Drive') else 'Bat'
        hit=events(k,'Hit')
        test(k+' strikes at '+str([int(b['Age']) for b in hit]),[int(b['Age']) for b in hit]==[8,24,44] and all(stem+'O'+str(i+1) in in_view(k,b['Local']) for i,b in enumerate(hit)))
        test(k+' corresponding actor + echo',all(('Ultimate' in get(k,b['Local'])['Pose']) for b in hit) and (('Echo' in get(k,hit[1]['Local'])['CrossPose']) if stem=='Drive' else all(x['CrossPose']=='-' for x in by[k])))
        panel='BeatSuper' if stem=='Drive' else 'MioSuper'
        test(k+' solo panel ends on 60',max(int(x['Age']) for x in by[k] if panel in x['Active'])==59)
    for k in ('MissJ','MissO','MissBatO','MissU'):
        test(k+' no impact or collision',not events(k,'Hit') and not keys(k)&set(list(ledger)[10:38]+['FlyWall','FlyBody']))
    for k,key in [('K15','BatSweep'),('K16','BatBeat'),('K28','BatBeat'),('K29','BatSweep'),('Charge31','BatSwing'),('Charge32','BatPerfect'),('Charge44','BatPerfect'),('Charge45','BatCharge')]:
        test(k+' '+key,key in keys(k))
    for k in ('Wall','Edge','Body'):
        wall=k!='Body';name='FlyWall' if wall else 'FlyBody'
        event=events(k,'Collision')
        test(k+' one collision '+name,len(event)==1 and name in in_view(k,event[0]['Local']) and event[0]['Wall']==str(wall))
    for k in by:
        if k.endswith('_off'):
            test(k+' same duration and backdrop, no procs',len(by[k])==len(by[k[:-4]]) and by[k][0]['Stage']==by[k[:-4]][0]['Stage'] and not any(s.startswith('Proc') for s in keys(k)))
    for key in (s for s in ledger if s.startswith('Proc')):
        ev=[e for e in cues if e['Cue']=='Record' and 'Proc'+e['Disc']==key]
        test(key+' '+str(len(ev))+' events with effect on the same frame',ev and all(key in in_view(r['Take'],r['Local']) for r in ev))
    for k,dmg in [('Cut',False),('JumpCut',True),('JumpWave',False),('Ring',False),('Hook',True),('LowEscape',False),('SkipHook',True)]:
        test(k+' take damage '+str(dmg),bool(events(k,'TakeHit'))==dmg)
    for k,order in [('Anchor',['AnchorHook','AnchorSlam']),('Dock',['AnchorSlam','AnchorHook']),('Twin',['TwinCut','TwinWave']),('Theater',['TwinWave','TwinCut']),('Reverse',['ZeroRush','ZeroReturn'])]:
        seq=list(dict.fromkeys(s[4:] for r in by[k] for s in r['Active'].split(',') if s.startswith('Fire')))
        test(k+' active order '+str(seq),seq==order)
    test('Mix both contact cores visible with intact warning',in_view('Mix',36).count('BatO2')==2 and 'WarnCut' in in_view('Mix',36))
    test('K28 no simultaneous close and sweet',not any('BeatClose' in r['Active'] and 'BeatSweet' in r['Active'] for r in by['K28']),False)
    edge=next(int(x['Local']) for x in by['Hook'] if x['Phase']=='Recovery')
    xx=[float(cel('Hook',i,'HookHead')['X']) for i in (edge-1,edge)]
    test(f'Hook no jump on recovery {edge}   X {xx}',abs(xx[0]-xx[1])<=1,False)
    (out/'Checks.tsv').write_text('Status\tObservation\n'+'\n'.join(output)+'\n',encoding='utf8')
    print(collections.Counter(v.split('\t')[0] for v in output))
    for line in output:
        if not line.startswith('PASS'):print(line)
if __name__=='__main__' and sys.argv[-1]=='audit':audit()



def comparisons():
    scenes=[('Power',53,577,381,'过载','阿拍按住 U','满蓄重拳后肩亮起黄绿闪电'),
            ('Rush',22,666,400,'破浪','阿拍 L → U','冲肩时青色浪花从身后破开'),
            ('Slide',21,679,399,'滑垒','弥音 L → U','滑铲扬棒带出橘金垒包'),
            ('Beat',38,590,357,'延音','弥音 J → 正拍 K','重音外侧追加三道音波'),
            ('Beat',47,568,348,'返调','挑月 → U','身后音符和闪电并起，直接打出强击'),
            ('Return',27,647,354,'低切','弥音 J 命中 → I','弧线扫到邻线，另一名板仔同时被捞起'),
            ('Return',27,704,369,'回场券','首次返场打实','星标票根从肩后翻起，提示返格'),
            ('Wall',65,1045,343,'响板','正拍满蓄 → 实墙','两片金色响板合拢，板仔弹得更高'),
            ('Sweep',16,543,391,'放大器','弥音 K → J → K','每次加快充能，后肩响起扩音圈'),
            ('MioO',78,746,363,'余响','终场收招','三道薄荷环纹回卷，提示返格'),
            ('Follow',65,735,300,'返场秀','终场打实 → 跳','上行三箭留在追跳起点'),
            ('Body',66,793,376,'街垒','正拍满蓄 → 撞人','双色街垒向两侧散开，追加近距冲击')]
    movie=out/'RecordMix.mp4';cuts=['Frame\tOn\tOff\tEvent\tIn\tOut'];n=0
    proc=subprocess.Popen([ff,'-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','1280x720','-framerate','60','-i','-','-an','-c:v','libx264','-crf','15','-preset','veryfast','-threads','5','-pix_fmt','yuv420p','-movflags','+faststart',str(movie)],stdin=subprocess.PIPE)
    for j,(k,at,x,y,what,how,why) in enumerate(scenes):
        begin=max(0,min(at-33,frames(k)-76));end=begin+76
        cuts.append(f'{n}\t{k}\t{k}_off\t{at}\t{begin}\t{end-1}')
        board=Image.new('RGB',(W,H),'#110f20');d=ImageDraw.Draw(board)
        label(board,28,37,f'{j+1:02}   /   12      '+what,29,'#e1ff3f');label(board,387,39,'BACKBEAT   /   全城开麦',18,'#c4bfd9')
        label(board,1022,39,'同输入对照     0.5 ×',21,'#a8fff3')
        label(board,28,88,'未装盘',21,'#ccc6dd')
        name='延音 ＋ 返调' if k=='Beat' else '低切 ＋ 回场券' if k=='Return' else what
        label(board,653,88,'装入   /   '+name,21,'#ffe07f')
        d.rectangle((26,108,633,110),'#85819c');d.rectangle((649,108,1256,110),'#ffe07f')
        label(board,29,616,how,23,'#94ffde');label(board,29,666,why,26)
        label(board,1050,671,'实战触发帧',17,'#ddd7ec')
        d.rectangle((26,563,1256,566),'#3e3959')
        tick=26+round(1230*(at-begin)/75)
        d.rectangle((tick-2,559,tick+2,573),'#ff6ea9')
        for i in range(begin,end):
            sheet=board.copy()
            for xx,tag in ((26,'_off'),(649,'')):
                sheet.paste(cut(k+tag,i,x,y,608,436),(xx,115))
            draw=ImageDraw.Draw(sheet);v=26+round(1230*(i-begin)/75)
            draw.rectangle((26,563,v,566),'#ede94f' if i>=at else '#adb1ca')
            draw.rectangle((v-3,558,v+3,571),'#fcf9fc')
            label(sheet,1154,671,f'F{at:03}',17,'#ff78bc')
            label(sheet,1150,617,f'F{i:03}',22,'#fcf5ff' if i<at else '#daff21')
            raw=sheet.tobytes()
            if k=='Wall' and i==at+5:spot=n;sample=raw;sheet.save(out/'Soundboard.png')
            proc.stdin.write(raw);proc.stdin.write(raw);n+=2
    proc.stdin.close();assert proc.wait()==0
    count,secs=encoder.count_frames_and_secs(str(movie));assert count==n
    rgb=subprocess.check_output([ff,'-loglevel','error','-ss',f'{spot/60:.8f}','-i',str(movie),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','pipe:1'])
    mae=np.abs(np.frombuffer(rgb,'u1').astype('i2')-np.frombuffer(sample,'u1')).mean()
    assert mae<8,mae
    (out/'Pairs.tsv').write_text('\n'.join(cuts)+'\n',encoding='utf8')
    lines=[r for r in (out/'Media.tsv').read_text().splitlines() if not r.startswith(movie.name)]
    (out/'Media.tsv').write_text('\n'.join(lines)+f'\n{movie.name}\t{count}\t{secs:.4f}\tWall\t{spot}\t70\t{mae:.3f}\n',encoding='utf8')
    print(movie.name,n,secs,mae)
if __name__=='__main__' and sys.argv[-1]=='pairs':comparisons()
