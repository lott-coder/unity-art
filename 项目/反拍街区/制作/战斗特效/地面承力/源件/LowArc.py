"""Original supplemental cels for the two standing O branches. Offline only.
100 drawing units / metre. Positive X follows the player. Body + 1.05m at (0,0).
"""
from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
old=here.parents[1]/'全城开麦/源件'
sys.path.insert(0,str(old))
import Live
from Live import K,I,P,C,B,W,A,H,F,PET,L,V,Y,clamp,Image,cos,sin,pi,ease,path,dots,spray,g,rect,oval,note,ball,arc,line,arrow

def row(col,other):
    z=path('M-315 -6L-189 -48L-218 -52L-66 -67L-84 -50L64 -59L47 -48L170 -59L135 -42L320 -51L252 -12L282 1L219 8L310 25L166 29L182 38L7 32L-73 49L-51 36L-281 43L-224 26L-311 32L-266 11Z',I,7)
    z+=path('M-303 26L-256 15L-210 19L-183 14L-116 19L-203 21L-229 27Z M-164 -45L-132 -47L-149 -52L-86 -52Z M93 -49L178 -52L147 -41Z M141 21L265 15L231 23L141 25Z',col)
    z+=path('M-292 -7L-163 -42L-210 -16L-196 -22Z M-183 39L-2 29L-144 44Z M184 -39L303 -46L271 -30L278 -37Z M165 28L232 27L241 32Z',other)
    return z

def meter(t,c,sub):
    z=''
    for j in range(7):
        h=5+27*sin(5*t+j*.81)**2
        z+=rect(j*10,-h/2,6,h,c)+rect(j*10,-h/2-6,6,3,W)
    return g(z,0,0,a=13,op=.7)+g(arrow(sub),58,1,.97,.87)
def runner(a,b):
    # Breakbeat kick climbs from the outer hip. The echo punches down the other rail.
    z=path('M-311 -13C-248 2 -196 -11 -136 -24L-161 -9L-94 -17L7 -4L-51 11L-29 7L-144 32L-102 17Q-229 47 -320 14L-266 15Z',b,5)
    z+=path('M-293 -3C-168 23 -126 -33 -14 -3Q-97 -3 -153 14L-125 5Q-241 34 -293 -3Z',a)
    z+=path('M-284 0Q-224 14 -162 0L-183 7Q-131 -6 -53 -6Q-192 24 -254 10Z M-151 29L-74 14L-103 25Z',W)
    z+=g(dots(10,4,K,6),-247,12,1,1,-7,.98)
    return z
def kick(t,u,v):
    k=u**1.1;q=1-ease(v);blur=.15+.85*k;fade=clamp((1-v)*1.65)
    z=g(row(P,C),143,0,.85+.14*k,.76,-2,.85*fade)
    z+=g(meter(t,P,C),-82,-13,1.05,1.12,-8,fade)
    z+=g(meter(t,C,P),395,-8,-1,1,-5,fade)
    for j,(d,a,b,y,deg) in enumerate([(1,P,'#74bb0a',6,-3),(-1,C,B,-18,3)]):
        x=154+(22 if j else -7)-d*(1-k)*151+d*(1-q)*57
        z+=g(runner(a,b),x,y,d*(.55+.92*k),(.65+.23*k)*(.38+.62*q),deg+(1-k)*d*6,blur*fade)
        for n in range(3):
            z+=g(path('M-33 -4L46 0L-29 5L-14 0Z',a if n!=1 else W,2),x-d*(304+n*38+v*39),y+(-1)**j*(31-34*n),d*(.87+.32*n),.82,-3*d,blur*fade)
        z+=g(spray(10,17+j,.45*k+.54*v,[a,W,b],169,.28,138,222,scale=1.1),x-301*d,y,d,1,deg,blur*fade)
        if u>=1:
            z+=g(path('M-263 -9L-390 -54L-326 -13L-429 -24L-362 0L-474 14L-290 12Z',a,5)+path('M-368 -37L-313 -19L-345 -22Z M-440 10L-331 1L-362 8Z',W)+g(dots(10,4,K,6),-367,-13,a=4),x,y-5,d*(1.09+.09*v),q,0,fade*.85)
    return z

