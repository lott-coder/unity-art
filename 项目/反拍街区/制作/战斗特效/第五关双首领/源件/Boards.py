from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import sys,json
base=Path(__file__).resolve().parent
out=base.parent/'预览'
tmp=Path(sys.argv[1])
data={r['key']:r for r in json.loads((base/'Cels.json').read_text())['items']}
def cell(k,j,w=None,h=None):
    r=data[k];cw,ch,n=r['w'],r['h'],r['cols'];x=3+(cw+6)*(j%n);y=3+(ch+6)*(j//n)
    im=Image.open(tmp/'Baked'/(k+'.png')).convert('RGBA').crop((x,y,x+cw,y+ch))
    if w or h:im=im.resize((w or round(cw/r['ppu']*72),h or round(ch/r['ppu']*72)),Image.Resampling.LANCZOS)
    return im
def img(w,h):return Image.new('RGBA',(w,h),'#151329')
def label(im,x,y,s,px=18,c='#fff9eb'):
    d=ImageDraw.Draw(im);d.text((x,y),s,font=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',px),fill=c,anchor='lm')
def thumb(im,k,i,x,y,w=None,h=None,flip=False):
    piece=cell(k,i,w,h)
    if flip:piece=ImageOps.mirror(piece)
    im.alpha_composite(piece,(round(x-piece.width*.5),round(y-piece.height*.5)))
def proof():
    z=img(1240,1680)
    for j,(kind,title) in enumerate([('SurgeRoll','破堤鼓    /    双向全纵深低浪'),('SurgeFlood','回灌    /    中间安全 5.70'),('PrismPair','双曝    /    镜像落点'),('PrismRow','横裁    /    换排'),('PrismColumn','纵裁    /    左右错开')]):
        y=[28,625,922,1078,1298][j];label(z,21,y,title,22,'#cefa38')
        a='Warn'+kind;b='Fire'+kind
        if j==0:
            for i in range(4):thumb(z,a,[0,3,5,7][i],216+288*i,y+149,69,246)
            for d in (-1,1):
                thumb(z,b,2,620+d*424,y+437,69,246,d<0)
                thumb(z,'SurgeGap' if d<0 else 'PrismGap',3,620+d*113,y+437,130,88)
            label(z,21,y+297,'波头推进   /   每侧 .96 米   ·   两种接续提示',18)
        if j==1:
            thumb(z,a,6,225,y+149,378,246,True)
            thumb(z,b,2,1015,y+149,378,246)
        if j==2:
            for i in range(4):thumb(z,a if i<3 else b,[0,4,7,2][i],174+i*295,y+73,193,78)
        if j==3:
            for i in range(2):thumb(z,a if i==0 else b,[5,2][i],620,y+50+74*i,1166,66)
        if j==4:
            for i in range(5):thumb(z,a if i<3 else b,[0,4,7,1,4][i],145+i*240,y+147,194,246)
    label(z,21,1633,'BACKBEAT     /     第五关   ·   场内危险     /     1280 × 720 投影尺寸',20)
    z.convert('RGB').save(out/'Zones.png')
    z=img(1444,786)
    for i,name in enumerate(('Surge','Prism')):
        for j,tag in enumerate(('Hit','Break','Phase','Out')):
            k=name+tag
            label(z,16+360*j,25+386*i,k,19,'#ffbf61' if not i else '#e1bcff')
            thumb(z,k,[2,3,4,5][j],182+360*j,208+386*i,round(data[k]['w']/data[k]['ppu']*60),round(data[k]['h']/data[k]['ppu']*60))
    z.convert('RGB').save(out/'Signals.png')
if __name__=='__main__':proof()

def boundaries():
    z=img(1240,1320)
    for i,mid in enumerate([0,-3.95,4.65]):
        y=164+i*293;x=620+mid*72
        for d in (-1,1):
            edge=620+d*583
            start=x+205.2*d
            width=max(0,round(d*(edge-start)))
            if width>0: thumb(z,'WarnSurgeFlood',6,(edge+start)/2,y,width,246,d<0)
        label(z,24,y-142,f'SURGE    /    X  {mid:+.2f}   ·   预告固定安全边',16)
    for i,mid in enumerate([3.15,.64,0]):
        y=954+i*126
        label(z,24,y-51,f'PRISM    /    X  {mid:+.2f}   ·   左右镜像',16)
        for d in ((-1,1) if mid else (1,)):
            thumb(z,'WarnPrismPair',6,620+72*d*mid,y,193,78)
    z.convert('RGB').save(out/'Bounds.png')
    z=img(1280,720)
    for i in range(2):
        thumb(z,'SurgeSpout',i*3,230+402*i,360,378,342,i==0)
        thumb(z,'FireSurgeFlood',i*3,230+402*i,531,378,246,i==0)
        thumb(z,'PrismBeam',i*3,930+220*i,264,193,532)
        thumb(z,'FirePrismPair',i*3,930+220*i,530,193,78)
    z.convert('RGB').save(out/'Uprights.png')
if __name__=='__main__':boundaries()

