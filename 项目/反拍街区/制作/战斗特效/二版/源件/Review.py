from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import sys,csv,json,numpy as np,subprocess,collections,imageio_ffmpeg
home=Path(__file__).resolve().parents[1]
dest=home/'预览'
tmp=Path(sys.argv[1])
review=tmp/'Review'
prev=tmp/'BaselineShots'
ff=imageio_ffmpeg.get_ffmpeg_exe()
W,H=1280,720
size=W*H*3
def capture(key,idx,src=review):
    with (src/(key+'.rgb')).open('rb') as f:
        f.seek(size*idx)
        return Image.frombytes('RGB',(W,H),f.read(size),'raw','RGB',0,-1)
def font(n,bold=True):return ImageFont.truetype('C:/Windows/Fonts/'+('msyhbd.ttc' if bold else 'msyh.ttc'),n)
def tile(key,idx,x,y,w,h,src=review):
    return capture(key,idx,src).crop((x-w//2,y-h//2,x+w//2,y+h//2))
def check(grid,cols=3,ww=464,hh=242,src=review):
    img=Image.new('RGB',(cols*ww,(len(grid)+cols-1)//cols*hh))
    for j,(k,i,x,y) in enumerate(grid):
        img.paste(tile(k,i,x,y,ww,hh,src),(j%cols*ww,j//cols*hh))
        ImageDraw.Draw(img).text((j%cols*ww+6,j//cols*hh+2),f'{k} {i}',fill='white',font=font(14),stroke_width=2,stroke_fill='black')
    img.save(tmp/'Check.png')
if __name__=='__main__' and sys.argv[-1]=='check':
    check([(k,i,x,y) for k,frames,x,y in (
    ('Hammer',[17,52,68,77,89,90],650,410),('Scoop',[22,35,51],680,354),('Echo',[46,58,64],665,375),('Guard',[21,56,70],721,410),('Brawl',[52,64,79],654,400)) for i in frames],hh=296)


prev=tmp/'Matched'
early=tmp/'Early'
fg='#F5F3FF';jade='#CBFF2A';cy='#3FFBF6';muted='#bab7db';bg='#111020'
def title(im,x,y,text,n=23,c=fg):
    ImageDraw.Draw(im).text((x,y),text,font=font(n),fill=c,anchor='lm')
def twocol(rows,ww=480,hh=228,name='Matched',left='首版特效',right='二版特效',old=prev):
    pad=10;wid=ww*2+pad*3;header=66;pitch=hh+42
    img=Image.new('RGB',(wid,header+pitch*len(rows)+pad),bg)
    title(img,15,32,'BACKBEAT    /    '+left,24,muted)
    title(img,ww+24,32,right,24,jade)
    for row,(k,i,x,y,note) in enumerate(rows):
        yy=header+row*pitch
        draw=ImageDraw.Draw(img)
        draw.line((pad,yy,wid-pad,yy),fill='#484165',width=1)
        title(img,15,yy+20,note,19)
        title(img,wid-95,yy+20,'F %03d'%i,17,cy)
        for z,src in enumerate([old,review]):
            img.paste(tile(k,i,x,y,ww,hh,src),(pad+(ww+pad)*z,yy+40))
    img.save(dest/(name+'.png'))
def panel():
    twocol([('Hammer',17,610,424,'J    刺拳'),('Hammer',52,613,425,'U    落槌接触'),('Hammer',68,622,430,'U    碎墨向后散开'),
          ('Hammer',77,707,429,'L + J    抢拍'),('Scoop',22,684,434,'L + K    抄底'),('Scoop',51,711,303,'空 U    重锤')])
    twocol([('Echo',58,665,383,'反拍  /  本体身后的返格双箭'),('Echo',64,663,366,'反拍  /  跨排错刃，第二次冲击露出'),
        ('Twister',73,553,413,'黑胶旋风  /  双目标收窄卷纹'),('Sync',96,706,364,'切分  /  上挑电平避开重击核心')],hh=296,name='Tune',
        left='二版初测',right='调整后',old=early)
    twocol([('Brawl',53,760,410,'双人落槌与锁线'),('Brawl',73,760,410,'余墨散开，预警收束'),('Brawl',84,760,410,'低音波进入街面')],ww=620,hh=308,name='Crowd')
    twocol([('Finish',26,597,406,'仍有对手  /  击倒接触'),('FinalHit',26,597,406,'最后一人  /  命中即切到胜利起姿')],ww=490,hh=265,name='LastHit')
    capture('Brawl',54).save(dest/'Live.png')
    capture('Echo',64).save(dest/'Combo.png')
discs=[
 ('Sample','Echo_off',64,654,380,'双采样','青环之后，黄芯二次爆开'),
 ('Cross','Echo_off',60,632,346,'跨轨','错开的青刃切入后排'),
 ('Refund','Echo_off',58,667,380,'倒带','返格双箭从身后折回'),
 ('PitchOnly','Pitch_off',70,620,342,'升调','首脚下方三层托举'),
 ('SpringOnly','Pitch_off',148,660,403,'弹簧板','第二次着地，弹簧伸展'),
 ('Float','Float_off',96,695,301,'浮游','额外空掠带出三道翼纹'),
 ('Guard','Guard_off',72,683,417,'破音','裂波传到身后'),
 ('Twister','Twister_off',76,550,404,'黑胶旋风','双人向内回卷'),
 ('Sync','Sync_off',96,695,385,'切分','重拳向上挑飞')]
def vinyl():
    w,h=456,276;top=80;pitch=h*2+113
    im=Image.new('RGB',((w+12)*3+12,top+pitch*3),bg)
    title(im,17,36,'BACKBEAT   /   九张唱片',30,jade)
    title(im,876,39,'同一输入     上方未装备   /   下方仅装备该唱片',22,fg)
    for j,(key,base,i,x,y,cn,desc) in enumerate(discs):
        u=12+(w+12)*(j%3);v=top+pitch*(j//3)
        title(im,u+6,v+12,'%02d    '%(j+1)+cn,23,cy)
        title(im,u+w-80,v+12,'F %03d'%i,17,muted)
        for z,k in enumerate([base,key]):
            yy=v+42+z*(h+2)
            im.paste(tile(k,i,x,y,w,h),(u,yy))
            ImageDraw.Draw(im).rectangle((u,yy,u+56,yy+27),fill=bg)
            title(im,u+9,yy+13,'装片' if z else '无片',16,jade if z else muted)
        title(im,u+8,v+2*h+68,desc,19)
    im.save(dest/'Discs.png')
if __name__=='__main__' and sys.argv[-1]=='stills':
    panel();vinyl()


def codec(filename):
    return subprocess.Popen([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-an','-c:v','libx264','-threads','5','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart',str(dest/filename)],stdin=subprocess.PIPE)
def verify(filename,n,orig,at):
    cmd=[ff,'-v','error','-i',str(dest/filename),'-vf','select=eq(n\\,'+str(at)+')','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','pipe:1']
    encoded=subprocess.check_output(cmd)
    err=np.abs(np.frombuffer(encoded,'u1').astype('i2')-np.frombuffer(orig,'u1')).mean()
    movie=imageio_ffmpeg.count_frames_and_secs(str(dest/filename))
    assert movie[0]==n and err<8,(movie,n,err)
    return f'{filename}\t{movie[0]}\t{movie[1]:.3f}\t{at}\t{err:.3f}'
def films():
    out=['File\tFrames\tSeconds\tSampleIndex\tMeanAbsError8Bit']
    movie='Backbeat-R2.mp4'
    times=['Film\tFirstFrame\tStartSeconds\tGroup\tLocalIn\tLocalOut']
    with codec(movie) as f:
        n=0
        for k in ['Hammer','Left','SideKick','Scoop','AirHammer','Miss','Armor','Guard','Interrupt','Echo','Pitch','Float','Twister','Sync','Brawl','Finish']:
            count=(review/(k+'.rgb')).stat().st_size//size
            times.append(f'{movie}\t{n}\t{n/60:.3f}\t{k}\t0\t{count-1}')
            with (review/(k+'.rgb')).open('rb') as file:
                for i in range(count):
                    pic=Image.frombytes('RGB',(W,H),file.read(size),'raw','RGB',0,-1)
                    f.stdin.write(pic.tobytes());n+=1
        f.stdin.close()
    assert not f.returncode
    out.append(verify(movie,n,capture('Hammer',68).tobytes(),68))
    print(out[-1],flush=True)
    movie='Compare-R2.mp4'
    items=[('Hammer','Hammer',65,640,411,'落槌  /  追身','J  ·  J  ·  U     →     L  ·  J  ·  J'),('Scoop','Scoop',49,670,345,'抄底  /  空中重锤','L  ·  K     →     空格  ·  J  ·  U'),
           ('Brawl','Brawl',60,678,405,'双人重击  /  锁线','J  ·  J  ·  U')]+discs
    with codec(movie) as f:
        n=0
        for j,(k,base,i,x,y,cn,desc) in enumerate(items):
            ab=j<3
            col=jade if ab else cy
            a=0 if ab else max(0,i-77)
            b=min(((review/(s+'.rgb')).stat().st_size//size for s in (k,base)))
            times.append(f'{movie}\t{n}\t{n/60:.3f}\t{k}\t{a}\t{b-1}')
            template=Image.new('RGB',(1280,720),bg)
            title(template,28,43,'BACKBEAT    /    '+('命中  %02d'%(j+1) if ab else '唱片  %02d'%(j-2)),23,col)
            title(template,28,93,cn,35,fg)
            title(template,1234-int(font(25).getlength(desc)),93,desc,25,muted)
            title(template,23,159,'首版特效' if ab else '未装备',22,muted)
            title(template,660,159,'二版特效' if ab else '只装备「'+cn+'」',22,col)
            title(template,26,670,'同帧对照    /    0.5 倍速',22,muted)
            title(template,1146,670,'%02d     /     12'%(j+1),18,fg)
            draw=ImageDraw.Draw(template)
            draw.line((20,131,1260,131),fill='#3d3855',width=1)
            draw.line((20,624,632,624),fill='#676083',width=3)
            draw.line((648,624,1260,624),fill=col,width=3)
            for idx in range(a,b):
                pic=template.copy()
                pic.paste(tile(base,idx,x,y,612,436,prev if ab else review),(20,186))
                pic.paste(tile(k,idx,x,y,612,436),(648,186))
                ImageDraw.Draw(pic).line((20,708,20+int((idx-a+1)*1240/(b-a)),708),fill=col,width=4)
                data=pic.tobytes()
                if j==3 and idx==i:pick=n;raw=data
                f.stdin.write(data);f.stdin.write(data);n+=2
        f.stdin.close()
    assert not f.returncode
    out.append(verify(movie,n,raw,pick));print(out[-1],flush=True)
    (dest/'Film.tsv').write_text('\n'.join(times)+'\n',encoding='utf8')
    (dest/'FilmChecks.tsv').write_text('\n'.join(out)+'\n',encoding='utf8')
if __name__=='__main__' and sys.argv[-1]=='movies':films()


def audit():
    import ast,hashlib
    def load(name):
        with (dest/name).open(encoding='utf8') as f:return list(csv.DictReader(f,delimiter='\t'))
    assert (dest/'Base-Events.tsv').read_bytes()==(dest/'Events.tsv').read_bytes()
    events=load('Events.tsv')
    old=load('Base-OnCamera.tsv');new=load('OnCamera.tsv')
    assert len(old)==len(new)==3146
    assert all([o[k]==r[k] for o,r in zip(old,new) for k in ('Frame','Take','Local','HeroPose')])
    fx=collections.defaultdict(dict)
    for row in new:fx[row['Take']][int(row['Local'])]=row['Visible'].split(',')
    exp={r['key'] for r in json.loads((home/'源件/Cels.json').read_text())['items']}
    visible={n for frames in fx.values() for cs in frames.values() for n in cs}
    assert not exp-visible,exp-visible
    assert all(not exp.intersection(cs) for cs in fx['Miss'].values())
    slot=['DoubleSample','CrossTrack','Rewind','PitchUp','Springboard','Float','Distortion','VinylTwister','Syncopation']
    opts=set(slot+['FloatReady','SyncopationReady'])
    stats=['Take\tKey\tFirst\tLast\tMaximumConcurrent']
    for group,frames in fx.items():
        if group.endswith('_off'):assert not any(opts.intersection(cs) for cs in frames.values())
        for key in sorted(exp|{'Slide','AirSlide','WarnWave','FireWave'}):
            inds=[i for i in frames if key in frames[i]]
            if inds:stats.append(f'{group}\t{key}\t{min(inds)}\t{max(inds)}\t{max(frames[i].count(key) for i in inds)}')
    (dest/'Visible.tsv').write_text('\n'.join(stats)+'\n',encoding='utf8')
    for (k,ref,i,*_),key in zip(discs,slot):
        vs={v for keys in fx[k].values() for v in keys}
        assert vs.intersection(slot)=={key},(k,vs)
        assert key in fx[k][i] and key not in fx[ref][i]
    assert 'FloatReady' in fx['Float'][73] and 'Float' not in fx['Float'][78] and 'Float' in fx['Float'][89]
    assert 'SyncopationReady' in fx['Sync'][31] and 'Syncopation' in fx['Sync'][73]
    assert 'Springboard' not in fx['SpringOnly'][104] and 'Springboard' in fx['SpringOnly'][139]
    assert 'WarnWave' in fx['Brawl'][52] and fx['Brawl'][52].count('Hammer')==2 and 'FireWave' in fx['Brawl'][79]
    print('events',len(events),'frames',len(new),'takes',len(fx),'keys',len(exp),'vinyl',len(slot))
    counts=['Take\tAt\tTick\tPx\tPy\tOldBright\tNewBright']
    for group,i,offsets in [('Hammer',17,[0,5,9]),('Hammer',30,[0,5]),('Hammer',52,[0,10,16,22,25]),('Scoop',22,[0,8]),('Scoop',51,[0,10,15])]:
        e=next(e for e in events if e['Take']==group and int(e['Local'])==i and e['Cue']=='Hit')
        x,y,z=ast.literal_eval(e['Contact'])
        cx=round(640+72*x);cy=round(360-72*(-1.8+.56*y+z))
        for a in offsets:
            out=[]
            for src in [prev,review]:
                patch=np.array(tile(group,i+a,cx,cy,40,40,src))
                out.append(int(((patch[:,:,0]>224)&(patch[:,:,1]>224)&(patch[:,:,2]>140)).sum()))
            counts.append(f'{group}\t{i}\t{i+a}\t{cx}\t{cy}\t{out[0]}\t{out[1]}')
    print('\n'.join(counts))
    (dest/'Contact.tsv').write_text('\n'.join(counts)+'\n',encoding='utf8')
    for film,tick in [('Backbeat-R2',1514),('Compare-R2',808),('Compare-R2',133)]:
        subprocess.run([ff,'-v','error','-y','-ss',str(tick/60),'-i',str(dest/(film+'.mp4')),'-frames:v','1',str(tmp/(film+str(tick)+'.png'))],check=True)
if __name__=='__main__' and sys.argv[-1]=='audit':audit()

