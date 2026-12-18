"""Render camera backgrounds from the matching environment artist's source drawings, review only."""
from sun_setting import *
dir=Path(sys.argv[2])/'Plates'
dir.mkdir(exist_ok=True)
for name in ['Sunpier','Ridge','Corona','Rink','Mirror']:
    nightfight=name in ('Rink','Mirror')
    plate(name,night if nightfight else scene,64 if nightfight else 0).save(dir/(name+'.png'))
(dst/'相机底图原件SHA256.txt').write_text(''.join(v+'  '+k+'\n' for k,v in sorted(digest.items())),encoding='utf8')

