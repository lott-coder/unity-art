"""Make or review prefabs in an isolated, version-matched offline Unity art project."""
from pathlib import Path
import os,subprocess,sys,shutil,tempfile,json
here=Path(__file__).resolve().parent
project=here.parents[3]/'逆晓列车'
editor=Path(r'D:\Unity\UnityApp\2021.3.29f1\Editor\Unity.exe')
studio=Path(os.getenv('TEMP'))/'NXStationArt-01a26f6e-1c4e'
subdir='Assets/DawnRail/Art/Environment'
root=studio/subdir
out=project/subdir
def update(src,dst):
    if not dst.exists() or src.read_bytes()!=dst.read_bytes():
        dst.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(src,dst)
if not studio.exists():
    studio.mkdir()
    (studio/'Packages').mkdir()
    (studio/'Packages/manifest.json').write_text(json.dumps({'dependencies':{i:'1.0.0' for i in ('com.unity.modules.physics','com.unity.modules.imageconversion','com.unity.modules.ui','com.unity.modules.animation')}}))
    update(project/'ProjectSettings/ProjectVersion.txt',studio/'ProjectSettings/ProjectVersion.txt')
for name in ('Paint','Models','Prefabs','Materials','Motion'):
    (root/name).mkdir(exist_ok=True,parents=True)
    for f in (out/name).glob('*.meta'):
        if not (root/name/f.name).exists():update(f,root/name/f.name)
    if (out/(name+'.meta')).exists():update(out/(name+'.meta'),root/(name+'.meta'))
    if name in ('Paint','Models'):
        for f in (here/name).glob('*'):update(f,root/name/f.name)
update(here/'Depot.cs',studio/'Assets/Editor/Depot.cs')
mode=sys.argv[1]
log=here/'Review'/('Studio-'+mode+'.log')
proc=subprocess.run([str(editor),'-batchmode','-forgetProjectPath','-projectPath',str(studio),'-executeMethod','NXDepot.'+mode,'-quit','-logFile',str(log)],env=dict(os.environ,NX_SOURCE=str(here)),creationflags=subprocess.CREATE_NO_WINDOW)
print(proc.returncode,log)
for line in log.read_text(encoding='utf8',errors='replace').splitlines():
    if any(k in line for k in ['NX VERIFIED','NXSIZE','error CS','Exception:','executeMethod method','Aborting batchmode']):print(line)
if proc.returncode:sys.exit(proc.returncode)
if mode=='Make' and 'publish' in sys.argv:
    for name in ('Paint','Models','Materials','Motion','Prefabs'):
        for f in (root/name).glob('*'):
            path=out/name/f.name
            if path.suffix=='.meta' and path.exists():
                guid=lambda p:next(s for s in p.read_text().splitlines() if s.startswith('guid:'))
                assert guid(f)==guid(path),path
    for name in ('Paint','Models','Materials','Motion','Prefabs'):
        if not (out/(name+'.meta')).exists():update(root/(name+'.meta'),out/(name+'.meta'))
        for f in sorted((root/name).glob('*'),key=lambda f:f.suffix!='.meta'):update(f,out/name/f.name)
    print('Published',out)

