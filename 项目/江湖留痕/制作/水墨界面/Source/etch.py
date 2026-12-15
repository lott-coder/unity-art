"""Original vector drawings, dry pigment textures and animation plates. Only exported PNGs ship."""
from pathlib import Path
import sys,math,io
import resvg_py
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
out=Path(sys.argv[1])
here=Path(__file__).resolve().parent
svgdir=here/'Vector'
svgdir.mkdir(exist_ok=True)
rng=np.random.default_rng(26341)
gold='#edbc72'; milk='#fff1cb'; blue='#86d4cb'; deep='#13292b'; red='#ce5235'
def path(d,c=milk):
    return f'<path fill="{c}" fill-rule="evenodd" d="{d}"/>'
def line(d,c=gold,w=2):
    return f'<path stroke-linecap="round" stroke-linejoin="round" fill="none" stroke="{c}" stroke-width="{w}" d="{d}"/>'
def dot(x,y,r,c=milk):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def vector(n,b,w=100,h=100,scale=1.92,write=True):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{round(w*scale)}" height="{round(h*scale)}">{b}</svg>'
    (svgdir/(n+'.svg')).write_text(svg,encoding='utf8')
    t=resvg_py.svg_to_bytes(svg_string=svg,skip_system_fonts=True)
    if write: (out/(n+'.png')).write_bytes(t)
    return Image.open(io.BytesIO(t)).convert('RGBA')
