from pathlib import Path
import hashlib,shutil,sys
from PIL import Image,ImageDraw,ImageFont
import xml.etree.ElementTree as xml
u=Path(sys.argv[1]);w=Path(__file__).parent.parent/'预览'/'Play'
result=xml.parse(u/'verified.xml').getroot()
print(result.attrib)
assert result.attrib['result']=='Passed'
for a in result.findall('.//test-suite[@type="Assembly"]'):print(a.attrib['name'],a.attrib['total'])
for src in (u/'Logs',u/'Logs'/'WorldReview'):
 for f in src.glob('*.png'):
  if f.stem.startswith('spring-') or f.name in ['BeforeRelease.png','Release.png','Offering.png','Flight.png','BridgeGrow.png','Lift.png','Vein1.png','Pickup1.png','Bloom.png']:shutil.copy2(f,w/f.name)
shutil.copy2(u/'verified.xml',w/'verified.xml')
h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
files=[f.relative_to(u) for k in ['Scripts/Combat','Scripts/World','Tests/Combat','Tests/World']for f in (u/'Assets'/k).rglob('*.cs')]
(w/'驱动复验.sha256').write_text(''.join(h(u/a)+'  '+a.as_posix()+'\n'for a in sorted(files)),encoding='utf-8')
a=Image.new('RGB',(1970,1890),'#153035');d=ImageDraw.Draw(a)
def text(x,y,t,n,c):d.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n),fill=c)
text(36,22,'驮春记    /    收种与还春',45,'#ffefd2')
text(37,94,'Unity PlayMode    ·    练习场与结局实拍',26,'#92dcc7')
for i,(file,label)in enumerate([('spring-line','01    双目标花印与扑击预警'),('spring-stag-wall','02    鹿脚为圆心，场边截断'),('Offering','03    青禾托种'),('Release','04    离手帧，掌中原件收起'),('Flight','05    杏核升起'),('Lift','06    满满站起')]):
 x=35+955*(i%2);y=155+(i//2)*576
 a.paste(Image.open(w/(file+'.png')).resize((937,527),Image.Resampling.LANCZOS),(x,y));text(x,y+530,label,24,'#ffcf83')
a.save(w/'收种与还春.jpg',quality=95)