def hammer(t,u,v):
    k=u**1.1;q=1-ease(v);pulse=.15+.85*k;fade=clamp((1-v)*1.55)
    z=g(row(C,P),127,-12,.65+.34*k,.81,2,.91*fade)
    # Behind the gloves a downward hook stops at chest level. Follow-through stays above the floor.
    hook=path('M-281 -77Q-141 -175 -28 -51L-35 -70L3 6L-89 -47L-60 -43Q-113 -98 -229 -78L-208 -93Z',C,6)
    hook+=path('M-262 -84Q-136 -158 -34 -48Q-145 -128 -262 -84Z M-135 -73L-94 -66L-103 -59L-61 -48Q-95 -73 -135 -73Z',P)
    hook+=path('M-233 -93Q-157 -139 -81 -85Q-150 -119 -233 -93Z',W)+g(dots(8,4,K,6),-168,-100,1,1,8)
    z+=g(hook,145-62*(1-k)+11*v,-16-48*(1-k)+8*v,.76+.24*k,.78*(.2+.8*q),12*(1-k),(.45+.55*k)*clamp(1-2.3*v))
    for j in [-1,1]:
        z+=g(meter(t,C if j<0 else P,P if j<0 else C),135+j*224,-3,-j*1.17,1.11,2*j,fade)
        burst=path('M29 -3L263 -79L218 -48L297 -58L203 -14L270 -17L138 8L286 58L164 42L185 50L28 8Z',P if j==1 else C,6)
        burst+=path('M74 -10L242 -53L188 -21L275 -48L231 -45L109 0L127 -8Z M86 8L159 19L143 29L243 51Z',C if j==1 else P)
        burst+=path('M105 -19L206 -45L157 -27L225 -40L119 -9L144 -21Z M155 29L216 43L182 41Z',W)
        burst+=g(dots(11,4,K,6),184,-48,1,1,-15)
        z+=g(burst,136+j*88*v,-13,j*(.44+.78*k+.14*v),(.27+.72*q)*pulse,0,pulse*fade)
        z+=g(spray(20,j+63,.48*k+.5*v,[W,P,C],307,.32,-58,53,scale=1.7),138,-14,j*1.12,1,0,fade*pulse)
    return z

