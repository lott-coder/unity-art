"""Compare the hand-blocked keys to actual studio-evaluated exposures. Only the timing and inbetweens differ."""
from master import *
import charge as c
from PIL import ImageDraw, ImageFont
import imageio_ffmpeg as ff
def raw(k,t,rig):
 if t<4 or rig:return get(Rin,k,t)
 return [p for age,p in c.tracks[k] if age+4<=t][-1]
def parts(p):
 return p if type(p)==list else v.layers(p)
def coord(p,b):
 return next(z for n,_,z in parts(p) if n==b)
def test():
 dest=home/'预览'
 fonts=lambda n:ImageFont.truetype('msyhbd.ttc',n)
 cap=fonts(23);tag=fonts(19)
 frames=[];log=['clip\tmode\tframe\theadX\theadY\tgripX\tgripY\tshoeX\tshoeY']
 ink='#131228';off='#fff9e3';cold='#94ebff';flame='#ff9457'
 def write(im,xy,s,font,color):ImageDraw.Draw(im).text(xy,s,fill=color,font=font,anchor='mm')
 for k in ('RBladeCharge','RGunCharge'):
  for rig in (False,True):
   for t in range(45):
    po=raw(k,t,rig)
    log.append('\t'.join(map(str,[k,'rig' if rig else 'key',t,*[round(r*.6,3) for n in ['Crest','NearGrip','LeadShoe'] for r in coord(po,n)[:2]]])))
   for n in ['LeadShoe','RearShoe']:assert len({tuple(coord(raw(k,t,rig),n)) for t in range(4,45)})==1
  for t in range(45):
   if t>=4 and t-4 in {x for x,q in c.tracks[k]}:
    for part in ['Crest','NearGrip','Zip','LeadShoe']:
     assert math.dist(coord(raw(k,t,True),part)[:2],coord(raw(k,t,False),part)[:2])<.001
  for rig in (False,True):
   delta=[math.dist(coord(raw(k,t-1,rig),'NearGrip')[:2],coord(raw(k,t,rig),'NearGrip')[:2])*.6 for t in range(5,45)]
   print(k,rig,'max grip travel',round(max(delta),3))
 (dest/'蓄锋取样.tsv').write_text('\n'.join(log)+'\n')
 out=dest/'蓄锋对照.mp4'
 enc=ff.write_frames(str(out),(1280,720),fps=60,codec='libx264',quality=None,output_params=['-crf','16','-preset','veryfast','-movflags','+faststart'])
 enc.send(None)
 used={}
 for k in ('RBladeCharge','RGunCharge'):
  for repeat in range(2):
   for f in range(83):
    t=f if f<45 else f-45
    page=Image.new('RGB',(1280,720),ink);p=ImageDraw.Draw(page)
    title=('低身纳刀' if k=='RBladeCharge' else '双枪交叉')+'    /    '+('等待   ' if f<45 else '松手   ')+str(t).zfill(2)+' F'
    write(page,(640,86),title,cap,off)
    p.line((640,165,640,538),'#474263',2)
    for ix,rig in enumerate((False,True)):
     x=328+624*ix
     write(page,(x,182),['原画关键姿势','Spine 分件补间'][ix],cap,[flame,cold][ix])
     p.line((x-240,475,x+240,475),'#62597b',2)
     po=raw(k,t,rig) if f<45 else get(Rin,k.replace('Charge','Full'),t)
     src,(ox,oy)=art(Rin,po);key=hashlib.sha256(src.encode()).hexdigest()
     if key not in used:
      im=raster(src);l,u,r,b=im.getbbox()
      im=im.crop((l,u,r,b)).resize((round((r-l)*.6),round((b-u)*.6)),Image.Resampling.LANCZOS)
      used[key]=(im,round((ox-l)*.6),round((oy-u)*.6))
     im,dx,dy=used[key]
     page.paste(im,(x-dx,475-dy),im)
    write(page,(640,613),'同脚点与同一组关键姿势    /    32 帧蓄满    /    44 帧收住    /    松开后第 8 帧击出',tag,off)
    write(page,(640,660),'离线角色校样    ·    每段原速两次    ·    120 PPU    ·    720p    ·    60 Hz',tag,cold)
    enc.send(page.tobytes())
 enc.close()
 it=ff.read_frames(str(out));h=next(it);n=0
 for fp in it:
  if n==180:Image.frombytes('RGB',h['size'],fp).save(dest/'蓄锋双枪.png')
  n+=1
 assert n==332 and h['fps']==60
if __name__=='__main__':test()
