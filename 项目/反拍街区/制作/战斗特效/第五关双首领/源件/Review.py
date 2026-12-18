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


def frames(k):
    n=(src/(k+'.rgb')).stat().st_size
    assert n%size==0
    return n//size
def report(name,header,rows):
    (out/(name+'.tsv')).write_text(header+'\n'+''.join('\t'.join(map(str,r))+'\n' for r in rows),encoding='utf8')
def audit():
    rows=read('OnCamera');objs=read('Cels');cues=read('Events')
    book={r['key']:r for r in json.loads((root/'源件/Cels.json').read_text())['items']}
    before={r['key']:r for r in json.loads((out/'PivotsBefore.json').read_text())['items']}
    by=collections.defaultdict(list);index=collections.defaultdict(list)
    for r in rows:by[r['Take']].append(r)
    for o in objs:
        if o['Key'] in book:index[o['Take'],int(o['Local'])].append(o)
    def get(k,t):return by[k][int(t)]
    def fx(k,t):return get(k,t)['Active'].split(',')
    def event(k,key):return [int(x['Local']) for x in cues if x['Take']==k and x['Cue']==key]
    def passed(text,ok):checks.append(('PASS' if ok else 'FAIL',text))
    checks=[];summary=[];zones=[];offsets=[];bad=[];diffs=[];angles=[]
    passed('34 groups, 4594 original frames, player rendered',len(by)==34 and len(rows)==4594 and all(len(v)==frames(k) and all(r['Pose']!='-' and int(r['Local'])==i for i,r in enumerate(v)) for k,v in by.items()))
    passed('Real start Sluice, Spire',all((a['Stage'],a['Boss'],int(a['Hp']),int(a['Poise']))==expected for a,expected in [(get('Sluice',0),('Sluice','Surge',640,125)),(get('Spire',0),('Spire','Prism',605,110))]))
    passed('22 of 22 native keys via StageView',len(book)==22 and book.keys()<={o['Key'] for o in objs})
    for key,item in book.items():
        s=[o for o in objs if o['Key']==key]
        ranges=collections.defaultdict(list)
        for o in s:ranges[o['Take']].append(int(o['Local']))
        summary.append((key,len(item['steps']),sum(item['steps']),item['order'],len(s),len(ranges),'; '.join(f'{k} {min(v)}-{max(v)}' for k,v in ranges.items())))
        passed(f'{key} native order {item["order"]}',s and all(int(o['Order'])==item['order'] for o in s))
    report('Visible','Key\tCels\tTicks\tOrder\tDraws\tTakes\tSpanPerTake',summary)
    for o in read('CelsBefore',out):
        key=o['Key']
        if not key.startswith(('Warn','Fire')) or key not in before:continue
        info=before[key]
        offsets.append((max(abs(info['px']-.5)*float(o['W']),abs(info['py']-.5)*float(o['H']))*72,key,o['Take'],o['Local']))
    print('Previous peak from pivot and scale in px',max(offsets))
    for r in rows:
        k,i=r['Take'],int(r['Local'])
        phase=r['Phase'];threat=r['Threat'];boss=r['Boss']
        warn=phase=='Windup';act=phase=='Active';feint=phase=='Feint'
        rectangles=sorted([tuple(map(float,r['Zone'+str(j+1)].split())) for j in range(int(r['Count']))])
        role=('Warn' if warn else 'Fire')+threat
        tall={'SurgeFlood':('SurgeSpout',4.76),'PrismPair':('PrismBeam',7.4)}.get(threat) if act else None
        current=[o for o in index[k,i] if book[o['Key']]['controlled']]
        keys=([role]*len(rectangles) if warn or act else [])+([tall[0]]*len(rectangles) if tall else [])+([boss+'Gap'] if feint else [])
        if sorted(o['Key'] for o in current)!=sorted(keys):bad.append((k,i,'keys',keys,current))
        for key in set(keys):
            if key.endswith('Gap'):continue
            objects=sorted([o for o in current if o['Key']==key],key=lambda o:float(o['X']))
            for (x,y,w,h),o in zip(rectangles,objects):
                raised=key!=role
                width=w;height=tall[1] if raised else h*.56
                z=-1.8+.56*y
                y0=z if raised else z-height/2
                rect=(x-width/2,y0,x+width/2,y0+height)
                bounds=tuple(float(o[a]) for a in ('MinX','MinY','MaxX','MaxY'))
                d=max(abs(a-b) for a,b in zip(bounds,rect))
                diffs.append(d)
                if d>.00015:bad.append((k,i,key,rect,bounds,d))
                if boss=='Surge' and (threat=='SurgeFlood' or act and int(r['Clock'])>0):
                    if (o['Flip']=='True')!=(x<float(r['OriginX'])):angles.append((k,i,x))
                zones.append((k,i,key,*[f'{v:.5f}' for v in (*rect,*bounds)],round(d*72,5)))
    report('Zones','Take\tLocal\tKey\tExpectedLeft\tExpectedBottom\tExpectedRight\tExpectedTop\tActualLeft\tActualBottom\tActualRight\tActualTop\tMaxErrorPx',zones)
    print('Drawn bounds',len(zones),'max px err',max(diffs)*72,'bad',len(bad),bad[:1])
    passed(f'All {len(zones)} projected ground and vertical rectangles match measured renderer bounds, max {max(diffs)*72:.5f} px, no early/late frames',not bad)
    passed('Outward wave faces and inward safety edges',not angles)


    for k,th,a,b,end in [('Inward','SurgeRoll',6,60,93),('Inward','SurgeFlood',111,173,185),('Mirror','PrismPair',6,61,70),('Axis','PrismRow',6,58,67),('Axis','PrismColumn',85,135,144)]:
        passed(f'{k} {th} {b-a} warn, {end-b} active',all('Warn'+th in fx(k,i) for i in range(a,b)) and all('Fire'+th in fx(k,i) for i in range(b,end)) and 'Fire'+th not in fx(k,end))
    for k,f,key in [('Inward',93,'SurgeGap'),('Axis',67,'PrismGap')]:
        passed(f'{k} 18 frames gap with no early targeting',all(key in fx(k,i) and get(k,i)['Count']=='0' for i in range(f,f+18)) and key not in fx(k,f+18))
    for k in 'Jump Inward RunIn Safe SurgeInside SurgeShelter Axis Mirror PrismCounter'.split():
        passed(k+' unharmed',not event(k,'TakeHit') and int(by[k][-1]['HeroHp'])==140)
    for k in 'Roll Flood Pair Row Column Retreat Overlap Coincident SurgeOutside LeftFlood SurgeEdge Corner PrismEdge Cross'.split():
        hit=event(k,'TakeHit')
        passed(k+' once'+(' in air' if k in {'Flood','Pair','Row','Column'} else ''),len(hit)==1 and (k not in {'Flood','Pair','Row','Column'} or float(get(k,hit[0])['Z'])>1))
    injuries=[e for e in cues if e['Cue']=='TakeHit']
    passed(f'{len(injuries)} hits with both shared core and attacker motif',all({'TakeHit',get(e['Take'],e['Local'])['Boss']+'Hit'}<=set(fx(e['Take'],e['Local'])) for e in injuries))
    passed('No boss hit on miss',all(not any(o['Key'].endswith('Hit') for r in v for o in index[k,int(r['Local'])]) for k,v in by.items() if not event(k,'TakeHit')))
    for k,x in [('SurgeInside',-2.83),('SurgeOutside',-2.87)]:
        u=get(k,68)
        passed(k+' fixed foot 2cm from boundary',abs(float(u['HeroX'])-x)<.0001 and float(u['OriginX'])==0 and all(abs(abs(a)-2.85)<.0001 for a in [float(r[7]) if float(r[3])>0 else float(r[9]) for r in zones if r[:3]==(k,68,'FireSurgeFlood')]))
    passed('Clipped flood at wall, one patch and one column on the surviving side',all(fx(k,68).count('SurgeSpout')==fx(k,68).count('FireSurgeFlood')==1 for k in ('SurgeEdge','SurgeShelter')))
    for k,n in [('Mirror',2),('Overlap',2),('Coincident',1),('Corner',2)]:
        u=get(k,61)
        passed(k+f' {n} ground markers and {n} pillars',int(u['Count'])==n==fx(k,61).count('FirePrismPair')==fx(k,61).count('PrismBeam') and (n==1 or abs(float(u['Zone1'].split()[0])+float(u['Zone2'].split()[0]))<.0002))
    passed('Axis moves in depth, relocks X after 18 frames, then moves horizontally; X fixed through active',float(get('Axis',58)['HeroY'])>.82 and float(get('Axis',85)['HeroX'])==-1.565 and float(get('Axis',135)['HeroX'])==.91 and all(float(get('Axis',i)['MarkX'])==-1.565 for i in range(85,144)))
    for boss in ['Surge','Prism']:
        for tag,cue in [('Phase','BossPhase'),('Break','Break'),('Out','KO')]:
            k=boss+tag
            passed(k+' native cue at 20',event(k,cue)==[20] and k in fx(k,20))
            if tag!='Phase':passed(k+' no outstanding threat',int(get(k,19)['Count'])>0 and all(int(r['Count'])==0 for r in by[k][20:]) and not event(k,'Fire'))
        k=boss+'Out'
        passed(k+' 61 post-clear frames, 36 frames of signature effect, then release',event(k,'Clear')==[40] and int(by[k][-1]['Outro'])==61 and [int(r['Local']) for r in by[k] if k in r['Active']]==list(range(20,56)))
        k=boss+'Carry'
        passed(k+' heavy breaks and reaches wall',event(k,'Break')==[53] and event(k,'Collision')==[66] and 'FlyWall' in fx(k,66) and float(get(k,85)['X'])<float(get(k,66)['X']))
    for k,i in [('Inward',195),('PrismCounter',91)]:
        passed(k+' recovery punish',get(k,i)['Phase']=='Recovery' and int(get(k,i)['Hp'])<int(get(k,i-1)['Hp']) and int(get(k,i)['Poise'])<int(get(k,i-1)['Poise']))
    passed('Cross JJK cannot suppress the active hazard',all({'Armored','WarnPrismRow'}<=set(fx('Cross',i)) for i in (16,30,46)) and 'FirePrismRow' in fx('Cross',58))
    passed('Combo O coexistence, true break then wall',all('BeatSuper' in fx('Combo',i) for i in (28,45,58,65)) and 'FirePrismRow' in fx('Combo',64) and 'FirePrismRow' not in fx('Combo',65) and 'PrismBreak' in fx('Combo',65) and 'FlyWall' in fx('Combo',84))
    report('Checks','Status\tObservation',checks)
    print(collections.Counter(k for k,msg in checks),[msg for k,msg in checks if k=='FAIL'])
    assert all(k=='PASS' for k,msg in checks)
