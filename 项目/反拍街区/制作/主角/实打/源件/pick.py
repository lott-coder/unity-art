from pathlib import Path
import csv,os,itertools
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent;dst=here.parent/'预览';tmp=Path(os.environ['BAKE'])
def rows(roll):
 return {k:list(g) for k,g in itertools.groupby(csv.DictReader((tmp/roll/'Shots.tsv').open(encoding='utf-8-sig'),delimiter='\t'),lambda x:x['take'])}
def entries(seq):
 return [r for i,r in enumerate(seq) if i and (r['hold']=='True' and seq[i-1]['hold']=='False' or 'TakeHit.' in r['cues'] or int(r['eHp'])<int(seq[i-1]['eHp']))]
def out(roll):
 for k,rs in rows(roll).items():
  print(k,' '.join(f"{r['f']}:{r['move']}/{r['age']}({float(r['ex'])-float(r['hx']):.2f},{float(r['ez']):.2f})" for r in entries(rs)) or rs[-1]['phase'])
def still(roll,k,i):
 return Image.open(tmp/roll/k/f'{int(i):03}.jpg')
if __name__=='__main__':out('Prior')