vector('Sword',path('M30 63L76 12L95 4L87 24L37 70Z')+path('M34 67L88 12L37 70Z','#94c0b5')+path('M14 53Q32 57 47 85L38 82L30 73L16 88L11 83L25 68L17 61ZM5 85L14 93L7 96L3 91Z',gold)+line('M11 90Q3 76 9 65T5 45','#f78250',3))
vector('Saber',path('M28 58Q61 41 91 6Q88 46 41 74L34 64Z')+path('M42 69Q75 50 90 16Q78 55 42 74Z',gold)+path('M23 52L46 78L45 85L31 74L13 89L5 81L23 67L15 51Z',gold)+dot(9,87,7,gold)+dot(9,87,3,deep)+path('M52 38L73 15L69 25Z','#f78250'))
vector('Dagger',path('M35 54L44 34L83 15L70 49L47 65L46 54ZM72 26L48 47L51 48Z')+path('M22 33Q28 50 45 57L59 70L66 69Q58 80 39 66L22 82L15 76L30 59Q16 43 22 33Z',gold)+dot(16,83,10,gold)+dot(16,83,5,deep)+line('M29 70L23 65M34 65L28 60',deep,2))
vector('Spear',path('M5 92L65 33L68 37L9 96Z',gold)+path('M58 36L62 22L96 3L77 38L63 41ZM66 34L86 13L70 35Z')+path('M60 38Q41 28 27 40Q15 46 6 44Q15 51 32 46Q43 41 54 43Q30 43 19 60Q32 52 47 50Q55 48 60 38Z','#ff8857')+line('M59 34L67 43M53 39L61 48',gold,4))
vector('Ultimate',path('M90 60C90 38 57 8 29 38Q49 2 84 24L76 15L92 23Q69 -2 36 12C12 20 2 44 11 63Q9 46 19 40Q7 72 38 86Q22 70 29 54Q27 71 47 76Q38 65 38 55Q36 38 55 38Q82 44 67 65Q80 58 77 43Q88 57 66 77Q91 68 89 44Z',gold)+path('M13 65Q33 99 78 76Q65 94 41 91ZM51 31L56 47L70 52L55 56L49 69L46 56L34 52L46 47Z')+dot(87,73,3)+dot(12,22,2))
vector('Fly',path('M6 45Q33 54 47 31Q63 10 96 7Q81 12 76 25L55 36L71 33Q67 47 44 51L55 54Q37 69 6 45ZM10 68Q41 68 57 59Q44 76 10 68Z')+path('M6 82Q57 83 86 39Q67 84 6 82ZM58 84Q81 73 92 54Q88 76 58 84Z',blue)+dot(12,33,3,gold))
vector('Moon',path('M69 11A41 41 0 1 0 90 66Q67 83 41 60Q21 28 69 11Z')+path('M68 21L72 36L86 40L72 44L68 58L64 44L50 40L64 36Z',gold)+dot(84,20,3))
vector('Sun',dot(50,50,26,gold)+''.join(f'<g transform="rotate({a} 50 50)">'+path('M46 18L50 2L54 18Z')+'</g>' for a in range(0,360,45)))
lamp=path('M50 2V14M31 15H69V23H31ZM29 69H71L67 77H33ZM45 80H55L58 97L49 92L42 98Z',gold)+line('M50 2V14M50 76V84',gold,3)+path('M32 26Q9 48 32 66H68Q91 48 68 26Z','#fa703c')+path('M42 26Q31 48 42 66H58Q69 48 58 26Z',milk)+line('M31 28Q22 47 31 63M69 28Q78 47 69 63',gold,2)
vector('Lantern',lamp)
vector('Gather',path('M16 78Q50 42 84 78L88 89H12ZM20 55Q50 62 80 55Q55 74 20 55ZM5 46L50 9L95 46Q60 54 5 46Z')+path('M16 49Q60 65 91 44Q70 48 16 49ZM52 67L95 57Q73 74 52 67Z',gold)+line('M50 3V18M18 37L44 21',gold,3))
vector('Pin',path('M50 3Q110 38 50 97Q-10 38 50 3ZM50 25A14 14 0 1 0 50.1 25Z',gold))
vector('Compass',line('M5 50L50 5L95 50L50 95Z',gold,3)+path('M78 19L58 58L21 78L42 41ZM48 46L28 72L54 54Z'))
seal=path('M6 3L51 2L52 91L4 93L2 23Z','#b52c21')+line('M8 7L47 6L47 86L9 88Z','#ffcd97',1.3)
seal+=line('M11 23H22M16 14V42M16 24L11 35M18 25L22 31M24 15H43M30 16V28Q30 33 27 34M37 16V30H42M24 22H42V40H24ZM13 54L14 64M18 50V65Q18 72 12 80M22 56L19 63M19 70L24 78M25 53H43M34 54V79H29',milk,2.4)
vector('Seal',seal,55,96,4)
vector('Key',line('M6 1H66L71 6V34L66 39H6L1 34V6Z',gold,1.6)+path('M4 32H68L64 36H8Z','#97724e'),72,40,2)
vector('Frame',line('M18 6H222M234 18V222M222 234H18M6 222V18',gold,1.3)+''.join(f'<g transform="rotate({a} 120 120)">'+line('M1 44V18H12L18 12V1H44M7 32L32 7',gold,1.7)+path('M3 3H13L3 13ZM15 21L21 15L24 24Z',gold)+'</g>' for a in (0,90,180,270)),240,240,2)
vector('Rule',path('M0 8L173 6L188 8L173 10ZM400 8L227 6L212 8L227 10ZM188 8L200 0L212 8L200 16ZM194 8L200 12L206 8L200 4Z',gold),400,16,2)
vector('Wave',path('M0 25Q50 0 119 24T262 22T400 18Q361 4 285 23T117 27T0 25ZM37 34Q80 19 121 35T241 32Q188 54 119 39T37 34ZM172 14Q200 5 236 14Q192 3 172 14Z',gold)+dot(204,7,5),400,48,2)
vector('Drop',path('M32 0Q32 24 48 45C77 94 2 94 10 51Q14 37 32 0Z','#091619'),64,90,2)
vector('Disc',dot(50,50,49,'#07191d'))
vector('Ring',line('M92 59A43 43 0 1 1 92 40M12 75Q45 108 83 79',gold,2.5)+path('M92 39L99 51L92 60L86 51Z',gold))
vector('Needle',path('M3 5L50 45L97 5L50 87Z',gold))
vector('Mark',path('M50 3L98 50L50 98L2 50ZM50 16L16 50L50 84L84 50ZM50 28L72 50L50 72L28 50Z',gold))
def noise(shape,sig):
    a=gaussian_filter(rng.normal(size=shape),sig,mode='reflect')
    return a/max(.00001,a.std())
def color(c):return np.array([int(c[i:i+2],16) for i in (1,3,5)])
def write(n,rgb,a,extra=None):
    im=Image.fromarray(np.uint8(np.clip(np.dstack((rgb,a*255)),0,255)))
    if extra:im.alpha_composite(extra)
    im.save(out/(n+'.png'))
def grid(w,h):
    y,x=np.indices((h,w))
    return x,y,(h,w)
x,y,s=grid(640,640)
for n,c in [('Paper','#ebdfc2'),('Lacquer','#0e2228')]:
    grain=noise(s,0)*3+noise(s,(0.4,5))*1.5+noise(s,7)*1.6+noise(s,35)*2.3
    dist=np.minimum.reduce([x,y,639-x,639-y])+noise(s,4)*1.5+noise(s,0)*.8
    stain=np.exp(-np.maximum(0,dist)/21)*24
    write(n,color(c)+(grain-stain*(1 if n=='Paper' else -.38))[:,:,None],np.clip(dist-6,0,1))
