"""Independent readback of supplied WAVs, Unity metadata, scores and available importer receipts."""
from deploy import *
from probe import tp,write,jsonout,shape,clip
from preview import stats
from datetime import datetime
import re
def verify():
    check()
    rows=[];metrics={};seams=[]
    assert old.keys()|new=={p.stem for p in base.glob('*.wav')}
    for k in sorted(new):
        p=base/(k+'.wav');m=p.with_suffix('.wav.meta')
        assert digest(p)==digest(OUT/p.name) and m.read_text('utf8').strip()==settings(k).strip()
        info=sf.info(p)
        if k in music:
            f=mido.MidiFile(SCORES/(k+'.mid'))
            assert abs(f.length-info.duration)<.003 and len(f.tracks)>1
        x=sf.read(p)[0];assert np.isfinite(x).all()
        peak=max(tp(x[max(0,i-48):i+R*8+48]) for i in range(0,len(x),R*8))
        assert peak < -1,(k,peak)
        entry=dict(key=k,frames=len(x),seconds=round(len(x)/R,6),bytes=p.stat().st_size,
          dBTP=round(peak,4),mono_dB=round(dB(rms(x.mean(1))/rms(x)),4),
          mode='Vorbis 0.92' if k in compressed else 'PCM',guid=uid(k),SHA256=digest(p),metaSHA256=digest(m))
        rows.append(entry)
        if k not in music:metrics[k]=shape(x)
        if k in loopkeys:
            near=np.concatenate([x[-4800:],x[:4800]])
            delta=abs(x[-1]-x[0]).max()
            ref=np.quantile(np.abs(np.diff(near,axis=0)),.999)
            seams.append(dict(key=k,frames=len(x),join=round(delta,8),nearbyP999=round(ref,8),ratio=round(delta/ref,4)))
    write('文件校验',rows);write('接缝',seams);jsonout('分声读数',metrics)
    print('peak',max(i['dBTP'] for i in rows),'worst mono',min(i['mono_dB'] for i in rows),'seams',max(seams,key=lambda s:s['ratio']))
    print('new secs',sum(r['seconds'] for r in rows),'new bytes',sum(r['bytes'] for r in rows),'pcm float MiB',sum(r['frames']*8 for r in rows if r['mode']=='PCM')/2**20)
    comparison={}
    for g in groups+['MapFM','CityLive']:
        z=clip(g,29.975166666666667)[:1438808]
        comparison[g]=stats(z)
        if g in groups:comparison[g+'All']=stats(z+clip(g+'Heat',len(z)/R)+clip(g+'Peak',len(z)/R))
    jsonout('配乐对照',comparison)
def receipts():
    imp={};signatures={}
    for p in sorted((project/'Logs').rglob('*.log'),key=lambda x:x.stat().st_mtime):
        if not p.stat().st_size:continue
        raw=p.read_text('utf-8',errors='replace')
        if PREFIX.as_posix()+'/' not in raw:continue
        clone=re.search(r'Successfully changed project path to: (.+)',raw);sha=digest(p)
        for i,line in enumerate(raw.splitlines(),1):
            match=re.search(r'Start importing '+PREFIX.as_posix()+r"/(\w+)\.wav using Guid\((\w+)\).*artifact id: '(\w+)'",line)
            if not match:continue
            k,g,h=match.groups();dest=base/(k+'.wav')
            if k in new and g==uid(k) and dest.is_file() and p.stat().st_mtime>=dest.stat().st_mtime:
                imp[k]=dict(key=k,guid=g,artifact=h,projectPath=clone[1].strip() if clone else '',path=str(p.relative_to(project)),line=i,sha256=sha)
    if imp:write('导入凭据',list(imp.values()))
    print('imports',len(imp),'missing',len(new-set(imp)))
    def version(p):
        if p.is_file():signatures[str(p)]={'sha256':digest(p),'lines':len(p.read_text('utf-8',errors='replace').splitlines())}
    for p in (HOME/'源件').glob('*'):version(p)
    for p in (HOME.parent/'源件').glob('*.py'):version(p)
    for k in ['compare','second']:version(HOME.parent/('二版/源件/'+k+'.py'))
    for k in ['action','hazard','mix','vinyl','disc','venue']:version(config/('tb'+k+'.json'))
    for p in (project/'Assets/Backbeat/Battle').rglob('*.cs'):version(p)
    for k in ['Encounter','Records/Vinyl','TourMap']:version(project/('Assets/Backbeat/Adventure/'+k+'.cs'))
    for k in ['程序事件摘记.csv','程序电平模拟.csv','双预警压力.csv','多时差复查.csv','试听事件.json','配乐对照.json','公开片段测量.json','接入.md','文件校验.csv','发布回读.csv','预警并发.csv','接缝.csv','试听/播放核查.json','导入凭据.csv']:version(HOME/k)
    for p in (project/'Logs/BackbeatPublicCombat').rglob('results.xml'):version(p)
    for p in (project/'Assets/Resources/Backbeat/UI/Motion').glob('Tour*.anim'):version(p)
    for p in (HOME.parents[1]/'界面').glob('*接入*.md'):version(p)
    jsonout('版本',signatures)
if __name__=='__main__':
    if 'quick' not in sys.argv:verify()
    receipts()




