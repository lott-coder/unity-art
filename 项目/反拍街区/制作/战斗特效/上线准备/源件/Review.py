"""Decode original Unity ReadPixels, no temporal interpolation. Contact sheets, reference strips, H264 masters."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys,subprocess as sp,json,hashlib,csv,collections
from imageio_ffmpeg import get_ffmpeg_exe
root=Path(__file__).resolve().parents[1];out=root/'预览';tmp=Path(sys.argv[1]);shots=tmp/'Review'
wh=(1280,720);size=1280*720*3;ff=get_ffmpeg_exe()
def rgb(mode,key):return shots/mode/(key+'.rgb')
def read(mode,key,i):
    with open(rgb(mode,key),'rb') as f:
        f.seek(i*size)
        return Image.frombytes('RGB',wh,f.read(size),'raw','RGB',0,-1)
def tile(mode,rows,name,w=424,crop=None,work=True):
    h=round(w*((crop[3]-crop[1])/(crop[2]-crop[0]) if crop else 9/16))
    img=Image.new('RGB',(w*max([len(r[1]) for r in rows]),(h+22)*len(rows)),'#101323')
    draw=ImageDraw.Draw(img);font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',15)
    for j,(k,fs) in enumerate(rows):
        for a,i in enumerate(fs):
            frame=read(mode,k,i)
            if crop:frame=frame.crop(crop)
            x=w*a;y=(h+22)*j
            img.paste(frame.resize((w,h),Image.Resampling.LANCZOS),(x,y))
            draw.text((x+5,y+h+1),k+'  %03d'%i,fill='#86edd5',font=font)
    img.save((tmp if work else out)/(name+'.png'))
if sys.argv[2]=='look':
    tile(sys.argv[3],json.loads(sys.argv[4]),'look',int(sys.argv[5]),json.loads(sys.argv[6]))

def rows(mode,name):
    with open(shots/mode/(name+'.tsv'),encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))
def clip(mode,k,start=0,end=None):
    p=rgb(mode,k);assert p.stat().st_size%size==0
    frames=p.stat().st_size//size
    if end==None:end=frames
    assert 0<=start<end<=frames,(mode,k,start,end,frames)
    return (mode,k,start,end)
def verify(path,total):
    cmd=[ff,'-hide_banner','-nostdin','-i',str(path),'-vf','scale=160:90','-pix_fmt','rgb24','-f','rawvideo','-']
    p=sp.Popen(cmd,stderr=sp.PIPE,stdout=sp.PIPE);frames=0
    while True:
        pic=p.stdout.read(160*90*3)
        if not pic:break
        assert len(pic)==160*90*3
        if frames%39==0:assert max(pic)-min(pic)>60
        frames+=1
    log=p.stderr.read().decode(errors='ignore')
    assert not p.wait() and '60 fps' in log and frames==total,(path,total,frames,log[-280:])
    print(path.name,frames,round(frames/60,3),'seconds',flush=True)
def movie(name,units,pair=False):
    dim='2560x720' if pair else '1280x720';dest=out/(name+'.mp4')
    cmd=[ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',dim,'-r','60','-i','-','-an','-vf','vflip'+(',scale=1920:540:flags=lanczos' if pair else ''),'-pix_fmt','yuv420p','-threads','4','-preset','veryfast','-vcodec','libx264','-crf','16','-movflags','+faststart',str(dest)]
    details=['Frame\tFrom\tTake\tStart\tEndExclusive\tSpeed'];count=0
    with sp.Popen(cmd,stdin=sp.PIPE) as p:
        for item in units:
            mode,k,a,b=item;speed=2 if pair else 1
            details.append('\t'.join(map(str,[count,mode,k,a,b,1/speed])))
            count+=(b-a)*speed
            with open(rgb(mode,k),'rb') as f:
                f.seek(a*size)
                if pair:
                    import numpy as np
                    with open(rgb(mode,'Old'+k),'rb') as fr:
                        fr.seek(a*size)
                        for _ in range(a,b):
                            part=lambda h:np.frombuffer(h.read(size),dtype='uint8').reshape(720,-1)
                            pixels=np.concatenate([part(fr),part(f)],axis=1).tobytes()
                            p.stdin.write(pixels);p.stdin.write(pixels)
                else:
                    for _ in range(a,b):p.stdin.write(f.read(size))
        p.stdin.close()
        assert not p.wait()
    (out/(name+'.tsv')).write_text('\n'.join(details)+'\n',encoding='utf8');verify(dest,count)
def native():
    events=rows('native','Events')
    sub=lambda k:[r for r in events if r['Take']==k]
    hazards="Wave TwinWave Cut TwinCut ZeroCut Hook AnchorHook Hammer Quake AnchorSlam Track Double Rush ZeroRush Return ZeroRing SurgeRoll SurgeFlood PrismPair PrismRow PrismColumn ZeroMute SkipWheel FlagPress HelioRoll Encore".split()
    hazard=[]
    for key in hazards:
        fires=[int(x['F']) for x in sub(key) if x['Cue']=='Fire']
        assert fires,key
        hazard.append(clip('native',key,max(0,fires[0]-22)))
    movie("Release",hazard)
    movie("Beat", [clip("native",k,0,90 if k not in ('Charge','Swing') else 96) for k in 'Edge14 Edge30 Early13 FullNote JabSlide Spin Line Charge Swing'.split()])
    movie("Final", [clip("native",k,2,91 if 'Mio' in k or k=='BatPlain' else 84) for k in 'ApaiAir ApaiStand BatPlain MioAir MioStand RinAir RinStand ApaiMiss MioMiss RinMiss'.split()])
    movie("Discs",[clip("native",k,0,{'Pincer':61,'Drive':55,'Tempo':82,'Charge':88,'Round':48,'Sweep':52,'Blade':125,'Sheath':114,'Alt':60,'Cloud':61,'Line':97}[k]) for k in 'Pincer Drive Tempo Charge Round Sweep Blade Sheath Alt Cloud Line'.split()])
    tile('native',[(k,j) for k,j in [('Wave',[67,75,81]),('Hook',[48,51,62]),('Cut',[54,57,60]),('Hammer',[48,50,54])]],'Strike',512,[254,185,990,572],False)
    tile('native',[("Edge14",[18,19,20,35,36,37]),("Edge30",[34,35,36,66,67,68]),("JabSlide",[22,23,24,39,40,41]),("FullNote",[26,34,37,48,51,53])],'Timing',300,[390,216,846,550],False)
    tile('native',[("ApaiAir",[15,22,29,36,53]),("MioAir",[17,42,51,66,69]),("RinAir",[13,20,27,44,45])],'Coda',377,[266,144,1058,576],False)
    tile('native',[("ApaiStand",[15,29,53]),("MioStand",[17,51,66]),("RinStand",[13,27,45]),("RinMiss",[13,27,42])],'Guard',520,None,False)
    tile('native',[('Hold',[52,55,58,64]),('Hold',[69,76,81,92]),('Encore',[67,71,77,94]),('Encore',[97,141,145,151])],'Freeze',406,None,False)
    tile('native',[('Pincer',[37,40,44]),('Drive',[19,23,29]),('Tempo',[60,63,68]),('Charge',[61,66,71]),('Blade',[31,84,91]),('Sheath',[25,87,90])],'Records',460,None,False)
def visuals():
    keys="Wave TwinWave Hook AnchorHook Hammer Quake Track Second Cut TwinCut ZeroCut Rush ZeroRush ZeroReturn ZeroRing AnchorSlam SurgeRoll SurgeFlood PrismPair PrismRow PrismColumn ZeroMute ZeroCrash".split()
    movie("BeforeAfter",[clip("street",k,12,57 if k=="SurgeRoll" else None) for k in keys],True)
    movie("Coast",[clip("day",k) for k in 'SkipWheel FlagPress HelioRoll HelioEclipse Encore Mix NightSkipWheel NightFlagPress NightHelioRoll NightHelioEclipse NightHelioFlare HelioEvents'.split()])
    movie("Weapons",[clip("hero",k) for k in 'Free BladeJ BladeJJ ToGun GunJ GunJJ ToBlade BladeLift BladeU GunU BladeDash GunDash RinK RinKJ RinBreak RinScoop BladeAirJ BladeAirJJ BladeAirU GunAirJ GunAirJJ GunAirU RinSlam RinBounce'.split()])
    tile('street',[(a+k,fr) for k,fr in [('Wave',[40,44,49]),('Hammer',[20,23,26]),('Cut',[20,23,25])] for a in ['Old','']],'Compare',446,[316,133,941,556],False)
    tile('day',[('SkipWheel',[51,63,76,97]),('FlagPress',[42,48,52,57]),('HelioRoll',[46,56,68,82]),('HelioEclipse',[63,69,73,76]),('HelioFlare',[40,46,50,53]),('Mix',[5,24,39,52])],'Day',460,None,False)
    tile('day',[(k,[f-5,f+4]) for k,f in [('NightSkipWheel',46),('NightFlagPress',48),('NightHelioRoll',68),('NightHelioEclipse',68),('NightHelioFlare',46)]],'Night',567,None,False)
if sys.argv[2]=='native':native()
if sys.argv[2]=='visuals':visuals()
