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
    by=collections.defaultdict(list);index=collections.defaultdict(list)
    for r in rows:by[r['Take']].append(r)
    for o in objs:
        if o['Key'] in book:index[o['Take'],int(o['Local'])].append(o)
    def get(k,t):return by[k][int(t)]
    def fx(k,t):return get(k,t)['Active'].split(',')
    def event(k,key,threat=None):return [int(x['Local']) for x in cues if x['Take']==k and x['Cue']==key and (threat==None or x['Threat']==threat)]
    def passed(text,ok):checks.append(('PASS' if ok else 'FAIL',text))
    checks=[];summary=[];zones=[];bad=[];diffs=[];angles=[]
    passed(f'{len(by)} groups, {len(rows)} frames, player rendered',len(by)==29 and len(rows)==7654 and all(len(v)==frames(k) and all(r['Pose']!='-' and int(r['Local'])==i for i,r in enumerate(v)) for k,v in by.items()))
    passed('14 of 14 effects used',len(book)==14 and book.keys()<={o['Key'] for o in objs})
    for key,item in book.items():
        s=[o for o in objs if o['Key']==key]
        ranges=collections.defaultdict(list)
        for o in s:ranges[o['Take']].append(int(o['Local']))
        summary.append((key,len(item['steps']),sum(item['steps']),item['order'],len(s),len(ranges),'; '.join(f'{k} {min(v)}-{max(v)}' for k,v in ranges.items())))
        passed(f'{key} rendered with native order {item["order"]}',bool(s) and all(int(o['Order'])==item['order'] for o in s))
    report('Visible','Key\tCels\tTicks\tOrder\tDraws\tTakes\tSpanPerTake',summary)
    for r in rows:
        k,i=r['Take'],int(r['Local'])
        phase=r['Phase'];threat=r['Threat']
        warn=phase=='Windup';act=phase=='Active';feint=phase=='Feint'
        expect=[]
        def y(d):return -1.8+.56*d
        def zone(key,lo,hi):expect.append((key,55.9,lo,72.1,hi))
        if (warn or act) and threat in {'ZeroMute','ZeroCrash'}:
            key=('Warn' if warn else 'Fire')+threat
            if threat=='ZeroMute':
                a=float(r['Line'])-.94;b=a+1.88
                zone(key,y(-3.05),y(a));zone(key,y(b),y(3.05))
                zone('ZeroSafe',y(a),y(b))
                if act:
                    zone('ZeroCurtain',y(a),y(a)+3.95);zone('ZeroCurtain',y(3.05),y(3.05)+3.95)
            else:zone(key,y(-3.05),y(3.05))
        current=[o for o in index[k,i] if book[o['Key']]['controlled']]
        keys=[o['Key'] for o in current]
        wanted=[v[0] for v in expect]
        if feint and threat=='ZeroCrash':wanted.append('ZeroCrashGap')
        if sorted(keys)!=sorted(wanted):bad.append((k,i,'keys',keys,wanted))
        for name in set(x[0] for x in expect):
            objects=sorted([o for o in current if o['Key']==name],key=lambda o:float(o['Y']))
            for x,o in zip(sorted(v for v in expect if v[0]==name),objects):
                bounds=tuple(float(o[a]) for a in ('MinX','MinY','MaxX','MaxY'))
                d=max(abs(a-b) for a,b in zip(bounds,x[1:]))
                diffs.append(d)
                if d>.00015:bad.append((k,i,name,x,bounds,d))
                zones.append((k,i,name,*[f'{v:.5f}' for v in (*x[1:],*bounds)],round(d*72,5)))
    report('Zones','Take\tLocal\tKey\tExpectedLeft\tExpectedBottom\tExpectedRight\tExpectedTop\tActualLeft\tActualBottom\tActualRight\tActualTop\tMaxErrorPx',zones)
    print('Drawn bounds',len(zones),'max px err',max(diffs,default=0)*72,'bad',len(bad),bad[:1])
    passed(f'{len(zones)} projected rectangles match renderer bounds, max error {max(diffs,default=0)*72:.5f} px, no early/late draws',not bad)
    passed('Entry engages at court with 520 HP and 135 poise',get('Entry',0)['Hp']=='520' and get('Entry',0)['Poise']=='135' and get('Entry',0)['Stage']=='ZeroCourt' and event('Entry','ZeroArena')==[1])
    passed('Summit through 55, ZeroCourt at 56, intro event at 57',get('Approach',55)['Stage']=='Summit' and get('Approach',56)['Stage']=='ZeroCourt' and event('Approach','ZeroArena')==[57])
    passed('Camera at X64 in all court frames',all(float(r['Camera'])==64 and float(r['Center'])==64 for r in rows if r['Form']!='None'))
    passed('Only three dedicated stage prefabs after entry',all(r['Stage']==('ZeroCourt' if r['Form']=='Silence' else 'ZeroCourtLive' if int(r['Outro'])>=43 and r['Result']=='Cleared' else 'ZeroRift') for r in rows if r['Form']!='None'))
    passed('Cast renders shift and crown',all(r['BossPose'].startswith('Zero_Crown_') for r in rows if r['Form'] in {'Shifting','Crown'} and r['Result']=='Playing'))
    for k,v in by.items():
        piv=event(k,'ZeroShift')
        if not piv:continue
        a=piv[0];toc=event(k,'ZeroCrown')[0];seq=v[a:toc]
        passed(k+' transition 78 action frames, no damage, phase or victory leak',len(seq)==78+(18 if k=='Pause' else 0) and {int(r['Shift']) for r in seq}==set(range(78)) and all(r['Form']=='Shifting' and r['Threat']=='None' and r['Result']=='Playing' and 'ZeroShift' in r['Active'] and not {'Win','KO'} & set(r['Active'].split(',')) and r['HeroHp']=='116' and r['Hp']=='0' and r['Score']==seq[0]['Score'] and r['Energy']==seq[0]['Energy'] and r['Super']==seq[0]['Super'] for r in seq) and v[toc]['Hp']=='700' and v[toc]['Poise']=='155' and 'ZeroCrown' in fx(k,toc) and 'ZeroShift' not in fx(k,toc))
    passed('Stopped pose, cel and world clock for 18 frames, resume next tick',len({(r['World'],r['BossPose'],o['CelX'],o['CelY']) for r in by['Pause'][52:71] for o in index['Pause',int(r['Local'])] if o['Key']=='ZeroShift'})==1 and int(get('Pause',71)['Shift'])==int(get('Pause',52)['Shift'])+1)
    for k in ('Shift','Mirror','Front','Rear','EdgeL','EdgeR','LeftShift','Encore','Punish'):
        passed(k+' both avoided, two evade events and no hits',event(k,'TakeHit')==[] and event(k,'ZeroEvade')==[176,252] and all('ZeroEvade' in fx(k,i) for i in (176,252)))
    for k,expect in [('Inside',[]),('Exact',[]),('Outside',[166]),('Stand',[166,242]),('HighJump',[166,242]),('MissJump',[242]),('EarlyJump',[242])]:
        passed(k+' hit frames '+str(expect),event(k,'TakeHit')==expect)


    for a,b,key in [(94,166,'WarnZeroMute'),(166,176,'FireZeroMute'),(176,194,'ZeroCrashGap'),(194,242,'WarnZeroCrash'),(242,252,'FireZeroCrash')]:
        passed(f'{key} {b-a} visible frames in Shift',key not in fx('Shift',a-1) and key not in fx('Shift',b) and all(key in fx('Shift',i) for i in range(a,b)))
    for k,cent in [('Shift',-1.1),('Rear',1.1)]:
        passed(k+' fixed lane, opposite sign',float(get(k,94)['HeroY'])*cent<0 and all(float(r['Line'])==cent for r in by[k][94:176]))
    passed('Mute hits despite jumping, crash misses high jump and hits early landing',float(get('HighJump',166)['Z'])>1 and min(float(get('Shift',i)['Z']) for i in range(242,252))>.82 and float(get('EarlyJump',242)['Z'])<.82)
    for th in ['ZeroMute','ZeroCrash']:
        hit=[(e['Take'],int(e['Local'])) for e in cues if e['Cue']=='TakeHit' and e['Threat']==th]
        passed(f'{th} {len(hit)} contacts with both layers',len(hit)>0 and all({'TakeHit',th+'Hit'}<=set(fx(k,i)) and 'ZeroEvade' not in fx(k,i) for k,i in hit))
    for k,f1 in [('Break',136),('CrashBreak',214)]:
        passed(k+' cancel warning on true break',event(k,'Break')==[f1] and 'ZeroBreak' in fx(k,f1) and 'Break' in fx(k,f1) and not any(t>=f1 for t in event(k,'Fire')))
    for k,i in [('Win',136),('FinalMio',136),('Encore',275)]:
        passed(k+' crown defeat, release at outro 43',event(k,'KO')==[i] and event(k,'Win')==[i+20] and 'ZeroOut' in fx(k,i) and 'Win' in fx(k,i+20) and get(k,i+62)['Stage']=='ZeroRift' and get(k,i+63)['Stage']=='ZeroCourtLive' and 'ZeroOut' not in fx(k,i+63))
    for k in ['Rush','CrownRush']:
        passed(k+' second warning for rush',len(event(k,'Warn','ZeroRush'))==2 and len(event(k,'Fire','ZeroRush'))==2 and 'WarnZeroReturn' in fx(k,event(k,'Warn','ZeroRush')[1]))
    for k in ['Cut','CrownCut']:passed(k+' pillar',all(x in fx(k,event(k,'Fire','ZeroCut')[0]) for x in ['MuteBeam','FireZeroCut']))
    passed('Old ring remains',event('Ring','Fire','ZeroRing')==[61] and 'FireZeroRing' in fx('Ring',61))
    passed('Mio ultimate in warning and active with safe band visible',all({'MioSuper','ZeroSafe'}<=set(fx('Combo',i)) for i in (127,144,165,166)))
    passed('Recovery allows retaliation',get('Punish',275)['Phase']=='Recovery' and get('Punish',275)['Hp']!=get('Punish',274)['Hp'])
    report('Checks','Status\tObservation',checks)
    print(collections.Counter(a for a,b in checks),[msg for a,msg in checks if a=='FAIL'])
    assert all(a=='PASS' for a,msg in checks)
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
            if (name=='ZeroCourt' and k=='Encore') or (side and k.startswith('EarlyJump')):Image.fromarray(shot).save(tmp/(name+'.png'))
            evidence.append((name,n,round(n/hz,4),k,frame,idx,round(mae,4)))
        print(path,n,n/hz,flush=True)

    assemble('ZeroCourt',1280,720,60,[
      ('Approach',10,137,58),('Ring',3,110,61),('Cut',4,107,58),('Rush',4,197,161),
      ('Shift',3,286,48),('Rear',90,287,167),('HighJump',114,184,166),('MissJump',191,276,242),
      ('CrownCut',90,202,146),('CrownRush',91,299,243),('Combo',96,190,166),
      ('Break',99,177,139),('CrashBreak',161,274,214),('Encore',3,458,403)])
    assemble('TwoBeats',1600,586,30,[
      ('Stand',92,193,166,'Front','万籁禁区    /    朝屏幕下方换排','留在高幕下，受击碎片向下撕开','沿纵深走进两条亮线之间'),
      ('HighJump',94,192,167,'Rear','万籁禁区    /    朝屏幕上方换排','原地起跳，高幕仍会命中','先拉开身位，再向画面上方移入安全带'),
      ('MissJump',176,281,243,'Front','归零崩拍    /    升起前的拱形提示','停在上一拍的安全带，低冲击打实','看到头顶拱形，等地面蓄势后起跳'),
      ('EarlyJump',186,275,243,'Shift','归零崩拍    /    起跳时机','起跳过早，落地前被低冲击扫到','波峰抬起时，身体已越过低冲击'),
      ('Combo',114,177,166,'Break','能否打断    /    架势与真破','弥音终场未破势，高幕继续生效','仅余一点架势，刺拳破势后当帧撤警'),
      ('EdgeR',94,192,166,'Rear','贴墙观察    /    同一条远侧安全带','贴近冠冕，角色轮廓部分重叠','拉开横向身位，弥音与冠冕分开')
    ],True)
    report('Edit','File\tFirstFrame\tStartSeconds\tGroup\tSourceStart\tSourceEndInclusive\tFPS',times)
    report('Media','File\tFrames\tSeconds\tGroup\tFilmFrame\tSourceFrame\tMeanAbsRGB8',evidence)
