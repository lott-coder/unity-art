"""Install WAV masters with Unity 2021.3 audio settings. No project logic or scene writes."""
from studio import *
import hashlib,shutil,re,sys,uuid,csv
MUSIC='Vigil Procession Warden Unbound Crossing Gate'.split()
BEDS='Wind Vault BlackSea'.split()
LOOPS=set(MUSIC[:-1]+BEDS)
def guid(name):return uuid.uuid5(uuid.NAMESPACE_URL,'pall-parish:audio/v1/'+name).hex
def code(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def audio_meta(name):
    stream=name in MUSIC+BEDS
    return f"""fileFormatVersion: 2
guid: {guid(name)}
AudioImporter:
  externalObjects: {{}}
  serializedVersion: 6
  defaultSettings:
    loadType: {2 if stream else 0}
    sampleRateSetting: 0
    sampleRateOverride: 44100
    compressionFormat: {1 if stream else 0}
    quality: {'0.92' if stream else '1'}
    conversionMode: 0
  platformSettingOverrides: {{}}
  forceToMono: 0
  normalize: 0
  preloadAudioData: {0 if stream else 1}
  loadInBackground: 0
  ambisonic: 0
  3D: 1
  userData: 
  assetBundleName: 
  assetBundleVariant: 
"""
def deploy(root):
    assert (root/'ProjectSettings/ProjectVersion.txt').read_text().splitlines()[0].endswith('2021.3.53f1')
    folder=root/'Assets/Procession/Resources/Procession/Audio'
    for p in (folder.parents[1],folder.parent,folder):
        if not p.exists():
            p.mkdir(exist_ok=True)
            meta=p.with_suffix('.meta')
            if not meta.exists():
                with meta.open('x',encoding='utf8') as f:
                    f.write(f'fileFormatVersion: 2\nguid: {guid(str(p.relative_to(root)))}\nfolderAsset: yes\nDefaultImporter:\n  externalObjects: {{}}\n  userData: \n  assetBundleName: \n  assetBundleVariant: \n')
    for src in sorted(OUT.glob('*.wav')):
        dst=folder/src.name
        meta=dst.with_suffix('.wav.meta')
        if meta.exists():
            assert guid(src.stem) in meta.read_text(),meta
        else:
            assert not dst.exists(),dst
            with meta.open('x',encoding='utf8') as f:f.write(audio_meta(src.stem))
        if not dst.exists() or code(dst)!=code(src):
            shutil.copyfile(src,dst)
        assert code(dst)==code(src)
    print(folder,len(list(folder.glob('*.wav'))))
if __name__=='__main__':deploy(Path(sys.argv[1]))
