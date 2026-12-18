"""Add two original landmarks in the existing map's ink and redraw their pin symbols."""
from pathlib import Path
from PIL import Image, ImageDraw
import sys
out=Path(sys.argv[1]); original=Path(__file__).resolve().parents[1]/'城市与切台'/'cityprint.py'
source=original.read_text(encoding='utf-8-sig').rsplit('far();waterfront();city();foreground();cab()',1)[0]
exec(compile(source,str(original),'exec'))
# Reference positions match SevenCity.cs after remapping from print to canvas space.
coords=[(0,181,563,1.04),(1,337,317,.85),(2,344,651,.87),(3,510,495,1.02),(4,688,479,1.07),(5,869,328,.91),(6,871,720,.91),(7,1081,265,.83),(8,1081,405,.76),(9,1087,578,.79),(10,1091,755,.84),(11,1537,522,.99),(12,1734,509,1.03)]
im=layer();d=ImageDraw.Draw(im)
for row in coords: landmark(*row)
# Sluice, a wide spillway between two square winding towers. Seen from above the headrace.
x,y=1326,365
box(x-92,y+5,45,117,26,0);box(x+47,y-13,47,124,24,0)
poly([(x-52,y-83),(x+51,y-98),(x+71,y-82),(x-43,y-66)],'#2d6172','#78cdc2',2)
poly([(x-52,y-83),(x+51,y-97),(x+49,y-16),(x-51,y+1)],'#152838','#548f96',2)
for i in range(5):
 q=x-43+i*19; z=i*3
 poly([(q,y-21-z),(q+13,y-23-z),(q+19,y+21-z),(q-7,y+26-z)],'#346d7b','#67b4b2',2)
 line([(q+4,y-20-z),(q+4,y+24-z)],'#9ae4d0',2)
line([(x-98,y-96),(x+114,y-123)],'#93c9be',3)
line([(x-98,y-88),(x+114,y-115)],'#446b6e',2)
for i in range(7):
 q=x-76+i*25
 poly([(q,y-89-i*3),(q+9,y-90-i*3),(q+6,y-84-i*3),(q-2,y-83-i*3)],'#d99c68')
# Spire, faceted prism raised above its skybridge platform. The two faces reflect different bands.
x,y=1324,672
box(x-54,y,105,30,38,1);line([(x-72,y+19),(x+92,y-2)],'#8a6c86',3)
poly([(x-37,y-27),(x-27,y-91),(x+6,y-159),(x+42,y-99),(x+34,y-27),(x-1,y-16)],'#343453','#c28ca5',3)
poly([(x+6,y-159),(x+42,y-99),(x+34,y-27),(x-1,y-16),(x+11,y-83)],'#624d68','#e2b5bc',3)
poly([(x-27,y-91),(x+11,y-83),(x-1,y-16),(x-37,y-27)],'#4b526f','#a58bac',2)
line([(x-26,y-87),(x+10,y-81),(x+42,y-98)],'#f7bc9a',3)
line([(x+4,y-157),(x-15,y-87),(x-21,y-39)],'#9e94bc',2)
for i,cl in enumerate(('#79658f','#ad728b','#b295a2')):
 line([(x+26,y-91),(x+99,y-110-i*10),(x+140,y-107-i*13)],cl,2)
for i in range(4):line([(x-34+i*24,y-25),(x-48+i*28,y+1)],'#ad89a2',3)
save(im,'AirCityLandmarks')
for idx,col in ((13,'#77F7DF'),(14,'#FFD0A0')):
 im=Image.new('RGBA',(144,144));d=ImageDraw.Draw(im)
 poly([(72,4),(132,36),(132,108),(72,140),(12,108),(12,36)],'#11172c',col,6)
 if idx==13:
  for q in (39,96):rect(q,38,11,59,col)
  line([(41,55),(104,55)],col,5);line([(42,72),(103,72)],col,5)
  line([(36,107),(53,100),(70,108),(90,100),(109,106)],col,4)
 else:
  poly([(73,27),(103,71),(73,116),(41,71)],'#524061',col,5)
  line([(73,30),(83,71),(72,114)],col,4);line([(43,71),(83,71),(102,71)],col,3)
 save(im,f'TourPin{idx:02d}')
