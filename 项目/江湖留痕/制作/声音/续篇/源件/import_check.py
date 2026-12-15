"""Standalone batch QA in an owned temporary directory. Never open the game or use Hub."""
from return_home import *
import tempfile,shutil,subprocess,csv,hashlib,uuid
from verify import original
editor=Path('D:/Unity/Unity 2021.3.53f1/Editor/Unity.exe')
output=OUT.parent/'standalone-audit'
output.mkdir(exist_ok=True)
def check():
    original()
    assert editor.is_file()
    token=uuid.uuid4().hex
    temp=Path(tempfile.gettempdir()).resolve()
    with tempfile.TemporaryDirectory(prefix='JL_Audio_'+token+'_',dir=temp) as location:
        root=Path(location).resolve()
        assert root.parent==temp and root.name.startswith('JL_Audio_'+token+'_')
        owner=root/'owned-by-this-run.txt'
        owner.write_text(token)
        try:
            for k in ('Assets/Editor','Assets/Resources/RiverAudio','ProjectSettings','Packages'):(root/k).mkdir(parents=True)
            shutil.copy2(project/'ProjectSettings/ProjectVersion.txt',root/'ProjectSettings')
            (root/'Packages/manifest.json').write_text('{"dependencies":{"com.unity.modules.audio":"1.0.0"}}')
            shutil.copy2(HERE/'源件/import_check.cs.txt',root/'Assets/Editor/RiverCheck.cs')
            for f in lib.iterdir():
                if f.is_file() and f.name.endswith(('.wav','.wav.meta')):shutil.copy2(f,root/'Assets/Resources/RiverAudio')
            log=output/(token+'.log')
            report=output/(token+'.csv')
            env=dict(os.environ,CLIP_REPORT=str(report))
            print(root,log,flush=True)
            run=subprocess.run([str(editor),'-batchmode','-nographics','-projectPath',str(root),'-logFile',str(log),'-executeMethod','RiverCheck.ReadClips','-quit'],
                         env=env,creationflags=subprocess.CREATE_NO_WINDOW,cwd=output)
            if run.returncode!=0:
                print(log.read_text('utf8',errors='replace')[-1400:])
                raise RuntimeError(run.returncode)
        finally:
            assert owner.read_text()==token and root.resolve().parent==temp and root==Path(location).resolve()
    assert not root.exists()
    print('Disposed:',not root.exists(),flush=True)
    validate(report)
def validate(report):
    data=list(csv.DictReader(report.open(encoding='utf8')))
    expected={q['Key']:q for f in [HERE.parent/'核验.csv',HERE/'核验.csv'] for q in csv.DictReader(f.open(encoding='utf-8-sig'))}
    assert set(r['Key'] for r in data)==set(expected)
    for r in data:
        e=expected[r['Key']]
        assert r['Hz']=='48000' and r['Channels']=='2' and r['GUID']==e['GUID'],r
        assert r['Frames']==e.get('Frames',e.get('Samples')),r
        if e['Mode']=='loop':assert (r['Load'],r['Format'],r['Preload'])==('Streaming','Vorbis','False'),r
        else:assert (r['Load'],r['Format'],r['Preload'],r['PCM'])==('DecompressOnLoad','PCM','True','nonzero'),r
    print(len(data),'clips verified')
    shutil.copy2(report,HERE/'UnityAudio.csv')
    original()
if __name__=='__main__':check()

