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


def contacts():
    tile('coast',[('InkJet',[36,42,48,59]),('AxleSlide',[32,39,49,61]),('BafflePulse',[38,47,51,59]),('KiteDrop',[44,47,51,57])],'Crew',500,None,False)
    tile('coast',[('LyraString',[45,56,73,92]),('LyraWell',[54,64,69,77]),('LyraBreach',[48,54,57,66]),('VoltDive',[39,44,53,60]),('VoltRod',[49,57,62,69]),('VoltWings',[51,65,70,79])],'Duel',526,None,False)
    tile('hero',[('ACrushFinal',[17,30,52]),('AMatrixFinal',[17,42,76]),('MTripleFinal',[15,32,58]),('MStarsFinal',[23,53,71]),('RFlashFinal',[15,26,54]),('RGridFinal',[26,48,70])],'Finals',530,None,False)
    tile('hero',[('NightAMatrixFinal',[17,42,76]),('NightMStarsFinal',[23,53,71]),('NightRGridFinal',[26,48,70])],'Warning',530,None,False)
    tile('hero',[('RBladeFull',[9,30,33,52,56,63]),('RGunFull',[9,30,33,52,56,63])],'Charge',384,[298,165,991,557],False)
    tile('bonus',[('Disc'+str(j).zfill(2),[9]) for j in [8,11,26,27,32,38,43]],'Contrast',894,[147,240,1090,537],False)
def films():
    sea=[a.split('\t')[0] for a in (root/'源件/takes.tsv').read_text().splitlines()]
    actors=[a.split('\t')[0] for a in (root/'源件/moves.tsv').read_text().splitlines()]
    supers=[k for k in actors if k.endswith('Final')]
    movie('Stage',[clip('coast',k) for k in sea+['LyraStates','VoltStates']])
    movie('Reverse',[clip('coast','Night'+k) for k in sea])
    movie('Final',[clip('hero',k) for k in supers]+[clip('hero','Night'+k) for k in supers])
    movie('Empty',[clip('hero','Miss'+k) for k in supers])
    movie('Substitute',[clip('hero',k) for k in actors if k not in supers])
    movie('Vinyl',[clip('bonus',f'Disc{j:02}') for j in range(1,44)])
if sys.argv[2]=='film':
    contacts()
    films()


if sys.argv[2]=='trace':
    mode='trace'
    unit=list(dict.fromkeys(r['Take'] for r in rows(mode,'OnCamera')))
    movie('Combat',[clip(mode,k) for k in unit])
    tile(mode,[('LyraWellFollow',[66,84,137,150]),('VoltWingsFollow',[70,88,122,145])],'Second',500,None,False)
    tile(mode,[('LyraString',[49,60,68,84]),('AxleSlide',[39,47,50,57]),('VoltDive',[46,52,56,63])],'Motion',486,None,False)

