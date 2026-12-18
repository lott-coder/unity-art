from chapter import *
import subprocess,shutil,tempfile,uuid,csv,hashlib
def run(project):
    entries={}
    for folder in (FIRST,ROOT):
        for e in csv.DictReader((folder/'音频校验.csv').open(encoding='utf-8-sig')):
            assert e['key'] not in entries
            entries[e['key']]=e
    audio=project/'Assets/Procession/Resources/Procession/Audio'
    version=project/'ProjectSettings/ProjectVersion.txt'
    assert len(entries)==149 and '2021.3.53f1' in version.read_text()
    editor=Path('D:/Unity/Unity 2021.3.53f1/Editor/Unity.exe')
    assert editor.is_file()
    base=Path(tempfile.gettempdir()).resolve()
    own='PallAudio_'+uuid.uuid4().hex
    temp=Path(tempfile.mkdtemp(prefix=own,dir=base)).resolve()
    assert temp.parent==base and temp.name.startswith(own)
    mark=temp/'owner.txt';mark.write_text(own)
    print(temp,flush=True)
    try:
        dest=temp/'Assets/Resources/Procession/Audio'
        for d in ['ProjectSettings','Assets/Editor','Packages','Assets/Resources/Procession/Audio']:
            (temp/d).mkdir(parents=True)
        shutil.copyfile(version,temp/'ProjectSettings/ProjectVersion.txt')
        (temp/'Packages/manifest.json').write_text('{"dependencies":{"com.unity.modules.audio":"1.0.0"}}')
        shutil.copyfile(ROOT/'源件/ClipReadback.cs.txt',temp/'Assets/Editor/ParishReadback.cs')
        (temp/'expected.txt').write_text('\n'.join(sorted(entries)),encoding='ascii')
        for k,e in entries.items():
            f=audio/(k+'.wav')
            assert hashlib.sha256(f.read_bytes()).hexdigest()==e['sha256']
            for tail in ('.wav','.wav.meta'):shutil.copyfile(audio/(k+tail),dest/(k+tail))
        log=temp/'log.txt'
        proc=subprocess.run([str(editor),'-batchmode','-nographics','-projectPath',str(temp),'-logFile',str(log),'-executeMethod','ParishReadback.CheckAudio','-quit'],cwd=temp,creationflags=subprocess.CREATE_NO_WINDOW,timeout=300)
        if proc.returncode!=0 or not (temp/'verified.csv').is_file():
            lines=log.read_text(encoding='utf8',errors='replace').splitlines()
            print('\n'.join(a for a in lines if 'error' in a.lower() or 'exception' in a.lower())[-2900:])
            raise RuntimeError(proc.returncode)
        seen=list(csv.DictReader((temp/'verified.csv').open(encoding='utf-8-sig')))
        assert {a['key'] for a in seen}==set(entries)
        for a in seen:
            e=entries[a['key']]
            assert a['version']=='2021.3.53f1' and a['rate']=='48000'
            assert all(e[m]==a[m] for m in ('channels','frames','guid')),a
            if a['key'] in SONGS+BEDS2+'Vigil Procession Warden Unbound Crossing Gate Wind Vault BlackSea'.split():
                assert (a['mode'],a['format'],a['preload'],a['decoded'])==('Streaming','Vorbis','False','stream'),a
            else:assert (a['mode'],a['format'],a['preload'],a['decoded'])==('DecompressOnLoad','PCM','True','signal'),a
        shutil.copyfile(temp/'verified.csv',ROOT/'Unity回读.csv')
        print('verified',len(seen),flush=True)
    finally:
        assert temp.resolve().parent==base and temp.name.startswith(own) and mark.read_text()==own and not temp.is_symlink()
        shutil.rmtree(temp)
        assert not temp.exists()
        print('removed',temp,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]))
