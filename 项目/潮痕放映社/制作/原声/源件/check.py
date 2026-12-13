"""Read-only delivery check, two preview reels, loop splices and mono cue tests."""
from deck import *
import json, re, hashlib, csv, sys
from scipy.signal import resample_poly
import mido
from functools import lru_cache
game=Path(sys.argv[1]) if len(sys.argv)>1 else Path(r'D:\Learning\Unity\潮痕放映社')
live=game/'Assets/Resources/TideAudio'
code=game/'Assets/Tide/Audio'
pv=ROOT/'试听'
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
allfiles={x.stem:x for x in OUT.rglob('*.wav')}
def key(p):return p.relative_to(OUT).with_suffix('').as_posix()
def savecsv(f,rows):
    with f.open('w',encoding='utf-8-sig',newline='') as out:
        w=csv.writer(out);w.writerows(rows)
def fnum(v):return round(float(v),3)
def mono(x):return x.mean(axis=1)
def audible(x):
    # Relative to local maxima. Report only if at least -55 dB.
    a=np.flatnonzero(np.max(abs(x),axis=1)>np.max(abs(x))*db(-55))
    return fnum(a[0]*1000/S),fnum((a[-1]+1)*1000/S)
def check():
    rows=[['Key','Frames','Seconds','Loop','Peak_dBFS','TruePeak4x_dB','MonoRMSLoss_dB','LUFS-I_400ms_min','First_ms','Last_ms','JoinStep','Step_vs_P99.99_dB','SHA256']]
    sources=[code/f for f in ['TideAudio.cs','SoundMix.cs','CombatSound.cs']]+[live.parent/'TideData/tbmove.json']
    fingerprints={p.name:digest(p) for p in sources}
    refs=set(re.findall(r'"((?:Music|Ambience|SFX)/[\w/]+)"',' '.join(p.read_text(encoding='utf-8-sig') for p in sources[:3])))
    # Directory preloads and named AudioClip calls share the same prefix.
    dirs=set(re.findall(r'Preload\("([\w/]+)"\)',sources[1].read_text(encoding='utf-8-sig')))
    assert all(any((live/dirName).glob('*.wav')) for dirName in dirs)
    refs-=dirs
    bank={key(f) for f in allfiles.values()}
    print('Code / actual',len(refs),len(bank),'missing',refs-bank,'unreferenced',bank-refs)
    assert not refs-bank and len(bank)==38
    with (ROOT/'UnityAudio.csv').open(encoding='utf-8-sig') as f:
        clips={row['Key']:row for row in csv.DictReader(f)}
    assert bank==set(clips)
    joins=[]
    for file in sorted(allfiles.values()):
        name=key(file);sig_path=live/(name+'.wav')
        h=digest(file)
        assert digest(sig_path)==h,name
        meta=Path(str(sig_path)+'.meta').read_text(encoding='utf-8-sig')
        assert clips[name]['GUID'] in meta and 'compressionFormat: 0' in meta
        assert 'forceToMono: 0' in meta and 'sampleRateSetting: 0' in meta
        stream=clips[name]['LoadType']=='Streaming'
        assert ('loadType: '+('2' if stream else '0')) in meta and ('preloadAudioData: '+('0' if stream else '1')) in meta
        x=read(sig_path)
        assert clips[name]['Verified']=='True' and len(x)==int(clips[name]['Frames'])
        peak=level(np.max(abs(x)))
        truePeak=level(np.max(abs(resample_poly(x,4,1,axis=0))))
        loss=level(rms(mono(x))/rms(x))
        assert peak<0 and truePeak<0 and loss>-4.5 and rms(x)>.003,(name,peak,truePeak,loss)
        lufs=fnum(meter(x)) if len(x)>n(.4) else ''
        loop=name.startswith('Ambience/') or file.stem in ['ProjectionRoom','Battle','Boss','LastScreening']
        j=ratio=''
        if loop:
            j=float(np.max(abs(x[0]-x[-1])))
            ref=np.quantile(abs(np.diff(x,axis=0)),.9999)
            ratio=fnum(level(j/ref))
            assert ratio<2,(name,j,ratio)
            joins.append(taper(np.vstack((x[-n(1.31):],x[:n(1.31)])),.09,.12)*db(-21-lufs))
        if name.startswith('Music/'):
            M=mido.MidiFile(str(ROOT/'MIDI'/(file.stem+'.mid')))
            assert abs(M.length-len(x)/S)<.005,(name,M.length)
        rows.append([name,len(x),fnum(len(x)/S),loop,fnum(peak),fnum(truePeak),fnum(loss),lufs,*audible(x),j,ratio,h])
        print(name,fnum(truePeak),fnum(loss),lufs,ratio,flush=True)
    savecsv(ROOT/'核验.csv',rows)
    write(pv/'循环接缝.wav',np.vstack(joins))
    assert fingerprints=={p.name:digest(p) for p in sources}
    (ROOT/'对照版本.json').write_text(json.dumps(fingerprints,indent=2),encoding='utf-8')
