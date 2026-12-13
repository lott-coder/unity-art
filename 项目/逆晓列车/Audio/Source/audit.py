"""Audit the delivered audio directly; create two audition edits outside Unity."""
from studio import *
from publish import digest
import csv,re,sys,mido
def read(path):
    sr,buf=wavfile.read(path)
    assert sr==SR and buf.dtype==np.int16
    return buf.astype(float)/32768
def check(dest):
    out=[]
    samples=set()
    guids=set()
    for src in sorted(PRINT.glob('*/*.wav')):
        rel=src.relative_to(PRINT)
        dst=dest/rel
        meta=Path(str(dst)+'.meta').read_text(encoding='utf8')
        guid=re.search(r'guid: ([0-9a-f]{32})',meta).group(1)
        assert guid not in guids
        guids.add(guid)
        key=rel.with_suffix('').as_posix()
        sha=digest(src)
        assert digest(dst)==sha and sha not in samples,key
        samples.add(sha)
        y=read(dst)
        stereo=rel.parts[0] in ('Music','Ambience')
        assert y.ndim==(2 if stereo else 1)
        if not stereo: assert 'compressionFormat: 0' in meta
        if key.startswith('Music/'):
            midi=mido.MidiFile(ROOT/'MIDI'/(src.stem+'.mid'))
            assert abs(midi.length-len(y)/SR)<1e-5,(key,midi.length,len(y)/SR)
            assert 'loadType: 2' in meta
        if key=='Combat/Parry':
            assert len(y)==13800 and np.all(y[4800:]==0) and peak(y[4600:4800])>.0001
        assert rms(y)>.005 and peak(y)<.98
        loop=stereo and src.stem!='Sunrise'
        if loop:
            assert len(y)%frames(BAR)==0
            seam=peak(y[0]-y[-1])
            assert seam<peak(np.diff(y,axis=0))*.75,(key,seam)
        else:
            assert peak(y[-1])<.0001 and peak(y[0])<.0001
        truepeak=max(peak(sg.resample_poly(y[max(j-150,0):j+SR+150],4,1,axis=0)) for j in range(0,len(y),SR))
        assert truepeak<.99,(key,truepeak)
        row={'key':'DawnRail/Audio/'+key,'channels':y.ndim,'Hz':SR,'frames':len(y),'seconds':len(y)/SR,
            'loop':int(loop),'peak_dBFS':round(db(peak(y)),3),'peak_4x_dBTP':round(db(truepeak),3),
            'LUFS_I':round(lufs(y),2) if stereo else '', 'seam_delta_dBFS':round(db(seam),2) if loop else '',
            'correlation':round(np.corrcoef(y.T)[0,1],4) if stereo else '', 'guid':guid,'sha256':sha}
        out.append(row)
        if stereo:print(key,row['LUFS_I'],row['seam_delta_dBFS'],row['correlation'],flush=True)
    assert len(out)==52
    with (ROOT/'Audit.csv').open('w',newline='',encoding='utf-8-sig') as f:
        writer=csv.DictWriter(f,fieldnames=out[0].keys())
        writer.writeheader()
        writer.writerows(out)
    print('Verified',len(out),'files. Max true peak',max(x['peak_4x_dBTP'] for x in out),'dBTP')
def edit():
    preview=ROOT/'Preview'
    preview.mkdir(exist_ok=True)
    def hear(k):return read(PRINT/(k+'.wav'))
    # Join excerpts on bar lines; the edits only are held outside Unity.
    showcase=np.zeros((frames(42),2))
    for i,(k,bar) in enumerate([('Cab',0),('NightHarbor',0),('CloudSea',0),('Corona',0),('Boss',24),('Sunrise',16)]):
        y=hear('Music/'+k)
        a=frames(bar*BAR)
        snippet=y[a:a+frames(6.75)].copy() if i<5 else y[a:].copy()
        snippet*=fade(clock(len(snippet)/SR),.044 if i==0 else .75,.75 if i!=5 else .3)[:,None]
        overlay(showcase,snippet,i*6,1.14 if i==0 else 1)
    wavfile.write(preview/'DawnRail_Music.wav',SR,np.rint(32767*showcase).astype('<i2'))
    scene=np.zeros((frames(19.5),2))
    for at,k,g in [
       (0,'UI/MenuMove',.54),(.23,'UI/MenuConfirm',.63),(.52,'Movement/Jump',.74),(.97,'Movement/Land',.7),
       (1.31,'Combat/ArcSwing01',.72),(1.44,'Combat/LightHit01',.68),(1.79,'Combat/ArcSwing02',.73),(1.94,'Combat/LightHit02',.65),
       (2.27,'Combat/WheelSwing01',.68),(2.57,'Combat/HeavyHit03',.66),(3.13,'Combat/EnemyWindup',.61),
       (3.59,'Combat/Parry',.78),(3.8775,'Combat/RailChase',.7),(4.52,'Combat/HeavyHit01',.69),
       (5.28,'Combat/Unblockable',.61),(5.75,'Combat/Dodge',.73),(5.96,'Combat/PerfectDodge',.54),
       (6.52,'Skills/Swallow',.76),(7.55,'Skills/WindStair',.68),(8.66,'Skills/Daybreak',.72),
       (9.86,'Skills/Sunset',.71),(11.36,'Combat/GuardBreak',.71),(11.95,'Combat/Finisher',.69),
       (13.12,'Skills/Tianming',.74),(15.36,'UI/Ticket',.65),(16.04,'UI/StationBell',.63),(17.52,'UI/Clear',.64)]:
        overlay(scene,hear(k),at,g)
    for k in ['Wind','Rails']:
        bed=hear('Ambience/'+k)
        t=clock(18)
        bed*=np.interp(t,[0,.3,3.38,3.59,3.8775,4.04,16.5,18],[0,.61,.37,0,0,.41,.41,0])[:,None]
        overlay(scene,bed)
    assert peak(showcase)<1 and peak(scene)<1 and peak(scene[frames(3.69):frames(3.8775)])==0
    wavfile.write(preview/'DawnRail_Action.wav',SR,np.rint(32767*scene).astype('<i2'))
if __name__=='__main__':
    edit()
    check(Path(sys.argv[1]))

