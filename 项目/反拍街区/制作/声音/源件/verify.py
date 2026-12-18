from publish import *
from listen import tp
from score import arr
import csv,json,mido
from datetime import datetime
base=Path(sys.argv[1])
def table(name,rows):
    with (ROOT/name).open('w',encoding='utf-8-sig',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]));out.writeheader();out.writerows(rows)
def run():
    files=[];logs=[];seams=[]
    vv={}
    def ver(p):
        if p.is_file():
            data=p.read_text('utf8',errors='replace').splitlines()
            vv[p.as_posix()]={'sha256':digest(p),'lines':len(data)}
    for k in ['Actors','Steps','BattleRound','FighterControl','HitResolver','Patrol','BattleMix','BackbeatStage']:
        ver(base/('Assets/Backbeat/Battle/'+k+'.cs'))
    for k in ['街舞战斗','夺台之夜']:ver(Path('D:/DevelopTools/Unity资深策划/spec/反拍街区/'+k+'.md'))
    for k in ['ProjectSettings/AudioManager.asset','ProjectSettings/ProjectVersion.txt']:ver(base/k)
    for s in ['StageTests','BattleTests']:ver(base/('Assets/Backbeat/Battle/Tests/'+s+'.cs'))
    archive={}
    for p in sorted((base/'Logs').rglob('*.log'),key=lambda p:p.stat().st_mtime):
        raw=p.read_text('utf-8',errors='replace')
        if PREFIX.as_posix()+'/' not in raw:continue
        sha=digest(p)
        clone=re.search(r'2D肉鸽_clone_\d+',raw)
        for i,l in enumerate(raw.splitlines(),1):
            match=re.search(r'Start importing '+PREFIX.as_posix()+r"/(\w+)\.wav using Guid\((\w+)\).*artifact id: '(\w+)'",l)
            if not match:continue
            k,g,h=match.groups()
            if g!=uid(k):continue
            archive[k]=dict(key=k,GUID=g,artifact=h,clone=clone[0] if clone else '',log=str(p.relative_to(base)),line=i,logSHA256=sha,logmtime=p.stat().st_mtime)
    pdir=base/PREFIX
    for src in sorted(WAV.glob('*.wav')):
        k=src.stem
        dst=pdir/src.name;m=pdir/(src.name+'.meta')
        assert digest(src)==digest(dst)
        mv=m.read_text('utf8')
        assert 'guid: '+uid(k) in mv
        for a,b in [('loadType',int(k in LOOPS)),('compressionFormat',int(k in LOOPS)),('preloadAudioData',1),('forceToMono',0),('sampleRateSetting',0)]:
            assert f'{a}: {b}' in mv
        a=sf.info(dst)
        assert a.samplerate==R and a.channels==2 and a.subtype=='PCM_16'
        x=read(k);amp=tp(x)
        assert amp<-1 and rms(x)>.001 and np.isfinite(x).all()
        if k in arr:
            assert abs(mido.MidiFile(SCORE/(k+'.mid')).length-len(x)/R)<.0015
        if k in LOOPS:
            bpm,bars,_=arr[k]
            assert a.frames==n(bars*240/bpm)
            assert abs(mido.MidiFile(SCORE/(k+'.mid')).length-len(x)/R)<.0005
            margin=np.vstack((x[-12000:],x[:12000]))
            step=abs(x[0]-x[-1]).max()
            p999=np.quantile(abs(np.diff(margin,axis=0)),.999)
            assert step/p999<1
            seams.append(dict(key=k,frames=a.frames,delta=round(step,7),p999=round(p999,7),ratio=round(step/p999,5)))
        row=dict(key=k,seconds=round(len(x)/R,5),frames=a.frames,dBTP=round(amp,3),rms=round(dB(rms(x)),3),
            mono_dB=round(dB(rms(x.mean(1))/rms(x)),3),size=dst.stat().st_size,format='Vorbis 0.92' if k in LOOPS else 'PCM',
            GUID=uid(k),SHA256=digest(dst),metaSHA256=digest(m))
        files.append(row)
        if k in archive:
            line=archive[k]
            line['logAfterWrite']=line.pop('logmtime')>=dst.stat().st_mtime
            logs.append(line)
    assert len({r['SHA256'] for r in files})==len(files)==len({r['GUID'] for r in files})
    table('音频校验.csv',files);table('接缝.csv',seams)
    if logs:table('导入凭据.csv',logs)
    for p in sorted((ROOT/'源件').glob('*')):
        if p.is_file():ver(p)
    (ROOT/'版本.json').write_text(json.dumps(vv,indent=2,ensure_ascii=False),encoding='utf8')
    print('masters, bytes, total seconds',len(files),sum(i['size'] for i in files),sum(i['frames'] for i in files)/R)
    print('short audio PCM at float32 MiB',sum(i['frames']*8 for i in files if i['format']=='PCM')/2**20)
    print('seam max',max(i['ratio'] for i in seams),'max dBTP',max(i['dBTP'] for i in files))
    print('worst mono change',min(i['mono_dB'] for i in files))
    print('imported',len(logs),'latest missing',sorted({i['key'] for i in files}-{i['key'] for i in logs if i['logAfterWrite']}))
if __name__=='__main__':run()
