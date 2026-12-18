"""Read-only project check. Uses target's reservation API without creating a clone or writing to shared folders."""
from pathlib import Path
import importlib.util,sys,subprocess,re,time
sys.dont_write_bytecode=True
p=Path(sys.argv[1]).resolve()
ed=Path(sys.argv[2]).resolve()
log=Path(sys.argv[3]).resolve()
assert log.parent.is_dir() and not log.is_relative_to(p)
spec=importlib.util.spec_from_file_location('reserve',p/'.unity-tools/脚手架/验收/run_unity_tests.py')
t=importlib.util.module_from_spec(spec);spec.loader.exec_module(t)
r=t.reserve_idle(p,t.parrelsync_clones(p))
if not r:sys.exit('No idle clone')
clone,token=r
with token:
    assert clone!=p and (clone/'.clone').is_file()
    assert all((clone/k).resolve()==(p/k).resolve() for k in ('Assets','ProjectSettings'))
    assert (clone/'Packages').resolve()!=(p/'Packages').resolve()
    assert '2021.3.53f1' in (clone/'ProjectSettings/ProjectVersion.txt').read_text()
    assert '2021.3.53f1' in str(ed) and not t.editor_is_open(clone/'Temp/UnityLockfile')
    print('Reserved',str(clone),flush=True)
    proc=subprocess.run([str(ed),'-batchmode','-forgetProjectPath','-nographics','-projectPath',str(clone),'-exportPackage','Assets/Procession/Resources/VFX',str(log.with_suffix('.unitypackage')),'-quit','-logFile',str(log)],creationflags=subprocess.CREATE_NO_WINDOW)
    print('Import exit',proc.returncode)
    data=log.read_text('utf-8-sig',errors='replace')
    for suff in ['prefab','png','mat']:
        print(suff,len(set(re.findall(r'Start importing (Assets/Procession/Resources/VFX/[^ ]+\.'+suff+r') ',data))))
    for line in data.splitlines():
        if re.search('error CS|^Shader error|^Unable|^Error |^Failed to|^.*Exception:|^Could not|^MissingReference|^Broken',line):print(line[:180])
    sys.exit(proc.returncode)
