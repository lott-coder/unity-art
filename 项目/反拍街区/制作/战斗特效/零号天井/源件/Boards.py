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


def grounds():
    z=img(1240,1380)
    for j,(sign,active) in enumerate([(1,False),(-1,True)]):
        y=44+332*j
        label(z,30,y-13,'万籁禁区    /    '+('后排安全    ·    预告' if not j else '前排安全    ·    有效'),22,'#d4ff46')
        c=y+145
        a=c-sign*44
        for low,high in ((c-123,a-38),(a+38,c+123)):
            thumb(z,('Fire' if active else 'Warn')+'ZeroMute',4,620,(low+high)//2,1166,high-low)
        thumb(z,'ZeroSafe',5,620,a,1166,76)
    for j,(k,title) in enumerate([('WarnZeroCrash','归零崩拍    /    低位预告'),('FireZeroCrash','归零崩拍    /    冲击')]):
        y=700+j*325
        label(z,30,y,title,22, '#91f8ff')
        thumb(z,k,3,620,y+156,1166,246)
    z.convert('RGB').save(out/'Ground.png')
    z=img(1240,916)
    for j in range(2):
        label(z,38,30+330*j,'高幕    /    生效第 '+str(1+j*6)+' 帧',20, '#ff93a9')
        thumb(z,'ZeroCurtain',j*3,620,184+330*j,1166,284)
    for i in range(3):
        thumb(z,'ZeroCrashGap',i*2,222+i*399,790,382,99)
    label(z,36,690,'接续间隔    /    两侧上跳提示',20,'#9affed')
    z.convert('RGB').save(out/'Curtain.png')
def motifs():
    z=img(1520,1210)
    for i,j in enumerate([0,4,6,8,11,13,16,18,20,0,3,6]):
        x=190+380*(i%4);y=30+397*(i//4);k='ZeroShift' if i<9 else 'ZeroCrown'
        label(z,x-168,y,k+'   /   '+str(j+1).zfill(2),18,'#b0ffff' if i<9 else '#f2dcff')
        thumb(z,k,j,x,y+189)
    z.convert('RGB').save(out/'Shift.png')
    z=img(1380,1140)
    for i,k in enumerate(['ZeroMuteHit','ZeroCrashHit','ZeroEvade','ZeroBreak','ZeroOut']):
        label(z,22,i*226+26,k,20,'#f4f3ff')
        for j,t in enumerate([0,.25,.57,.93]):
            thumb(z,k,min(len(data[k]['steps'])-1,int(len(data[k]['steps'])*t)),175+340*j,124+226*i)
    z.convert('RGB').save(out/'Motifs.png')
if __name__=='__main__':grounds();motifs()

