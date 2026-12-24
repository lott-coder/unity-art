from paint import *
from hashlib import sha256
from PIL import ImageChops
P=Path(sys.argv[1]);V=SRC.parent/'验证'
def read(path):
    with open(path,encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def same(*files):
    hashes=[sha256((P/(i+'.png')).read_bytes()).hexdigest() for i in files];assert len(set(hashes))==1
    return hashes[0]
frames=read(DEST/'Poses.csv');arts={r['name'] for r in read(DEST/'Sprites.csv')}
out=[]
for mode in ['Seek','Play','Tip']:
    logs=read(P/(mode+'.csv'));e=[];h=[];emit=[]
    for row in logs:
        i=int(float(row['clipFrame']));r=frames[i]
        if mode=='Tip':
            assert int(row['emit'])==int(19<=i<=34 or 69<=i<=84)
            if int(row['emit']):emit.append(float(row['nearest_px']))
            continue
        for target,lst in [('tip',e),('heel',h)]:
            lst.append(hypot(*(float(row[target+k])-float(r[target+k]) for k in 'XY')))
        for name in ['Arc','Air','Curl']:
            key=f'{name}{i:03d}'
            assert row[name.lower()]==(key if key in arts else ''),(mode,i,key,row)
    if e:out.append(f'{mode}  samples={len(logs)}  maxTipPx={max(e):.6f}  maxHeelPx={max(h):.6f}  wrongFrame=0')
    else:out.append(f'{mode}  samples={len(logs)}  emissionSamples={len(emit)}  maxNearestPxWhileEmitting={max(emit)}')
out+=['back/hold/again '+same('Back','Hold','Again','Full029'),'skip/empty '+same('Skip','Empty')]
vis=[];hot=[];strength=[]
with (V/'Edge.csv').open('w',encoding='utf-8',newline='') as file:
    wr=csv.writer(file);wr.writerow(['frame','tipX','tipY','tipSpeedPxPerFrame','changed12','peak','within14px35','tipPeak','prevTip14px35'])
    for i in list(range(18,48))+list(range(68,98)):
        r=frames[i]
        x,y=[float(r['tip'+k]) for k in 'XY'];u,v=[float(frames[i-1]['tip'+k]) for k in 'XY']
        files=[P/f'{prefix}{i:03d}.png' for prefix in ('Edge','Base')]
        a,b=[Image.open(fn).crop((960,0,1920,1080)).convert('RGB') for fn in files]
        d=np.asarray(ImageChops.difference(a,b)).max(2)
        def region(m,n):
            px,py=round(m),round(n)
            q=d[py-15:py+16,px-15:px+16]
            j,k=np.indices(q.shape)
            return q[(k+px-15-m+.5)**2+(j+py-15-n+.5)**2<=14**2]
        active=region(x,y)
        speed=hypot(x-u,y-v);pix=(active>35).sum()
        wr.writerow([i,x,y,round(speed,2),(d>12).sum(),d.max(),pix,active.max(),(region(u,v)>35).sum()])
        if d.max()>12:vis.append(i)
        if pix>0:hot.append(i)
        if 20<=i<=34 or 70<=i<=84:strength.append(pix)
        if i in [27,77]:
            a.save(V/f'Edge{i}.png');b.save(V/f'Base{i}.png')
out+=['visible>12 '+str(vis),'near>35 '+str(hot),'min in 14px while swinging: '+str(min(strength))]
# One-variable demonstration. No tip sparkle. The left trail is one sample behind.
pair=Image.new('RGB',(1440,810))
for idx,previous in enumerate((True,False)):
    bg=Image.open(DEST/'Stage.png').crop((960,0,1920,1080)).convert('RGBA')
    bg.alpha_composite(blade(27,previous))
    place(bg,prop('Saber'),(292,144),(gx(27),gy(27)),angle(27),.5)
    pair.paste(bg.resize((720,810),Image.Resampling.LANCZOS),(720*idx,0))
pair.save(V/'错帧与同步.png')
(V/'Results.txt').write_text('\n'.join(out)+'\n',encoding='utf-8')
print(*out,sep='\n')

