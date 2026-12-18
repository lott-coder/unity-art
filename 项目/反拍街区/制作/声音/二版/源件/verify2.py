from install import *
from compare import shape
from listen import tp
from datetime import datetime
import json
def write(name,data):
    with (V2/name).open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
def validate(base):
    files=[];logs=[];metrics={};version={}
    def record(p):
        if p.is_file():version[str(p)]={'sha256':digest(p),'lines':len(p.read_text('utf-8',errors='replace').splitlines())}
    for p in Path(__file__).parent.iterdir():record(p)
    for p in [V2.parent/'源件'/(k+'.py') for k in ['studio','foley','band','publish','listen','desk']]:record(p)
    for p in [*list((base/'Assets/Backbeat/Battle').glob('*.cs')), *list((base/'Assets/Backbeat/Adventure').rglob('Vinyl.cs'))]:record(p)
    record(base/'Assets/Backbeat/Adventure/Records/RecordStats.cs')
    for p in Path('D:/DevelopTools/Unity资深策划/spec/反拍街区').glob('*.md'):record(p)
    record(V2.parents[1]/'界面'/'第二版接入.md')
    for name in ['Install','Turn','Launch','Fork','Travel','Wipe','Go','Proc','PressWin','PressLoss','Intro','Issue']:
        record(base/('Assets/Resources/Backbeat/UI/Motion/'+name+'.anim'))
    imp={}
    for p in sorted((base/'Logs').rglob('*.log'),key=lambda x:x.stat().st_mtime):
        raw=p.read_text('utf-8',errors='replace')
        if PREFIX.as_posix()+'/' not in raw:continue
        clone=re.search(r'2D肉鸽_clone_\d+',raw);sha=digest(p)
        for i,line in enumerate(raw.splitlines(),1):
            match=re.search(r'Start importing '+PREFIX.as_posix()+r"/(\w+)\.wav using Guid\((\w+)\).*artifact id: '(\w+)'",line)
            if not match:continue
            k,g,h=match.groups();dest=base/PREFIX/(k+'.wav')
            if g==uid(k) and dest.is_file() and p.stat().st_mtime>=dest.stat().st_mtime:
                imp[k]=dict(key=k,guid=g,artifact=h,clone=clone[0] if clone else '',path=str(p.relative_to(base)),line=i,sha256=sha)
    earlier=rows()
    s=set(p.stem for p in OUT.glob('*.wav'))
    for k in sorted(set(earlier)|s):
        p=base/PREFIX/(k+'.wav');m=p.with_suffix('.wav.meta')
        mv=m.read_text('utf8');src=(OUT if k in s else WAV)/p.name
        assert digest(src)==digest(p)
        for check in ['guid: '+uid(k),'loadType: '+str(int(k in LOOPS)),'compressionFormat: '+str(int(k in LOOPS)),'preloadAudioData: 1','forceToMono: 0']:
            assert check in mv,(k,check)
        if k in earlier:assert earlier[k]['GUID']==uid(k) and earlier[k]['metaSHA256']==digest(m)
        data=sf.info(p);assert data.samplerate==48000 and data.channels==2 and data.subtype=='PCM_16'
        x=load(k);peak=tp(x);assert np.isfinite(x).all() and peak<-1
        action='沿用' if k not in s else '修订' if k in earlier else '新增'
        if action=='修订':assert earlier[k]['SHA256']!=digest(src)
        if action=='沿用':assert earlier[k]['SHA256']==digest(src)
        files.append(dict(key=k,action=action,frames=len(x),seconds=len(x)/R,bytes=p.stat().st_size,dBTP=round(peak,4),mono_dB=round(dB(rms(x.mean(1))/rms(x)),4),
            guid=uid(k),SHA256=digest(p),metaSHA256=digest(m)))
        if k in imp:logs.append(imp[k])
        if action!='沿用':
            metrics[k]={'V2':shape(x)}
            if action=='修订':metrics[k]['V1']=shape(load(k,True))
    assert len(files)==len(set(i['SHA256'] for i in files))==len(set(i['guid'] for i in files))
    write('总库校验.csv',files);write('导入凭据.csv',logs)
    for label,v in [('分声读数',metrics),('版本',version)]:
        (V2/(label+'.json')).write_text(json.dumps(v,indent=2,ensure_ascii=False),encoding='utf8')
    for value in ['新增','修订','沿用','全部']:
        a=[r for r in files if r['action']==value or value=='全部']
        print(value,len(a),'bytes',sum(i['bytes'] for i in a),'seconds',round(sum(i['seconds'] for i in a),5),'dBTP',max(i['dBTP'] for i in a),'mono worst',min(i['mono_dB'] for i in a))
    print('imports',len(logs),'missing',sorted(set(i['key'] for i in files)-set(imp)))
    print('PCM floating-point MiB',sum(i['frames']*8 for i in files if i['key'] not in LOOPS)/2**20)
    print('impact T95',[(k,round(metrics[k]['V2']['T95_ms'],1)) for k in ['Jab','Elbow','Sweep','AirLeft','AirRight','Hammer','AirHammer','Scoop']])
if __name__=='__main__':validate(Path(sys.argv[1]))
