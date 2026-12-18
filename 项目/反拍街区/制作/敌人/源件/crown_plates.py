"""Same-size crops of unmodified gameplay subjects from the Unity capture."""
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import csv,sys
t=Path(sys.argv[1]);o=Path(__file__).resolve().parents[1]/'预览/绝响'
rows={(r['test'],int(r['tick'])):r for r in csv.DictReader((o/'drive.tsv').open(encoding='utf-8-sig'),delimiter='\t')}
ink='#140f21';light='#fff0df';red='#ff6b69';gold='#ffcb72'
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
def board(n,actions):
    im=Image.new('RGB',(1232,802),ink)
    d=ImageDraw.Draw(im)
    for i,(test,num,title)in enumerate(actions):
        r=rows[test,num];x=8+(i%3)*408;y=8+(i//3)*397
        left=max(0,min(880,round(640+(float(r['x'])-64)*72)-200))
        top=max(0,round(490-72*float(r['z']))-299)
        with Image.open(t/r['shot'])as photo:im.paste(photo.crop((left,top,left+400,top+340)),(x,y))
        d.text((x+10,y+361),title,font=font(21),fill=light,anchor='lm')
        tag=('转形 '+str(r['shift']).zfill(2) if r['form']=='Shifting' else 'F '+str(num).zfill(3))
        d.text((x+388,y+361),tag,font=font(17),fill=red if r['form']=='Silence' else gold,anchor='rm')
    im.save(o/(n+'.png'))
board('天井六格',[('Open',44,'静默  /  斜杠面具'),('Shift',42,'发射环崩开'),('Shift',58,'四臂升起'),('Shift',174,'万籁禁区  /  横向拉开'),('Shift',250,'归零崩拍  /  握合砸地'),('Out',173,'复播  /  冠冕落地')])
board('破势六格',[('Guard',11,'破浪肩  /  硬扛'),('Guard',72,'万籁禁区仍出手'),('MioBreak',100,'追拍预告中承力'),('MioBreak',123,'破势  /  挑空'),('Wall',23,'阿拍  /  撞墙'),('MioWall',89,'弥音  /  起身仍失衡')])