def bat(t,u,v,final):
    k=u**1.1;q=1-ease(v);pulse=.12+.88*k;fade=clamp((1-v)*1.65)
    a,b=(F,H) if final else (H,F)
    z=g(row(a,b),113,-14,.75+.25*k,.88,-1,.87*fade)
    # A single sweep, read from grip to barrel. Ink lags behind the brighter leading lip.
    tip=124 if not final else 151
    x=tip-155*(1-k)+110*(1-q)
    stroke=path('M-367 -38Q-263 48 -122 9L-168 31L-28 -19L-59 -18L23 -14L-4 4Q-181 79 -306 19L-277 21L-337 -7L-293 2Z',b,6)
    stroke+=path('M-359 -29C-284 29 -177 42 7 -11Q-133 56 -232 36L-214 43Q-293 32 -359 -29Z',a)
    stroke+=path('M-320 -2Q-223 49 -90 13Q-208 64 -320 -2Z M-326 -23L-282 -5L-298 -6Z',W)
    stroke+=g(dots(10,4,K,6),-304,15,1.03,.83,13)
    z+=g(stroke,x,-19-21*(1-k)+6*v,.82+.22*k,.51+.37*q,(-3 if final else 5)+15*(1-k),fade*(.27+.73*pulse))
    z+=g(note(a,True),-147-30*v,-37,1.13*fade,1.13*fade,-13+17*v,.9)
    z+=g(line('M-219 -25Q-80 -107 60 -62',b,5),37,-6,1,.73,2,pulse*fade)
    z+=g(line('M-219 -25Q-80 -107 60 -62',W,2),37,-6,1,.73,2,pulse*fade)
    wheel=ball(b,V)+arc(0,0,35,-103,138,W,3)+arc(0,0,39,-145,139,a,6)
    z+=g(wheel,245+156*k+77*v,-13-15*k-19*v,(.79 if not final else 1.05)*fade,None,-63+245*t,.95)
    streak=path('M-35 1L198 -39L133 -17L256 -23L113 3L137 10L66 12L195 34L49 21L102 34L-8 13Z',a,5)
    streak+=path('M15 2L152 -25L108 -15L188 -16L75 4L160 28L40 10Z',b)+path('M81 1L139 -13L103 -11L148 -14Z M171 -6L225 -9L185 -12Z',W)+g(dots(8,4,K,5),116,-16,a=-7)
    z+=g(streak,x+4,-22+3*v,(1.48 if final else 1.21)*(.55+.5*k),(.52+.75*q)*pulse,(-5 if final else 1),pulse*fade)
    if final:
        z+=g(path('M97 -32L265 -93L170 -40L314 -72L229 -37L234 -46Z M65 10L221 33L151 31L243 54L174 48L217 61Z',H,5)+path('M169 -53L228 -76L206 -63Z M111 23L168 40L143 35Z',W),x,-13,1,q,0,pulse*fade)
        z+=g(spray(30,28,k*.48+v*.51,[W,PET,F,Y],325,.26,-65,52,scale=1.76),x,-19,1,1,0,pulse*fade)
    else:
        z+=g(spray(13,45,k*.48+v*.51,[W,PET,H],262,.24,-45,48,scale=1.43),x,-16,1,1,0,pulse*fade)
    return z

def ink(n,key):
    mio=key.startswith('Mio')
    if n<18:return Live.superbed(n/60,key[:-6])
    final=n>=38
    a,b,c=(38,44,60) if final else (18,24,38)
    u=clamp((n-a)/(b-a));v=clamp((n-b)/(c-b))
    art=bat(n/60,u,v,final) if mio else (hammer if final else kick)(n/60,u,v)
    return g(art,22,0,.78,1,op=(.12+.87*u)*(.96 if final else .91))

def main():
    dest=Path(sys.argv[1]); items=[]
    # Use the shared offline press and untouched original opening. Never write to the source of another set.
    Live.here=here
    for oldrow in json.loads((old/'Cels.json').read_text())['items']:
        if oldrow['key'] not in ('BeatSuper','MioSuper'):continue
        key=oldrow['key']+'Ground';lengths=oldrow['steps']
        starts=[sum(lengths[:j]) for j in range(len(lengths))]
        assert starts[6]==18 and starts[8]==24 and starts[12]==38 and starts[14]==44 and sum(lengths)==60
        def cel(t,k):return ink(starts[round(t*(len(starts)-1))],k)
        art=''.join(ink(n,key) for n in starts)
        import resvg_py,io,math
        svg='<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="800" viewBox="-800 -400 1600 800">'+art+'</svg>'
        a,b,c,d=Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg,skip_system_fonts=True))).getbbox()
        assert min(a,b,1600-c,800-d)>5
        l,r,up,down=[math.ceil(.46*i)+5 for i in [800-a,c-800,400-b,d-400]]
        bounds=((l+r)/.46,(up+down)/.46,l/(l+r),up/(up+down))
        row=Live.render(key,lengths,cel,46,True,-14,bounds,dest)
        items.append(row)
        print(row)
    (here/'Cels.json').write_text(json.dumps(dict(items=items),indent=1),encoding='utf8')
if __name__=='__main__':main()
