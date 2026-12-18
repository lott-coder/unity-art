"""Reproducibility and camera checks for the launch candidate. Read-only target project."""
from pathlib import Path
import sys,hashlib,csv,json,collections,shutil,zipfile,io,re,math
from PIL import Image
tmp=Path(sys.argv[1]);project=Path(sys.argv[2]);root=Path(__file__).resolve().parents[1];out=root/'预览'
box=tmp/'Studio/Assets';vfx=Path("Backbeat/Resources/Backbeat/VFX");official=project/'Assets'/vfx
def manifest(path):return {r[1]:r[0] for r in (l.split('  ',1) for l in path.read_text(encoding='utf-8-sig').splitlines())}
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest().upper()
def hashes(folder,files):return {p.relative_to(folder).as_posix():sha(p) for p in sorted(files) if p.is_file()}
def save(path,table):
    path.write_text(''.join(h+'  '+k+'\n' for k,h in sorted(table.items())),encoding='utf8')
def data(mode,filename):
    with open(tmp/'Review'/mode/(filename+'.tsv'),encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))
def meters():
    keys=json.loads((root/'源件/Cels.json').read_text(encoding='utf-8-sig'))['items']
    assert len(keys)==137 and sum(len(k['steps']) for k in keys)==1990
    assert len(list((root/'源件/图版').glob('*.svg')))==137
    assert len(list(official.glob('*.prefab')))==287
    base=manifest(root.parent/'地面承力/预览/VFX.sha256');delivery=manifest(out/'Delivered.sha256');allfiles=manifest(out/'VFX.sha256')
    assert len(base)==1106 and len(delivery)==822 and len(allfiles)==1730 and allfiles==base|delivery
    assert hashes(official,official.rglob('*'))==allfiles
    assert hashes(box/vfx,(box/vfx).rglob('*'))==allfiles
    assert not any(k.endswith(('.cs','.py','.svg')) for k in allfiles)
    assert all(h==allfiles[k] for k,h in base.items() if k.startswith('Warn'))
    assert all((official/(row['key']+'.prefab')).is_file() for row in keys)
    assert all((official/('Art/'+row['key']+'.png')).is_file() for row in keys)
    def mem(im):return im.width*im.height*4
    old=0
    with zipfile.ZipFile(root/'源件/原件备份.zip') as z:
        assert set(z.namelist())==(base.keys() & delivery.keys()) and len(z.namelist())==198
        for p in z.namelist():
            b=z.read(p);assert hashlib.sha256(b).hexdigest().upper()==base[p]
            if p.endswith('.png'):old+=mem(Image.open(io.BytesIO(b)))
            if p.endswith('.meta'):assert re.search(b'^guid: (\\w+)',b,re.M)[1]==re.search(b'^guid: (\\w+)',(official/p).read_bytes(),re.M)[1]
    live=sum(mem(Image.open(official/k)) for k in delivery if k.endswith('.png'))
    print('RGBA32 total',round(live/1048576,3),'prior',round(old/1048576,3),'delta',round((live-old)/1048576,3),flush=True)
    snap=hashes(box,(p for p in box.rglob('*') if p.relative_to(box).parts[0] in ('Backbeat','Resources') and 'Before' not in p.parts and (p.suffix!='.meta' or p.with_suffix('').suffix not in ('','.cs'))))
    save(out/'Snapshot.sha256',snap)
    diff=[p for p,h in snap.items() if not (project/'Assets'/p).is_file() or sha(project/'Assets'/p)!=h]
    (out/'SnapshotDiff.txt').write_text('\n'.join(diff)+'\n',encoding='utf8')
    print('Snapshot',len(snap),'source changes since snapshot',len(diff),diff[:10])
    return keys
