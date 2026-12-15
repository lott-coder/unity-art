"""Stage only in a fresh directory. Preserve existing GUIDs on subsequent WAV-only edits."""
from river import *
import shutil,uuid,sys
loops=['Travel','Battle','Night','Day','Wreck']
def guid(s):return uuid.uuid5(uuid.NAMESPACE_URL,'River/Audio/20261215/'+s).hex
if __name__=='__main__':
    folder=Path(sys.argv[1])/'RiverAudio';folder.mkdir(parents=True)
    folder.with_suffix('.meta').write_text(f"""fileFormatVersion: 2
guid: {guid("RiverAudio")}
folderAsset: yes
DefaultImporter:
  externalObjects: {{}}
  userData:
  assetBundleName:
  assetBundleVariant:
""")
    for src in OUT.glob('*.wav'):
        name=src.stem;stream=name in loops
        shutil.copy2(src,folder/src.name)
        (folder/(src.name+'.meta')).write_text(f"""fileFormatVersion: 2
guid: {guid(name)}
AudioImporter:
  externalObjects: {{}}
  serializedVersion: 6
  defaultSettings:
    loadType: {2 if stream else 0}
    sampleRateSetting: 0
    sampleRateOverride: 48000
    compressionFormat: {1 if stream else 0}
    quality: {0.9 if stream else 1}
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
""")

