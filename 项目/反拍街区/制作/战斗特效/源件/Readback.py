"""Compare a color-removed double beat, first/last active tick, and the delivered film."""
from Proof import *
import imageio_ffmpeg, subprocess, xml.etree.ElementTree as ET
tmp=data.parent
def read_frame(t):
    with open(tmp/'Review'/'reel.rgb','rb') as file:
        n=1280*720*3;file.seek(n*t)
        return Image.frombytes('RGB',(1280,720),file.read(n)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
def label(image,name):
    d=ImageDraw.Draw(image)
    d.rectangle((0,0,196,24),fill='#110e20');lab(d,9,3,name,15,'#cffb25')
    return image
p=Image.new('RGB',(1280,6*178),'#121122')
for i,(t,n) in enumerate([(678,'01 / LOCK'),(694,'01 / ACTIVE'),(709,'HOLD'),(731,'02 / LOCK'),(744,'02 / ACTIVE'),(755,'OUT')]):
    f=read_frame(t).crop((0,215,1280,571)).resize((640,178),Image.Resampling.LANCZOS)
    p.paste(ImageOps.grayscale(f).convert('RGB'),(640,178*i))
    p.paste(label(f,f'{t:04}    {n}'),(0,178*i))
p.save(review/'TwoBeats.png')
plate=Image.new('RGB',(1160,1030),'#110d20')
for i,(a,b,n) in enumerate([('WindmillBefore','Windmill_Hit','WINDMILL'),('PincerTrial','Backbeat_Pincer','PINCER'),('WinBefore','Win_Win','VICTORY')]):
    for j,k in enumerate([a,b]):
        f=Image.open(review/(k+'.png')).crop((288,211,868,548))
        plate.paste(label(f,('FINAL     ' if j else 'TEST      ')+n),(j*580,i*344))
plate.save(review/'Changes.png')
plate=Image.new('RGBA',(1120,302),'#211d39')
for i,k in enumerate(['TimingA','WarnRush']):
    im=Image.open(review/'TimingA.png') if i==0 else Image.open(data/'WarnRush.png')
    for j,idx in enumerate([0,3,6]):
        m=items['WarnRush']
        x,y=idx%m['cols']*424+2,idx//m['cols']*74+2
        plate.alpha_composite(im.crop((x,y,x+420,y+70)).resize((540,75)),(10+555*i,40+j*86))
label(plate,'TEST   /   INSIDE');lab(ImageDraw.Draw(plate),567,4,'FINAL   /   EDGES',15,'#cffb25')
plate.convert('RGB').save(review/'Timing.png')
# Normalize alpha geometry to a 96 px long edge and compare the reveal of the contact area. No third-party visuals leave temp.
xml=ET.parse(tmp/'noteSplashes.xml')
ref=Image.open(tmp/'noteSplashes.png').convert('RGBA');images=[]
for item in list(xml.getroot())[:4]:
    a=item.attrib
    x,y,w,h=(int(a[n]) for n in ('x','y','width','height'))
    mark=Image.new('RGBA',(260,298));mark.alpha_composite(ref.crop((x,y,x+w,y+h)),(-int(a.get('frameX','0')),-int(a.get('frameY','0'))));images.append(mark)
side=Image.new('RGBA',(560,216),'#231c36')
lines=['work\tcel\tms\tvisible\tcenter_18x18']
for r,(key,imgs,times) in enumerate([('Impact1',images,[0,41.7,83.3,125]),('Hit',[sprite('Hit',i) for i in range(5)],[0,16.7,50,83.3,116.7])]):
    for i,(im,ms) in enumerate(zip(imgs,times)):
        sc=96/max(im.size)
        im=im.resize((round(im.width*sc),round(im.height*sc)),Image.Resampling.LANCZOS)
        p=Image.new('RGBA',(110,106));paste(p,55,53,im)
        a=np.asarray(p)[:,:,3]>63
        lines.append(f'{key}\t{i}\t{ms}\t{a.sum()}\t{a[44:62,46:64].sum()}')
        side.alpha_composite(p,(110*i,106*r))
side.save(tmp/'contactStudy.png')
(review/'Alpha.tsv').write_text('\n'.join(lines),encoding='utf8')
print('\n'.join(lines))
f=imageio_ffmpeg.get_ffmpeg_exe()
out=subprocess.run([f,'-loglevel','error','-i',str(review/'Backbeat.mp4'),'-vf',r'select=eq(n\,50)','-vframes','1','-f','rawvideo','-pix_fmt','rgb24','pipe:1'],capture_output=True,check=True)
e=np.abs(np.array(Image.frombytes('RGB',(1280,720),out.stdout),float)-np.array(read_frame(50),float)).mean()
print('decoded MAE at frame 50',e);assert e<7
assert np.array_equal(np.asarray(read_frame(50)),np.asarray(Image.open(review/'Backbeat_Pincer.png'))[:,:,:3])
print(imageio_ffmpeg.count_frames_and_secs(str(review/'Backbeat.mp4')))