if __name__=='__main__' and sys.argv[-1]=='film':films()

def proof():
    def atlas(file,heading,items):
        w,h=772,434
        board=Image.new('RGB',(2*w+36,(h+54)*((len(items)+1)//2)+82),'#100e21')
        draw=ImageDraw.Draw(board)
        draw.rectangle((0,0,board.width,6),fill='#bf9dff')
        label(board,20,43,'BACKBEAT    /    07',25,'#bf9dff')
        label(board,310,43,heading,26)
        for n,(take,i,tag) in enumerate(items):
            x=12+n%2*(w+12);y=72+n//2*(h+54)
            label(board,x+6,y+19,tag,19)
            label(board,x+w-72,y+19,f'F{i:03}',17,'#84efed')
            board.paste(capture(take,i).resize((w,h),Image.Resampling.LANCZOS),(x,y+41))
        board.save(out/(file+'.png'))
    atlas('Rift','零号天井    /    同一处街面，三种演出',[
        ('Approach',55,'断讯廊   ·   即将抵达接战线'),('Approach',57,'零号天井   ·   升降闸切入'),
        ('Approach',111,'静默   ·   发射环闭合'),('Encore',15,'第一条生命归零   ·   转形开始'),
        ('Encore',48,'唱片破开，旧威胁撤去'),('Encore',87,'装置展开，尚未复播'),
        ('Encore',275,'绝响落败   ·   反打实击'),('Encore',414,'同一座天井   ·   全城复播')])
    atlas('Pressure','绝响 ZERO    /    高幕换排，崩拍起跳',[
        ('Front',154,'前排安全   ·   走向屏幕下方'),('Front',166,'高幕落下   ·   安全带保持亮起'),
        ('Rear',151,'后排安全   ·   走向屏幕上方'),('Rear',166,'弥音进入内沿   ·   高幕无伤'),
        ('Rear',185,'接续间隔   ·   旧地标撤去'),('Rear',223,'独立预告   ·   拱形上箭铺向两侧'),
        ('Rear',245,'全屏低冲击   ·   跃过波峰'),('Rear',255,'收招   ·   断环表示避开')])
    grid([('Shift',166,614,369,'安全带在近侧'),('Mirror',167,622,356,'安全带在远侧'),('EdgeR',167,1030,335,'靠墙重叠'),('Shift',125,638,455,'预警')],2,624,484,'复验   /   让开安全带，减少高幕亮纹','CurtainAfter')
    grid([('Inside',166,653,433,'边内 2 厘米'),('Exact',166,653,433,'正好压线'),('Outside',166,653,433,'边外 2 厘米'),
          ('HighJump',167,713,354,'跳起仍中高幕'),('EarlyJump',243,671,421,'过早起跳   /   低冲击命中'),('Rear',244,851,351,'脚位与腾空身体分离'),
          ('EdgeL',168,226,390,'左侧贴墙'),('EdgeR',167,1057,386,'右侧贴墙   /   背后重叠'),('Rear',167,822,373,'横向拉开距离')],3,495,387,'安全带边界、贴墙与起跳    /    同镜头 1:1','Edges')
    grid([('Break',135,705,364,'万籁禁区   /   破势前一刻'),('Break',136,705,364,'破势撤警'),('Break',143,705,364,'冠冕裂片'),
          ('CrashBreak',213,705,361,'崩拍   /   破势前一刻'),('CrashBreak',214,705,361,'破势撤警'),('Combo',166,718,373,'未破势   /   终场与高幕并存'),
          ('Encore',275,724,328,'空中反击   /   决胜'),('Encore',286,724,334,'落败   /   唱片回散'),('FinalMio',294,717,387,'胜利时仍有正拍提示')],3,520,414,'破势、落败和胜利压印','Layers')
    grid([('Ring',61,672,384,'静默   /   贴地低环'),('Cut',58,656,330,'静默   /   落点'),('Rush',155,260,363,'静默   /   回冲'),
          ('CrownCut',146,687,341,'绝响   /   静音柱'),('CrownRush',179,260,319,'绝响   /   回冲预兆'),('CrownRush',249,604,354,'绝响   /   第二次冲刺')],3,520,402,'两条生命共用旧招','Legacy')
    cases=[('Shift',48,702,316,'转形   /   冷色唱纹'),('Front',157,660,447,'安全带   /   近侧'),('Rear',166,821,412,'安全带   /   远侧'),('Rear',184,779,317,'接续   /   拱形上箭'),('Rear',244,826,369,'归零崩拍   /   腾空')]
    grid([pair for source in cases for pair in (source,source)],2,612,405,'同帧彩色与去色','Mono',True)
    for f,k,i in [('Reveal','Shift',48),('Mute','Front',166),('Crash','Rear',245),('Live','Encore',423),('Near','Shift',166)]:capture(k,i).save(out/(f+'.png'))
if __name__=='__main__' and sys.argv[-1]=='proof':proof()



def inspect_clearance():
    item=next(s for s in json.loads((root/'源件/Cels.json').read_text())['items'] if s['key']=='ZeroCurtain')
    w,h=item['w'],item['h']
    atlas=Image.open(tmp/'Baked/ZeroCurtain.png')
    check=[]
    for i in range(len(item['steps'])):
        y=3+i*(h+6)
        a=atlas.crop((3,y,w+3,y+h)).getchannel('A')
        clear=h-a.getbbox()[3]
        height=3.95*clear/h
        check.append((i,clear,h,round(height,5),round(72*height,3),75.8016,a.crop((0,h-48,w,h)).getextrema()[1]))
        assert height>1.0528
    report('Clearance','Cell\tTransparentRows\tCellHeight\tWorldClearance\tScreenClearancePx\tSafeLanePx\tMaxAlphaBottom48',check)
if __name__=='__main__' and sys.argv[-1]=='alpha':inspect_clearance()