if __name__=='__main__' and sys.argv[-1]=='audit':audit()



def films():
    times=[];evidence=[]
    def assemble(name,w,h,hz,parts,side=False):
        path=str(out/(name+'.mp4'))
        cmd=[ff,'-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{w}x{h}','-framerate',str(hz),'-i','-']
        if not side:cmd+=['-vf','vflip']
        cmd+=['-an','-c:v','libx264','-crf','14','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart',path]
        count=0;tests=[]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as pipe:
            for j,part in enumerate(parts):
                k,lo,hi,idx=part[:4]
                assert 0<=lo<=idx<hi<=frames(k)
                info=k
                if side:
                    other,title,desc1,desc2=part[4:]
                    info+=' | '+other
                    assert hi<=frames(other)
                    screen=Image.new('RGB',(w,h),'#111021')
                    dr=ImageDraw.Draw(screen)
                    dr.rectangle((0,0,w,5),fill='#dcff38')
                    label(screen,30,39,f'BACKBEAT    /    {j+1:02}   ',24,'#dcff38')
                    label(screen,319,39,title,27)
                    label(screen,1356,39,'0.5 ×     /    30 FPS',20,'#86efde')
                    label(screen,23,551,desc1,25,'#ff9693')
                    label(screen,823,551,desc2,25,'#8affec')
                    for i in range(lo,hi):
                        for x,key in ((0,k),(800,other)):
                            tile=capture(key,i).resize((800,450),Image.Resampling.BILINEAR)
                            screen.paste(tile,(x,70))
                        dr.rectangle((0,581,w,586),fill='#29263a')
                        dr.rectangle((0,581,round(w*(i-lo+1)/(hi-lo)),586),fill='#a384ff')
                        if i==idx:tests.append((count+idx-lo,info,idx,np.asarray(screen.copy())))
                        pipe.stdin.write(screen.tobytes())
                else:
                    tests.append((count+idx-lo,k,idx,np.asarray(capture(k,idx))))
                    with (src/(k+'.rgb')).open('rb') as f:
                        f.seek(lo*size)
                        for i in range(lo,hi):
                            raw=f.read(size)
                            assert len(raw)==size
                            pipe.stdin.write(raw)
                times.append((name,count,round(count/hz,3),info,lo,hi-1,hz))
                count+=hi-lo
            pipe.stdin.close()
        assert not pipe.returncode
        n,secs=encoder.count_frames_and_secs(path)
        assert n==count and abs(secs-n/hz)<.04,(n,count,secs)
        for frame,k,idx,original in tests:
            raw=subprocess.check_output([ff,'-loglevel','error','-ss',f'{frame/hz:.8f}','-i',path,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','pipe:1'])
            shot=np.frombuffer(raw,'u1').reshape((h,w,3))
            mae=np.abs(shot.astype('i2')-original).mean()
            assert mae<8,(k,idx,mae)
            if (name=='TwinStages' and k=='Inward') or (side and k.startswith('Column')):Image.fromarray(shot).save(tmp/(name+'.png'))
            evidence.append((name,n,round(n/hz,4),k,frame,idx,round(mae,4)))
        print(path,n,n/hz,flush=True)
    assemble('TwinStages',1280,720,60,[
      ('Sluice',0,174,143),('Flood',0,103,68),('SurgePhase',0,61,29),('Inward',0,218,174),
      ('SurgeCarry',0,119,66),('SurgeOut',0,102,47),('Spire',0,165,121),('Mirror',0,97,62),
      ('PrismPhase',0,61,29),('Axis',0,178,135),('PrismCounter',0,117,91),
      ('Cross',0,91,58),('Combo',0,120,65),('PrismCarry',0,116,69),('PrismOut',0,102,47)])
    assemble('Footwork',1600,586,30,[
      ('Roll',4,110,75,'Jump','破堤鼓    /    迎着浪头跳','原地站立，被低浪带走','向前起跳，越过波头'),
      ('Flood',4,101,69,'RunIn','回灌    /    认准两条薄荷色内沿','跳起仍被水柱击中','往鼓手身边跑，站进两线之间'),
      ('Pair',4,99,62,'Mirror','双曝    /    远离两个扇形落点','停在标记内，跳起也会中招','锁定后向街面外侧走'),
      ('Row',4,114,58,'PrismCounter','横裁    /    换排后回身','沿原来那一排跳起，仍会被切中','移到前排，等扇收起再反打'),
      ('Column',4,172,135,'Axis','横裁转纵裁    /    等待第二次锁定','换排后原地起跳，仍留在纵裁内','留意头顶折扇，重新锁定后向右跑')
    ],True)
    report('Edit','File\tFirstFrame\tStartSeconds\tGroup\tSourceStart\tSourceEndInclusive\tFPS',times)
    report('Media','File\tFrames\tSeconds\tGroup\tFilmFrame\tSourceFrame\tMeanAbsRGB8',evidence)
if __name__=='__main__' and sys.argv[-1]=='film':films()


def camera_proof():
    def atlas(file,heading,items):
        w,h=772,434
        board=Image.new('RGB',(2*w+36,(h+54)*((len(items)+1)//2)+82),'#100e21')
        draw=ImageDraw.Draw(board)
        draw.rectangle((0,0,board.width,6),fill='#d5fa39')
        label(board,20,43,'BACKBEAT    /    05',25,'#d5fa39')
        label(board,310,43,heading,26)
        for n,(take,i,tag) in enumerate(items):
            x=12+n%2*(w+12);y=72+n//2*(h+54)
            label(board,x+6,y+19,tag,19)
            label(board,x+w-72,y+19,f'F{i:03}',17,'#84efed')
            board.paste(capture(take,i).resize((w,h),Image.Resampling.LANCZOS),(x,y+41))
        board.save(out/(file+'.png'))
    atlas('Stages','怒潮 SURGE    /    破堤鼓与回灌',[
        ('Inward',50,'起鼓   ·   拱形标记提示跳跃'),('Inward',75,'迎着波头起跳'),
        ('Inward',104,'第二拍间隔   ·   只留鼓点'),('Inward',152,'外场标红   ·   双箭指向安全带'),
        ('Inward',173,'高水柱生效   ·   鼓手身边无伤'),('Inward',195,'收招反击   ·   降血与架势')])
    atlas('Axes','折光 PRISM    /    双曝与两次锁定',[
        ('Mirror',48,'双曝   ·   锁住两块扇形落点'),('Mirror',62,'双柱落下   ·   向前排走开'),
        ('Axis',49,'横裁   ·   先往纵深换排'),('Axis',58,'横裁贯穿全街'),
        ('Axis',76,'换拍   ·   只保留折扇'),('Axis',85,'纵裁   ·   第二次锁定新的横坐标'),
        ('Axis',124,'向右跑出锁定列'),('Axis',135,'纵裁落下   ·   位置不再跟随')])
    grid([('Roll',75,430,410,'破堤鼓'),('Pair',61,430,320,'双曝'),('Flood',68,430,320,'回灌'),('Row',58,430,330,'横裁')],cols=2,w=460,h=310,title='复测  /  共用受击与专属碎片',file='HitAfter')
    grid([(k+tag,t,785,y,name+text) for k,name in [('Surge','怒潮'),('Prism','折光')] for tag,t,y,text in [('Phase',27,350,'   /   半血'),('Break',26,377,'   /   破势撤警'),('Out',31,375,'   /   落败'),('Out',101,389,'   /   收尾')]],4,394,384,'首领入半血、破势和退场','Finale')
    grid([(k+'Out',t,772,354,k+text) for k in ['Surge','Prism'] for t,text in [(40,'    /    清场'),(56,'    /    专属粒子已撤'),(101,'    /    正拍音符仍在')]],3,456,384,'收尾单独复现   /   弥音 J 触发 KO','Outro')
    grid([('SurgeInside',68,439,448,'距鼓手 2.83   /   无伤'),('SurgeOutside',68,439,448,'距鼓手 2.87   /   受击'),('LeftFlood',68,254,436,'贴边回灌   /   左侧 0.62'),
          ('SurgeShelter',68,919,435,'只剩左侧一块   /   安全'),('Coincident',61,645,433,'完全同点   /   一柱'),('Overlap',61,645,433,'落点重叠   /   只受一次'),
          ('Corner',49,189,363,'双曝切边   /   左上角'),('Corner',49,1091,363,'双曝切边   /   右上角'),('PrismEdge',50,427,544,'横裁贴近前沿')],3,470,362,'回灌安全带与镜像裁切    /    同镜头 1:1','Edges')
    grid([('Cross',16,743,416,'弥音   /   第一次接触'),('Cross',46,740,420,'仍有架势   /   横裁未撤'),('Cross',58,744,432,'横裁生效   /   受击'),
          ('Combo',45,765,355,'阿拍   /   影子与横裁同屏'),('Combo',58,760,358,'横裁生效   /   终场继续'),('Combo',65,761,363,'落槌破势   /   当帧撤警'),
          ('SurgeCarry',66,1060,350,'怒潮   /   实墙碰撞'),('PrismCarry',66,1060,350,'折光   /   实墙碰撞'),('PrismCarry',85,1037,350,'折光   /   回弹')],3,510,410,'连段、打断、实墙承接    /    共用反馈保留','Layers')
    cases=[('Inward',75,540,417,'破堤鼓    /    越浪'),('RunIn',55,561,425,'回灌   /   向内'),('Mirror',53,412,459,'双曝   /   离开落点'),('Axis',50,545,401,'横裁   /   换排'),('Axis',123,563,435,'纵裁   /   左右走开')]
    grid([pair for source in cases for pair in (source,source)],2,582,380,'同帧色彩与灰度','Mono',True)
    for f,k,i in [('Surge','Inward',173),('Prism','Mirror',62),('Relock','Axis',85)]:capture(k,i).save(out/(f+'.png'))
if __name__=='__main__' and sys.argv[-1]=='proof':camera_proof()