@lru_cache(maxsize=44)
def c(k):return read(allfiles[k])
def lay(dst,at,k,g=1,cut=None,pitch=1):
    clip=c(k) if pitch==1 else resample_poly(c(k),100,round(pitch*100),axis=0)
    if cut is not None:clip=taper(clip[:n(cut)],.0001,.045)
    mix(dst,at,clip,g)
def publish(name,y,peak=-2):
    y=y*db(peak)/np.max(abs(y))
    write(pv/(name+'.wav'),y)
def review():
    # A 16 s stress test, at nominal contact. No simulated input latency, block stops or hit-stop.
    dry=blank(16); music=c('Boss')[n(53.5):n(69.5)]*.37+c('SeaWind')[n(2):n(18)]*.245
    # Current warning advances and lane gains as seen in the project.
    rows=[['Key','Start_s','Gain','MonoCueOverBed_100ms_dB','MonoCueOverBedFull_100ms_dB']]
    windows=[];ev=[]
    def cue(at,k,g,cut=None,pitch=1):
        ev.append((at,k,g,cut,pitch))
    def combat(start,windup,k,g=.68,wave=False):
        lead=.545 if wave else .310;contact=start+windup
        cue(start,'EnemyCharge',.405,windup-lead+.055,.88 if wave else 1)
        cue(contact-lead,'CueDodge' if wave else 'CueParry',.61 if wave else .5)
        cue(contact,k,g)
        windows.append((contact-lead,contact+.175))
    combat(.16,1.20,'Parry',.695)
    combat(2.15,1.35,'Dodge',.66,True)
    combat(4.02,1.2,'Hurt',.58)
    combat(5.91,1.45,'Guard',.61)
    cue(8.09,'Whip',.57)
    cue(8.77,'WhipHeavy',.64)
    cue(9.71,'Stagger',.43)
    moves=json.loads((live.parent/'TideData/tbmove.json').read_text(encoding='utf-8-sig'))
    triple=next(a for a in moves if a['Id']==53)
    gap=min(g for row in moves for g in [row['Gap1Ms'],row['Gap2Ms']] if g>0)
    assert gap==550 and triple['Gap2Ms']==950
    t=10.96
    cue(t,'EnemyCharge',.405,.745)
    for i,key in enumerate(['ParryShortA','ParryShortB','ParryFinal']):
        t+=triple[['WindupMs','Gap1Ms','Gap2Ms'][i]]/1000
        cue(t-.310,'CueParry',.5)
        cue(t,key,[.61,.7,.77][i])
        windows.append((t-.31,t+.175))
    cue(14.49,'Splice',.36);cue(14.91,'YellowAll',.57)
    # Approximate 9/s and 1.7/s linear duck ramps with overlapping windows.
    t=sec(16)
    duck=np.minimum.reduce([np.interp(t,[a,a+.48/9,b,b+.48/1.7],[1,.52,.52,1]) for a,b in windows])
    under=music*duck[:,None]
    for at,k,g,cut,pitch in ev:
        lay(dry,at,k,g,cut,pitch)
    for at,k,g,cut,pitch in ev:
        span=slice(n(at),n(at)+n(.1))
        x=(c(k) if pitch==1 else resample_poly(c(k),100,round(pitch*100),axis=0))[:n(.1)]*g
        bg=dry[span]-x
        def ratio(b):return fnum(level(rms(mono(x))/rms(mono(bg+b[span]))))
        rows.append([k,fnum(at),g,ratio(under),ratio(music)])
    savecsv(ROOT/'战斗时序.csv',rows)
    publish('鲸落三叠',taper(under+dry,.14,.51))
    publish('不压低配乐_单声道',taper((dry+music).mean(1),.14,.51))
    # Four sections of the score condensed into a listening sampler, with each bed printable separately.
    z=blank(64)
    for j,(k,start,dur) in enumerate([('ProjectionRoom',0,12.6),('Battle',0,12.6),('Boss',53.34,12.6),('LastScreening',0,12.6),('SeaCoda',14,16)]):
        excerpt=c(k)[n(start):n(start+dur)]
        mix(z,j*12,taper(excerpt,.025 if not j else .38,.65),db(-19.3-meter(c(k))))
    lay(z,0,'ProjectorOn',.31);lay(z,.68,'ProjectorRun',.38)
    lay(z,11.4,'ProjectorOff',.21);lay(z,22.97,'BossTransition',.26)
    lay(z,35.7,'SeaWind',.49,13.1)
    publish('四幕配乐',z)
    z=blank(24)
    for k,s,g in [('BoothRoom',0,2.8),('ProjectorRun',6,1.65),('FloodedHall',12,2),('SeaWind',18,1.34)]:mix(z,s,taper(c(k)[:n(6)],.15,.23),g)
    publish('四处底声',z,-4)
    z=blank(16)
    for at,k in [(0,'Move'),(.32,'Move'),(.7,'Confirm'),(1.33,'Back'),(1.84,'Reject'),(2.35,'Splice'),(3,'Heal'),(4.61,'RedSingle'),(5.82,'BlueShield'),(7.36,'YellowAll'),(9.26,'ProjectorOn'),(11.20,'ProjectorOff'),(13.31,'BossTransition')]:lay(z,at,k)
    publish('剪片与放映',z)
if __name__=='__main__':review();check()
