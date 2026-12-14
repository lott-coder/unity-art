"""用外部读数与 Blender 试验表校对页面。加 --update 时重新嵌入。"""
import csv
import json
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
raw = json.loads((here / '读数.json').read_text(encoding='utf8'))
with (here / 'support.csv').open(encoding='utf8') as f:
    rows = list(csv.DictReader(f))
keys = ('frame', 'A_drift_mm', 'B_drift_mm', 'A_min_mm', 'B_min_mm', 'knee_shift_mm')
samples = [[float(r[k]) for k in keys] for r in rows]
check = [round(max(abs(row[i]) for row in samples), 2) for i in range(1, 6)]
assert len(samples) == 41 and check == [58.89, 0.08, 4.78, 0.29, 36.10]
assert all(float(r['hip_shift_mm']) == 0 for r in rows)
payload = dict(foot=samples, eye=raw['gd']['eye']['rows'], steps=raw['gd']['steps'],
               unity=raw['unity'], water=raw['westag']['overlap_mae'])
path = here / '对照.html'
html = path.read_text(encoding='utf8')
pos = re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S)
if '--update' in sys.argv:
    text = json.dumps(payload, ensure_ascii=False, separators=(',', ':'))
    path.write_text(html[:pos.start(1)]+text+html[pos.end(1):], encoding='utf8')
else:
    assert json.loads(pos[1]) == payload
    print('页面读数、支撑试验与外部复测一致')