for n,c in [('Shade','#06181e'),('Wash','#0d2227'),('Cinnabar','#a43b2c'),('Jade','#326263')]:
    x,y,s=grid(720,192)
    d=np.maximum(abs((x-360)/356)**4,abs((y-96)/94)**3)
    br=noise(s,(.5,18))*.06+noise(s,(3,55))*.08+noise(s,(.5,3))*.03
    a=np.clip((1-d+br)*3,0,1)
    if n=='Shade':a*=np.clip(1.48-d*1.58,0,1)
    if n!='Shade':
        a*=np.clip((1.02-abs((x-360)/360)**4+noise(s,(1,20))*.1)*3,0,1)
    grain=noise(s,(.6,17))*3+noise(s,0)*3+noise(s,6)*3+noise(s,21)*3
    write(n,color(c)+grain[:,:,None],a)
x,y,s=grid(640,48)
for n,c in [('Blood','#e25540'),('Qi','#edaf4c'),('Well','#415256')]:
    br=noise(s,(.5,12)); d=np.abs((y-24)/22)+br*.06
    grain=br*4+noise(s,0)*4+noise(s,(4,23))*5+12-24*(y/48)+25*np.exp(-((y-8)/3)**2)
    write(n,color(c)+grain[:,:,None],np.clip((1-d)*4,0,1)*np.clip((639-x+br*4-3)*.23,0,1))
x,y,s=grid(760,152)
br=noise(s,(.55,36));cloud=noise(s,(8,21));fib=noise(s,0)
d=np.maximum(abs((x-382)/363)**3+.09*br,abs((y-76)/68)**2+.06*cloud+.04*br)
for n,c,opacity in [('Rest','#143338',.56),('Hover','#215c5b',.96),('Focus','#9b3422',1),('Down','#782c23',1),('Locked','#112027',.94)]:
    extra=line('M32 70H327L335 72L344 70',gold if n!='Locked' else '#726e5e',1.25)
    if n=='Focus' or n=='Down':
        extra+='<g transform="translate(13 9) scale(.56)">'+lamp+'</g>'+path('M323 38L336 28L331 38L336 48Z',gold)
        extra+=path('M47 7L179 4L337 7L193 6Z',gold)
        if n=='Down':extra+=line('M57 13H320M57 63H320',milk,2)
    elif n=='Hover':extra+=path('M29 20L48 38L29 56L34 38ZM342 20L324 38L342 56L337 38Z',gold)
    elif n=='Locked':extra+=line('M34 32V27A7 7 0 1 1 48 27V32M30 33H52V50H30Z','#bfb8a6',2)+dot(41,41,2,'#bfb8a6')
    mask=vector(n,extra,380,76,2,False)
    write(n,color(c)+(br*3+cloud*4+fib*3)[:,:,None],opacity*np.clip((1-d)*3.5,0,1),mask)
x,y,s=grid(384,384)
write('Glow',np.full((*s,3),[255,161,52]),np.maximum(0,1-np.hypot(x-192,y-192)/192)**3)
# Branching capillary edges tied to the spreading stain, one final plate, no loop
x,y,s=grid(1000,320)
r=np.hypot((x-500)/425,(y-160)/128)
p=noise(s,14)*.071+noise(s,3)*.026+noise(s,.5)*.014
rr=r*(1+p)
ink=np.clip((1.08-rr)*5,0,1)*np.clip((1.28-rr)*4,0,1)
drops=np.zeros(s)
for i in range(125):
    cx=rng.integers(13,985);cy=rng.integers(15,305);ra=rng.uniform(1,10)**1.1
    drops=np.maximum(drops,np.clip(ra-np.hypot(x-cx,y-cy),0,1))
grain=noise(s,5)*2.5+noise(s,22)*2.5+noise(s,0)*2
write('Bloom',color('#091a1e')+grain[:,:,None],np.maximum(ink,drops*.92))
write('Bleed',color('#1b3537')+(grain+p*70)[:,:,None],np.maximum(np.clip((1.13-rr)*4,0,1)*.67,drops*.6))
# Split lantern reflection. Its luminance will pulse independently.
b=''
for j in range(78):
    py=rng.uniform(2,248); px=rng.normal(89,10+py*.065); length=rng.uniform(2,17)*(1+py/210)
    b+=path(f'M{px-length} {py}l{length} -1.9l{length} 1.7l{-length} 1.5Z',rng.choice([milk,gold,'#ff9f45']))
vector('Ripples',b,180,250,2)

