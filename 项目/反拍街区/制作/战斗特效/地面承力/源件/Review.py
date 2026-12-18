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



def compare(name='Trial',final=False):
    pairs=[('ApaiPrism',45),('MioPrism',45),('ApaiPrism',65),('MioPrism',66),('ApaiMiddle',65),('MioMiddle',69)]
    cols=['原光弧','原图移到接触区','地面版' if final else '仅保留实打']
    w=622;h=278;bar=42
    board=Image.new('RGB',(3*(w+8)+8,len(pairs)*(h+8)+bar+8),'#131022')
    for i,caption in enumerate(cols): label(board,12+(w+8)*i,22,caption,18,'#97feee' if i==2 else '#f4f1ff')
    for j,(k,f) in enumerate(pairs):
        tiles=[Image.open(src/(k+'_'+tag+'_'+str(f)+'.png')) for tag in ['orig','shift','clear']]
        if final:tiles[2]=capture(k,f)
        for i,v in enumerate(tiles):
            x=8+(w+8)*i;y=bar+j*(h+8)
            board.paste(v.crop((478,239,478+w,239+h)),(x,y))
            caption=('阿拍' if k.startswith('A') else '弥音')+('  24    硬扛' if f==45 else '  44    破势' if 'Prism' in k else '  44    追打')
            ImageDraw.Draw(board).text((x+6,y+2),caption,font=font(14),fill='#f5ffaf',stroke_width=2,stroke_fill='#100c21')
    board.save((out if final else tmp)/(name+'.png'))

