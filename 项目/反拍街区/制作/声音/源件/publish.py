"""Deploy only this bank. Refuse files owned by other departments."""
from studio import *
import uuid,hashlib,re,sys,shutil
LOOPS='Title Street Heat Hype Select Drop DropHeat DropDouble'.split()
PREFIX=Path('Assets/Backbeat/Resources/Backbeat/Audio')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def uid(k):return uuid.uuid5(uuid.NAMESPACE_URL,'backbeat.fm/2026/audio/'+k).hex
def meta(k):
    loop=k in LOOPS
    return f"""fileFormatVersion: 2
guid: {uid(k)}
AudioImporter:
  externalObjects: {{}}
  serializedVersion: 6
  defaultSettings:
    loadType: {int(loop)}
    sampleRateSetting: 0
    sampleRateOverride: 48000
    compressionFormat: {int(loop)}
    quality: {'0.92' if loop else '1'}
    conversionMode: 0
  platformSettingOverrides: {{}}
  forceToMono: 0
  normalize: 0
  preloadAudioData: 1
  loadInBackground: 0
  ambisonic: 0
  3D: 1
  userData: 
  assetBundleName: 
  assetBundleVariant: 
"""
def deploy(project):
    assert project.resolve()==Path('D:/やりたい放題/2D肉鸽').resolve()
    assert '2021.3.53f1' in (project/'ProjectSettings/ProjectVersion.txt').read_text()
    base=project/PREFIX
    keys=set(p.stem for p in WAV.glob('*.wav'))
    spec=(ROOT/'接入.md').read_text('utf8')
    assert all(re.search(r'(?<![A-Za-z])'+k+'(?![A-Za-z])',spec) for k in keys)
    assert set(LOOPS)<=keys
    for folder in [base.parents[1],base.parent,base]:
        if not folder.exists():
            folder.mkdir(exist_ok=True)
            m=folder.with_suffix('.meta')
            if not m.exists():
                with m.open('x',encoding='utf-8') as f:
                    f.write(f'fileFormatVersion: 2\nguid: {uid(folder.relative_to(project).as_posix())}\nfolderAsset: yes\nDefaultImporter:\n  externalObjects: {{}}\n  userData: \n  assetBundleName: \n  assetBundleVariant: \n')
    for k in sorted(keys):
        src=WAV/(k+'.wav');dst=base/src.name;m=base/(src.name+'.meta')
        if m.exists():assert 'guid: '+uid(k) in m.read_text(),m
        else:
            assert not dst.exists()
            with m.open('x',encoding='utf8') as f:f.write(meta(k))
        if not dst.exists() or digest(dst)!=digest(src):shutil.copyfile(src,dst)
        assert digest(src)==digest(dst)
    print(len(keys),'published to',base)
if __name__=='__main__':deploy(Path(sys.argv[1]))