def check(keys):
    checks=[]
    def yes(label,condition,detail):
        checks.append((label,'PASS' if condition else 'CHECK',str(detail)))
    frames={};view=set();seen=collections.defaultdict(set)
    for mode in ['native','hero','day','street']:
        on=data(mode,'OnCamera');cels=data(mode,'Cels');ev=data(mode,'Events')
        actual={r['Key'] for r in cels if not r['Take'].startswith('Old')};view|=actual
        for item in actual:seen[item].add(mode)
        frames[mode]=len(on)
        log=(tmp/(mode+'.log')).read_text(errors='ignore')
        yes(mode+' Unity',('S9-PLAY-PASS '+mode+' '+str(len(on))) in log and 'Exception:' not in log and 'error CS' not in log,frames[mode])
        for k,n in collections.Counter(r['Take'] for r in on).items():yes(mode+' '+k,(tmp/'Review'/mode/(k+'.rgb')).stat().st_size==1280*720*3*n,n)
        for name in ('Cels','Events','OnCamera'):shutil.copyfile(tmp/'Review'/mode/(name+'.tsv'),out/(mode+'-'+name+'.tsv'))
        if mode=='native':
            marks=collections.defaultdict(list);logrow={};bytake=collections.defaultdict(list)
            for r in ev:marks[(r['Take'],r['Cue'])].append(r)
            for r in on:logrow[r['Take'],int(r['F'])]=r;bytake[r['Take']].append(r)
            def state(k,i):return logrow[k,i]
            def has(k,i,x):return x in state(k,i)['Keys'].split(',')
            procs=set()
            for r in ev:
                k=r['Take'];f=int(r['F'])
                if r['Cue']=='Record':
                    procs.add(r['Vinyl']);yes('Record '+k+' '+r['Vinyl'],has(k,f,'Proc'+r['Vinyl']),f)
                if r['Cue']=='Fire':yes('Fire '+k+' '+r['Hazard'],any(t.startswith('Fire') for t in state(k,f)['Keys'].split(',')),f)
            yes('All records',len(procs)==10,sorted(procs))
            for k in ['Edge14','Edge30','JabSlide','Early13','Late31','Next12','Next29','NoStrike','FullNote']:
                action={int(r['Beat']):r for r in bytake[k] if 'BeatOpen' in r['Keys'].split(',')}
                action2={int(r['Beat']):r for r in bytake[k] if 'BeatNextOpen' in r['Keys'].split(',')}
                yes(k+' windows',all(14<=i<=30 for i in action) and all(13<=i<=28 for i in action2),(sorted(action),sorted(action2)))
                if k=='Edge30':yes('All open frames',len(action)==17 and len(action2)==16,(len(action),len(action2)))
                beats=[r['Move'] for r in marks[k,'BeatSweet']]
                if k in ['Edge14','Edge30','JabSlide']:yes(k+' double',beats==['BatBeat','BatSpin' if k=='JabSlide' else 'BatDrop'],beats)
                if k in ['Early13','Late31']:yes(k+' sweep',any(x['Move']=='BatSweep' for x in marks[k,'Hit']) and 'BatBeat' not in beats,beats)
                if k in ['Next12','Next29']:yes(k+' no second',beats==['BatBeat'],beats)
            for a,p,beats in [('Apai','Drive',[8,15,22,29,46]),('Mio','Bat',[10,58]),('Rin','Rin',[6,12,18,35])]:
                for ending in ['Stand','Air','Miss']:
                    k=a+ending;evs=marks[k,'Armored' if ending=='Stand' else 'Hit']
                    result=[int(state(k,int(r['F']))['Hage']) for r in evs if r['Move'].startswith(p+'O')]
                    yes(k+' contacts',result==([] if ending=='Miss' else beats),result)
                    if ending=='Miss':yes(k+' empty',not any(('Live'+p+'O' in r['Keys'] or 'RinMark' in r['Keys']) for r in bytake[k]),'empty')
            for k,move,contact,pause in [('Charge','LiveBatSweet',47,7),('Drive','LiveHammer',19,5)]:
                seq=[r for r in cels if r['Take']==k and r['Key']==move and contact<=int(r['F'])<=contact+pause]
                yes(k+' automatic',len(seq)==pause+1 and len(set((r['U'],r['V']) for r in seq))>2 and len(set(state(k,int(r['F']))['Hage'] for r in seq))==1,len(seq))
            for take,first,second,frame in [('RinAir','LiveRinO1','LiveRinO2',20),('ApaiAir','LiveDriveO1','LiveDriveO2',22)]:
                alpha={(r['Key'],int(r['F'])):round(float(r['Alpha']),2) for r in cels if r['Take']==take}
                left=[alpha.get((first,i),0) for i in range(frame-1,frame+3)]
                yes(take+' age out',left==[1,.67,.33,0] and alpha.get((second,frame))==1,left)
            yes('Drum at ground',any(r['Key']=='ProcKickDrum' and abs(float(r['Y'])+1.8)<.01 for r in cels),'y=-1.80')
            for k in ['SkipWheel','Hold']:
                for key,n in [('SkipWheel',48),('SkipTurn',12),('WarnSkipReturn',12),('FireSkipWheel',48)]:
                    seq=[r for r in cels if r['Take']==k and r['Key']==key]
                    yes(k+' '+key,len(seq)==n,len(seq))
                yes(k+' no false live',all(not has(k,i,'FireSkipWheel') and has(k,i,'WarnSkipReturn') for i in range(69,81)), '69..80')
            seq=[r for r in cels if r['Take']=='Hold' and r['Key']=='SkipWheel' and 53<=int(r['F'])<=58]
            yes('hold release',len(set((r['U'],r['V']) for r in seq))==6 and all(state('Hold',i)['Ehold']=='True' for i in range(53,59)),[r['X'] for r in seq])
            yes('Encore', [r['F'] for r in marks['Encore','Fire']]==['67','141'] and all(has('Encore',i,'HelioGap') for i in range(77,95)),[r['F'] for r in marks['Encore','Fire']])
    names={r['key'] for r in keys};yes('All visible',not names-view,sorted(names-view))
    (out/'Coverage.tsv').write_text('Key\tObserved\n'+''.join(k+'\t'+','.join(sorted(seen[k]))+'\n' for k in sorted(names)),encoding='utf8')
    (out/'Check.tsv').write_text('Condition\tResult\tObserved\n'+''.join('\t'.join(r)+'\n' for r in checks),encoding='utf8')
    print('Frames',frames,'checks',len(checks),'observed',len(names&view),'native',sum('native' in seen[k] for k in names),[r for r in checks if r[1]!='PASS'])
if __name__=='__main__':
    keys=meters()
    if 'stats' not in sys.argv:check(keys)

