"""Panoramas in longitude and latitude. Centre of frame is the vanishing point."""
import random,math
from PIL import Image, ImageDraw,ImageFilter,ImageChops
import numpy as np
import cv2
from math import pi,sin,cos
from pathlib import Path
W,H=4096,2048
def col(h):return np.array(list(bytes.fromhex(h)),np.float32)
def mix(a,b,k):return a+(b-a)*np.clip(k,0,1)[...,None]
def pic(a):return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def noise(x,y):
    t=np.random.random((y,x)).astype(np.float32)
    return cv2.resize(np.tile(t,(1,3)),(W*3,H),interpolation=cv2.INTER_CUBIC)[:,W:W*2]
def field(spec):
    m=np.zeros((H,W),np.float32)
    for n,wt,s in spec:m+=noise(n,int(n*s))*wt
    return m
for idx,(title,pal,cloud,sun,bx,by,r) in enumerate([
    ('Harbor','06091e 0c1440 172653 383972 985581 253563 101637','101434 212e5c 504b82 b46984','ffedbf',2310,776,44),
    ('Cloud','14214d 3d62a3 84c9db ffce99 fff3c0 6f80ae 252963','414886 747fc0 b2d7ea fffee2','fffac1',1840,924,38),
    ('Corona','120f34 302457 7e4269 f79567 ffcd88 61395a 201c46','2c2051 693658 ae5867 f6995e','ff964e',2048,972,91),
    ('Sunrise','28346c 7573af ff9e75 ffce7f fff2ac c57877 513661','77395b c7585f f99562 fff1a8','ffdf7a',2048,894,59)
]):
    if __import__('sys').argv[1:] and title not in __import__('sys').argv[1:]:continue
    random.seed(509+idx);np.random.seed(201+idx)
    cs=[col(k) for k in pal.split()]; c0,c1,c2,c3=[col(k) for k in cloud.split()]
    x=np.arange(W,dtype=np.float32)[None,:];y=np.arange(H,dtype=np.float32)[:,None]
    dist=np.hypot((x-bx)*cos((by-1024)*pi/H),y-by)
    air=np.stack([np.interp(y,[0,440,780,945,1020,1120,2048],k) for k in zip(*cs)],axis=2).astype('f')
    air=mix(air,col(sun),np.exp(-dist*.004)*(.44 if idx!=0 else .2))
    streak=field([(16,.52,2),(48,.28,1),(112,.13,1),(211,.07,2.5)])
    bg=mix(air,c3,(streak-.63)*1.4*np.exp(-((y-855)/170)**2))
    del air,streak
    img=pic(bg);del bg
    d=ImageDraw.Draw(img,'RGBA')
    for j in range([2700,140,1100,100][idx]):
        u,v=random.randrange(W),random.randrange(400,970)
        rr=random.random()**5*1.4+.25
        a=random.randrange(55,230)
        d.ellipse((u-rr,v-rr,u+rr,v+rr),(250,246,210,a))
        if rr>1.56:
            for dx,dy in [(2,0),(0,5)]:d.line((u-dx,v-dy,u+dx,v+dy),(240,248,255,a))
    for j in range(10):
        u,v=random.randrange(140,W-40),random.randrange(450,947)
        for k in range(55):d.line((u-k*2,v+k*.83,u-k*2-2,v+k*.83+.8),(255,239,192,130-2*k),1)
    for j in range(140):
        u,v=random.randrange(0,W),random.randrange(550,1010);l=random.randrange(58,535)
        d.polygon([(u,v),(u+l*.4,v-3),(u+l,v-14),(u+l*.31,v+1)],(255,214,160,random.randrange(5,24)))
    glow=col(sun)
    if idx in (2,3):
        for j in range(320):
            t=random.random()*pi*2;a=random.random()**5*490+96
            d.polygon([(bx,by),(bx+sin(t)*a,by+cos(t)*a),(bx+sin(t+.011)*a,by+cos(t+.011)*a)],(255,236,159,random.randrange(15,54)))
    for rad in [r*1.2,r*1.32,r*2,r*2.03,r*3.5]:
        d.ellipse((bx-rad,by-rad,bx+rad,by+rad),outline=(255,228,168,73),width=1)
    if idx==2:
        d.ellipse((bx-r,by-r,bx+r,by+r),fill=(50,22,56,255),outline=(255,212,128,255),width=5)
    else:d.ellipse((bx-r,by-r,bx+r,by+r),fill=(255,252,209,255))
    bg=np.asarray(img).astype('f')
    bg+=glow*((np.exp(-abs(dist-r)*.042)*.42+np.exp(-dist*.008)*.3)*np.clip((dist-r+16)/16,0,1))[:,:,None]
    del dist
    # Three strata of billowing vapour. Each contour has distinct rim, lit band and scalloped shadow.
    for bank,freq,h,amp in [(0,19,1060,93),(1,42,1110,103),(2,27,1230,180)]:
        if idx==0 and bank==2:break
        valley=np.exp(-((x-bx)/258)**2)*66
        field1=field([(freq,.50,.45),(freq*2,.28,.48),(freq*6,.14,.62),(freq*11,.08,.79)])
        profile=np.zeros((1,W),'f')
        for t in range(148):
            px=random.randrange(W); rr=random.uniform(31,167)
            wid=np.abs(x-px);wid=np.minimum(wid,W-wid)
            profile=np.maximum(profile, np.sqrt(np.maximum(0,1-(wid/rr)**2))*random.uniform(.12,1))
        level=(y-h-valley)/amp+profile*.86+field1*.58+np.sin(x*.02454369+1)*.065
        light=field1*.63+.44-np.minimum(level,1.2)*.32+.065*np.cos(y*.06+field1*11+profile*3)
        vapor=mix(c0,c1,np.clip(light*2-.15,0,1))
        vapor=mix(vapor,c2,(light-.39)*3)
        vapor=mix(vapor,c3,(light-.665)*8+np.exp(-abs(level)*22)*.7)
        vapor=mix(vapor,c0,np.clip((y-1180)/380,0,1))
        bg=mix(bg,vapor,np.clip(level*75,0,1)*(.86+.07*bank))
        del vapor,field1,level,light
    img=pic(bg);del bg
    d=ImageDraw.Draw(img,'RGBA')
    for j in range(220):
        u,v=random.randrange(4,W),random.randrange(970,1350);l=random.randrange(9,300)
        d.polygon([(u,v),(u+l*.4,v-4),(u+l,v-3),(u+l*.49,v+1)],(255,242,202,random.randrange(14,74)))
    for j in range(17):
        u=random.randrange(220,W-180);v=random.randrange(790,1010)
        for k in range(5):
            a=u+random.randrange(-65,65);b=v+random.randrange(-21,21);f=random.uniform(1,4)
            d.line((a-f*2,b-f,a,b,a+f,b-f,a+2*f,b-f*1.1),(37,36,73,142),1)
    if idx==0:
        # Horizon filled with lacquer-roofed steamer houses. Weather rolls across the water.
        shore=1038;water=Image.new('RGB',(W,H))
        wdraw=ImageDraw.Draw(water)
        for k in range(shore,H):
            q=(k-shore)/986
            wdraw.line((0,k,W,k),tuple(int(i) for i in col('253a60')*(1-q)**2+col('080f26')*(2*q-q*q)))
        shafts=[]
        for layer in range(3):
            near=[(43,48,92),(32,37,76),(19,27,57)][layer]
            z=shore+3*layer;u=0
            while u<W:
                w=random.randint(13,65);h=random.randint(12,59)*(1.65-layer*.35)
                if random.random()<.16:h*=1.5
                c=near;xx=u+w*.5
                wdraw.rectangle((u,z-h,u+w,z),c)
                wdraw.polygon([(u-5,z-h+2),(u-2,z-h-2),(xx,z-h-12),(u+w+4,z-h-2),(u+w+5,z-h+2)],c)
                if w>=32 and random.random()<.4:
                    for tier in range(random.randrange(1,4)):
                        y1=z-h-16*tier
                        wdraw.rectangle((xx-w*.31,y1-18,xx+w*.31,y1),c)
                        wdraw.polygon([(xx-w*.48,y1-15),(xx-w*.49,y1-21),(xx,y1-26),(xx+w*.49,y1-21),(xx+w*.48,y1-15)],c)
                        wdraw.line((xx-w*.37,y1-15,xx+w*.37,y1-15),(195,103,73),1)
                        wdraw.line((xx,y1-24,xx,y1-34),c,1)
                    wdraw.ellipse((xx-1,y1-35,xx+1,y1-33),(252,172,82))
                for a in range(u+3,u+w-3,7):
                    for b in range(z-7,int(z-h+1),-10):
                        if random.random()<.38:wdraw.rectangle((a,b,a+2,b+3),random.choice([(237,121,64),(227,182,118),(144,80,89)]))
                if layer==2:
                    if random.random()<.68:shafts.append((xx,random.randint(24,153)))
                    if random.random()<.33:
                        for i in range(8):
                            a=u+i*w/8;b=z-h-5+sin(i*pi/8)*7
                            wdraw.ellipse((a-1,b-2,a+1,b+1),(254,111,50))
                u+=w+random.randint(-1,14)
        mask=Image.new('L',(W,H));ImageDraw.Draw(mask).rectangle((0,shore,W,H),255)
        mask=ImageChops.lighter(mask,water.convert('L').point(lambda v:255 if v>1 else 0))
        img.paste(water,mask=mask)
        d=ImageDraw.Draw(img,'RGBA')
        for x1,h in shafts:
            for k in range(32):
                z=random.uniform(1,h);r=random.uniform(.5,4.5+z*.086);a=x1+random.uniform(-11,11)
                d.line((a-r,z+1046,a+r,z+1046),random.choice([(255,121,55,97),(254,178,82,123),(212,88,98,80)]),1)
        for j in range(3700):
            u=random.randrange(0,W);v=int(1046+random.random()**2*859);l=random.randint(3,49)
            d.line((u,v,u+l,v),random.choice([(230,238,249,23),(68,124,185,50),(10,25,48,59)]))
        for j in range(435):
            u=random.randrange(0,W);v=int(1046+random.random()**1.4*372)
            d.ellipse((u-2,v-3,u+2,v+2),(252,151,85,196))
            for k in range(6):d.line((u-k*.5,v+3+1.5*k,u+2+.5*k,v+3+1.5*k),(255,149,68,114-13*k))


    # Align poles and longitude seam.
    edge=img.crop((0,0,1,H)).resize((24,H));img.paste(edge,(W-24,0),Image.fromarray(np.tile(np.linspace(0,255,24,dtype=np.uint8),(H,1))))
    img.save('Paint/NX_'+title+'.png')
    img.crop((1408,600,2688,1320)).resize((880,495)).save('Review/'+title+'.jpg',quality=95)
    print(title,flush=True)



