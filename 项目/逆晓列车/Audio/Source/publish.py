"""Publish WAVs only. Unity references stay stable over mix revisions."""
from pathlib import Path
from uuid import uuid4
import shutil, sys, hashlib, os
from studio import PRINT

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def publish(root):
    root=Path(root)
    if root.as_posix().split('/')[-4:]!=['Assets','Resources','DawnRail','Audio']: raise ValueError(root)
    for src in sorted(PRINT.glob('*/*.wav')):
        dst=root/src.relative_to(PRINT)
        dst.parent.mkdir(parents=True,exist_ok=True)
        meta=Path(str(dst)+'.meta')
        music=src.parent.name=='Music'
        bed=src.parent.name=='Ambience'
        if not meta.exists():
            meta.write_text("""fileFormatVersion: 2
guid: %s
AudioImporter:
  externalObjects: {}
  serializedVersion: 6
  defaultSettings:
    loadType: %d
    sampleRateSetting: 0
    sampleRateOverride: 48000
    compressionFormat: %d
    quality: %s
    conversionMode: 0
  platformSettingOverrides: {}
  forceToMono: 0
  normalize: 0
  preloadAudioData: %d
  loadInBackground: %d
  ambisonic: 0
  3D: 1
  userData: 
  assetBundleName: 
  assetBundleVariant: 
"""%(uuid4().hex,2 if music else (1 if bed else 0),1 if music or bed else 0,'0.85' if music or bed else '1',int(not music),int(music)),encoding='utf-8')
        if not dst.exists() or digest(src)!=digest(dst):
            tmp=dst.with_suffix('.wav~')
            shutil.copyfile(src,tmp)
            os.replace(tmp,dst)
            print('+',src.relative_to(PRINT))
        assert digest(src)==digest(dst)
if __name__=='__main__':publish(sys.argv[1])