def audit():
    data=read('OnCamera');events=read('Events');cels=read('Cels')
    by=collections.defaultdict(list); layers=collections.defaultdict(list);groups=collections.defaultdict(list)
    proof=[]; checks=[];same=[];rings=[];totals=collections.Counter()
    for a in data:by[a['Take']].append(a)
    for e in events:
        if e['Cue'] in ('Break','Hit','Armored'):groups[e['Take']].append(e)
    for c in cels:layers[c['Take'],int(c['F'])].append(c)
    def test(name,v): checks.append(('PASS' if v else 'FAIL',name))
    test('28 x 99 frames',len(data)==2772 and len(by)==28 and all(len(x)==frames(k)==99 for k,x in by.items()))
    step=[0,3,6,8,11,14,18,21,24,27,30,34,38,41,44,47,50,54,57]
    clocks=read('Clock')
    test('122 normalized samples in Unity',len(clocks)==122 and all(x['Expected']==x['Actual'] for x in clocks))
    for k,raw in by.items():
        mio=k.startswith('Mio');family='MioSuper' if mio else 'BeatSuper';isprobe=k.endswith(('Rise','Land'))
        ev=groups[k]
        on=[r for r in raw if r['Active']=='True']
        air=k.endswith(('Early','Return','Land','Miss'));g2=not air;g3=not g2 if isprobe else g2
        test(k+' ticks 0..59 on the unmodified action clock',set(int(x['Age']) for x in on)==set(range(60)))
        test(k+' no residual panel',all(r['Active']=='True' or not r['Bed'] for r in raw))
        test(k+' correct event count and ages',[int(x['Age']) for x in ev]==([] if k.endswith('Miss') else [8,24,44]))
        ok=[];held=0
        for r in on:
            i,n=int(r['F']),int(r['Age']);bed=r['Bed']
            low=(g3 if n>=38 else g2 if n>=18 else False)
            cells=[c for c in layers[k,i] if 'Super' in c['Key']]
            if len(cells)!=1:ok.append(False);continue
            c=cells[0];id=max(j for j,x in enumerate(step) if x<=n)
            cols,rows=((3,7) if mio else (2,10)) if low else (4,5)
            ok.append(bed==family+('Ground' if low else '') and c['Key']==bed and c['Order']=='-14' and c['Alpha']=='1' and
                c['Flip']==str(int(r['Face'])<0) and abs(float(c['X'])-float(r['ActorX']))<1e-4 and abs(float(c['Y'])+.75)<1e-4 and
                abs(float(c['CelX'])-(id%cols)/cols)<1e-5 and abs(float(c['CelY'])+(id//cols)/rows)<1e-5)
            totals[bed]+=1
            if raw[i-1]['Age']==r['Age']:held+=1
        test(k+' single panel, original ages, UV, height, direction and order',all(ok))
        if k.endswith('Miss'):test(k+' no active impact',all('Super' in c['Key'] for c in cels if c['Take']==k))
        if isprobe:
            test(k+' new branch at 38, same pose source at 24',all(('Ground' in x['Body'])==g3 for x in on if x['Age']=='44') and all(('Ground' in x['Body'])==g2 for x in on if x['Age']=='24'))
            continue
        if k.endswith('Middle'):test(k+' break while grounded',ev[1]['Cue']=='Break' and ev[1]['ZAfter']==ev[1]['VzAfter']==ev[2]['HeightBefore']=='0' and ev[2]['ZAfter']=='0.005')
        if k.endswith('Hold'):test(k+' three armor contacts',all(e['Cue']=='Armored' and e['ZAfter']=='0' for e in ev))
        if 'Lock' in k:test(k+' simulated prior launch lock',ev[0]['Cue']=='Break' and ev[0]['ZAfter']=='0' and ev[1]['Cue']==ev[2]['Cue']=='Hit')
        if k.endswith(('Early','Return')):test(k+' real launch',ev[0]['ZAfter']=='0.005' and float(ev[0]['VzAfter'])>0 and float(ev[1]['HeightBefore'])>1.8)
        for e in ev:
            i,n=int(e['F']),int(e['Age']);r=raw[i];name=e['Cue'] if e['Cue']!='Hit' else e['Move']
            hits=[c for c in layers[k,i] if c['Key']==name];low=n!=8 and g2
            dx=dy=0
            if low and name==e['Move']:
                if n==24:dx,dy=(-.08,-.96) if mio else (-.2,-.68)
                if n==44:dx,dy=.20,-.31
            dx*=int(e['Dir'])
            test(k+' '+str(n)+' mount '+name,len(hits)==1 and abs(float(hits[0]['X'])-float(e['Cx'])-dx)<1e-4 and abs(float(hits[0]['Y'])+1.8-float(e['Cz'])-dy)<1e-4 and hits[0]['Flip']==str(int(e['Dir'])<0))
            if n==24 and not mio:test(k+' echo age and pose',r['EchoAge']=='24' and ('EchoGround' in r['Echo'])==g2 and r['Echo']!='-')
            if n!=8:test(k+' '+str(n)+' pose and panel agree',('Ground' in r['Body'])==low)
            before=np.asarray(Image.open(src/f'{k}_orig_{i}.png').convert('RGB'))
            now=np.asarray(capture(k,i))
            if not low:
                same.append((k,i,n,int(np.count_nonzero((before!=now).any(2)))))
            if n==24 and k.endswith('Prism'):
                clear=np.asarray(Image.open(src/f'{k}_clear_{i}.png').convert('RGB')).astype('i2')
                for which,v in [('original',before),('translate',np.asarray(Image.open(src/f'{k}_shift_{i}.png').convert('RGB'))),('ground',now)]:
                    mark=np.max(np.abs(v.astype('i2')-clear),axis=2)>=36
                    ys,xs=np.where(mark)
                    rings.append((k,i,which,len(ys),int(mark[:343].sum()),int(mark[458:520].sum()),round(float(ys.mean()),1)))
            proof.append((k,i,n,e['Cue'],e['Move'],r['Bed'],r['Body'],r['Echo'],e['HeightBefore'],e['ZAfter'],e['VzAfter'],e['Broken'],e['Dir'],dx,dy))
    test('opening + air match original Unity renders',len(same)==30 and not any(r[-1] for r in same))
    test('ground 24 leaves the upper and warning bands readable',all(r[4]+r[5]==0 for r in rings if r[2]=='ground'))
    report('Contacts','Take\tF\tAge\tCue\tMove\tBed\tBody\tEcho\tHeightBefore\tZAfter\tVzAfter\tBroken\tDirection\tMountX\tMountY',proof)
    report('Match','Take\tF\tAge\tPixelDifferences',same)
    report('Bands','Take\tF\tVariant\tPixels\tAbove343\tRows458to519\tMeanY',rings)
    report('Checks','Status\tTest',checks)
    print('Checks',len(checks),'events',len(proof),'same',len(same),'bed draws',totals,rings)
    print('Failure', [message for code,message in checks if code=='FAIL'][:20])
    assert all(c[0]=='PASS' for c in checks)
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
                    label(screen,1188,39,'0.5 ×     /    30 FPS',20,'#86efde')
                    label(screen,23,538,desc1,25,'#ff9693')
                    label(screen,745,538,desc2,25,'#8affec')
                    for i in range(lo,hi):
                        for x,key in ((0,k),(724,other)):
                            tile=cut(key,i,490 if key.endswith(('Left','Return')) else 797 if not key.endswith(('Crown','Silence')) else 670,320,720,430)
                            screen.paste(tile,(x,70))
                        dr.rectangle((0,568,w,573),fill='#29263a')
                        dr.rectangle((0,568,round(w*(i-lo+1)/(hi-lo)),573),fill='#a384ff')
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
            if (name=='Ground' and k=='ApaiPrism') or (side and k.startswith('ApaiMiddle')):Image.fromarray(shot).save(tmp/(name+'.png'))
            evidence.append((name,n,round(n/hz,4),k,frame,idx,round(mae,4)))
        print(path,n,n/hz,flush=True)

    full=[];paired=[]
    for tag,title,tick in [('Prism','折光    前两拍硬扛，最后击飞',45),('Middle','折光    第二拍破势，继续地面追打',45),('Early','折光    首拍挑起，沿用高位',48),('Left','折光    反向交叉与横抽',45),('Crown','绝响    三次地面承力',65),('Silence','静默    低环预警中出手',45)]:
        full.extend([(prefix+tag,9,99,tick) for prefix in ('Apai','Mio')])
        paired.append(('Apai'+tag,9,99,tick,'Mio'+tag,title,'阿拍   /   全频反拍','弥音   /   满贯终场'))
    full.extend([('ApaiMiss',9,99,44),('MioMiss',9,99,44)])
    assemble('Ground',1280,720,60,full)
    assemble('Partners',1444,574,30,paired,True)
    report('Film','Movie\tStart\tSecs\tTake\tFrom\tTo\tHz',times)
    report('Readback','Movie\tN\tSeconds\tTake\tFilmFrame\tLocal\tMAE',evidence)
def boards():
    compare('Compare',True)
    pts=[]
    for actor,artist in [('Apai','阿拍'),('Mio','弥音')]:
        for tag,result in [('Prism','硬扛'),('Middle','二拍破势'),('Early','首拍挑起')]:
            k=actor+tag
            for v in read('Contacts',out):
                if v['Take']==k:
                    n=int(v['Age']);frame=int(v['F'])
                    pts.append((k,frame,795,263 if tag=='Early' and n>8 else 411,artist+'   '+result+'     /    '+str(n).zfill(2)+'  '+{'Armored':'架势承力','Break':'破势','Hit':'命中'}[v['Cue']]))
    grid(pts,3,608,274,'三次接触     /    8    24    44    行动帧','Three')
    pts=[]
    for tag,title in [('Left','折光   反向'),('Hold','折光   保持架势'),('Surge','怒潮'),('Silence','静默'),('Crown','绝响'),('LockLeft','折光   禁止再挑起的验证起点')]:
        for actor,artist in [('Apai','阿拍'),('Mio','弥音')]:
            k=actor+tag;x=488 if 'Left' in tag else 665 if tag in ('Silence','Crown') else 800
            n=44 if tag=='Hold' else 24
            i=int(next(z['F'] for z in read('Contacts',out) if z['Take']==k and int(z['Age'])==n))
            pts.append((k,i,x,403,artist+'    /   '+title+'    /    '+str(n)))
    grid(pts,2,664,250,'左右、预警与后排剪影','Crowds')
    tiles=[]
    for tag,name in [('ApaiLock','阿拍   夹击'),('MioLock','弥音   横抽'),('ApaiMiddle','阿拍   地面落槌'),('MioMiddle','弥音   终结横挥')]:
        n=24 if 'Lock' in tag else 44
        f=int(next(v['F'] for v in read('Contacts',out) if v['Take']==tag and int(v['Age'])==n))
        tiles.append((name,tag,f))
    board=Image.new('RGB',(1390,955),'#111023')
    for i,title in enumerate(['受力姿势','原始挂点','地面挂点与光弧']):label(board,14+i*460,24,title,20,'#b6ff51')
    for j,(title,tag,f) in enumerate(tiles):
        for i,im in enumerate((Image.open(src/f'{tag}_pose_{f}.png'),Image.open(src/f'{tag}_clear_{f}.png'),capture(tag,f))):
            board.paste(im.crop((570,302,1020,493)),(10+460*i,74+224*j))
        label(board,13,58+j*224,title,15,'#fffbf1')
    board.save(out/'Mounts.png')
    for name in ['ApaiPrism','MioPrism','ApaiMiddle','MioMiddle']:
        capture(name,45).save(out/(name+'.png'))
if __name__=='__main__':audit();boards();films()



