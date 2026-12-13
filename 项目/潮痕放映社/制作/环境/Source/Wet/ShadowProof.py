"""Compare shadows in matching fixed poses. Run from the environment art folder."""
from pathlib import Path
import hashlib
import json
import cv2
import numpy as np

root = Path('Review/Wet')
def frame(key):
    return cv2.imread(str(root / (key + '.png')))[:, :, ::-1].astype(float)
def crop(rgb, rect):
    x, y, width, height = rect
    return rgb[y:y+height, x:x+width]

old, lit, control, loaded = map(frame, ['Dry','deliver','deliverUnlit','Reload'])
out = {
    'review': 'Unity art stage. Same pose at 0.93 s. Only actor shadows disabled for control.',
    'size': [1280,720],
    'threshold': 'mean RGB decrease >12, scale 0..255. Rects are x,y,width,height from top left.',
    'prefabReloadMeanAbsoluteDifference': float(np.abs(loaded-lit).mean()),
    'regions': {}
}
for name, rect in [('ChengCheng',(265,499,190,50)), ('ReelCrab',(593,398,266,40)), ('TicketGull',(950,423,260,50))]:
    diff = crop(control-lit,rect).mean(axis=2)
    region = diff>12
    assert region.any(), name
    out['regions'][name] = dict(rect=rect,shadowPixels=int(region.sum()),averageDecrease=round(float(diff[region].mean()),1))
out['floorRgbChangeWithoutShadow'] = {
    str(rect): crop(control-old,rect).mean((0,1)).round(1).tolist()
    for rect in [(400,450,500,85),(60,550,1160,140),(40,425,220,125),(890,460,340,75)]}
out['sha256'] = {f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(root.glob('*.png'))}
(root/'Measurements.json').write_text(json.dumps(out,indent=2),encoding='utf8')
print(out['regions'])
