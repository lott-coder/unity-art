"""Original station hardware, created at print scale. Source paths use a 720 unit turntable."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent))
import press as g
from press import *
import resvg_py
from io import BytesIO
rd.seed(979)
WH='#FFF6DF';DK='#070918';BG='#171A30';CYN='#20EEE4';LIM='#DCFF14';RED='#FF514B';HI='#686F98'
def body():
 doc(832,832)
 x=y=416
 el(INK,x,y,415);el('#414563',x,y,409);el(INK,x,y,404)
 el('#1c2040',x,y,398);el(INK,x,y,372)
 for i in range(0,360,45):
  arc(P,4,x,y,406,i+3,i+39);arc('#454c70',10,x,y,379,i+2,i+41)
  for j in range(15):
   a=radians(i+3*j);r=392-(6 if j%5==0 else 0)
   path(P if j%5==0 else '#697492',3 if j%5==0 else 2,x+392*cos(a),y+392*sin(a),x+(r-7)*cos(a),y+(r-7)*sin(a))
  a=radians(i);xx=x+402*cos(a);yy=y+402*sin(a)
  el(INK,xx,yy,7);el(C if i%90 else L,xx,yy,4)
 el('#364067',x,y,364);el(INK,x,y,358)
 for r in range(221,351,6):arc('#262B46',2,x,y,r,0,360)
 for a in (0,180):
  arc(C,11,x,y,370,a-26,a+25);arc(L,5,x,y,361,a+28,a+67)
  for r in range(240,351,5):
   arc('#414467',3,x,y,r,a-16,a-10);arc('#696886',3,x,y,r,a-8,a-6)
 for a in (90,270):
  arc(INK,65,x,y,377,a-17,a+17);arc(C,6,x,y,403,a-16,a+16)
  arc('#383F68',4,x,y,360,a-14,a+14)
 save('AirBase',2)
 doc(832,832)
 for k in (0,180):
  arc(L,17,x,y,383,k+12,k+56);arc(C,7,x,y,350,k+6,k+61)
  for j in range(10):arc(P,12,x,y,383,k+65+j*4,k+67+j*4)
  for j in range(5):arc(C,16,x,y,383,k+120+j*7,k+124+j*7)
  arc(P,5,x,y,331,k+78,k+133)
  a=radians(k+4);star(P,x+380*cos(a),y+380*sin(a),4,31,9)
 save('AirDial')
 doc(880,880)
 for i in range(36):
  a=10*i;arc(P if i%3==0 else C,7,440,440,427,a,a+5);arc(INK,3,440,440,434,a,a+5)
  if i%6==0:arc(L,12,440,440,412,a-3,a+7)
 save('AirBeam')
 doc(446,226)
 poly(INK,0,109,118,1,192,9,204,32,359,12,441,125,352,205,105,225)
 poly(P,9,109,120,9,188,16,202,40,356,20,432,123,346,197,108,216)
 poly(INK,24,109,127,21,184,24,199,46,351,31,420,127,345,190,111,205)
 poly(C,45,108,132,28,178,33,197,55,345,38,403,125,339,177,119,195)
 poly(INK,60,109,142,40,326,59,338,160,135,186)
 for i in range(3):
  x=79+i*49;poly([P,C,L][i],x,108,x+56,56-i*3,x+89,54-i*3,x+36,108,x+79,165,x+47,170)
 check(INK,306,66,15,6,4);save('AirWing')
 doc(750,398)
 poly(INK,1,14,614,0,747,128,689,372,102,395,5,322)
 poly(P,12,24,607,9,738,132,680,363,111,385,16,316)
 poly(INK,20,31,602,19,729,135,674,352,114,376,28,311)
 poly('#272D4F',33,48,603,27,720,136,668,339,118,363,40,302)
 spots('#4d4e77',53,72,16,16,16,15,.25)
 typeat(P,200,117,98,'SIDE  B');typeat(C,211,199,39,'R A D I O   /   9 7 . 9');check(L,66,255,23,2,8);bar(P,443,244,82,135);save('AirSleeve',3)
 doc(584,150)
 poly(INK,5,127,52,3,577,9,543,149,22,146)
 poly(P,17,122,58,11,565,18,538,139,28,136)
 poly(INK,27,118,67,20,556,25,530,130,33,126)
 check(L,70,46,17,3,4);typeat(C,301,80,55,'F M    9 7 . 9');check(P,465,73,13,2,4);save('AirBrand')
 doc(502,128)
 brush(INK,23,14,450,103,0,.05);brush(L,31,23,431,83,-.009,.05);check(INK,59,39,16,2,3);bar(INK,397,52,35,39);save('AirStrip')
 doc(314,150)
 poly(INK,1,75,111,0,284,21,314,98,210,133,134,149)
 poly(P,11,75,116,8,277,29,301,93,205,126,134,139)
 poly(INK,22,75,118,17,270,36,290,88,201,120,134,129)
 poly(L,31,74,127,28,125,55,274,44,275,80,126,93,135,117)
 check(INK,143,57,16,2,6); save('AirPoint')
 # Anchored shutter wedges and stabilizer tabs
 doc(600,230)
 poly(INK,4,211,89,85,309,3,511,71,596,204,523,219,383,148,179,149,86,225)
 poly(P,18,203,95,92,308,12,505,76,579,198,529,211,391,137,177,139,84,214)
 poly(INK,36,193,102,98,311,21,498,84,565,192,527,199,395,127,172,127,86,205)
 poly(C,60,169,118,101,224,61,195,91,333,42,256,99,160,117,84,183)
 poly(L,426,75,479,92,538,181,496,159);check(P,327,67,17,3,4);save('AirShield')
 doc(190,92);brush(C,15,19,155,53,-.04);star(INK,42,44,4,19,6);star(INK,88,44,4,19,6);star(INK,136,44,4,19,6);save('AirBeat')
 doc(360,80)
 poly(INK,0,0,358,3,338,75,28,80);poly(P,11,6,349,10,333,69,30,73);poly(INK,22,13,342,16,326,63,40,68)
 for i in range(14):rect(P if i%3 else L,51+i*17,26,59+i*17,52)
 save('AirRail')

def crest(name,fill,art):
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="1040" viewBox="0 0 520 520" stroke="{DK}" stroke-linejoin="round" stroke-width="13" fill="{fill}"><circle cx="260" cy="260" r="249" stroke="{WH}" stroke-width="8" fill="{DK}"/><circle cx="260" cy="260" r="230" stroke="{fill}" stroke-width="8" fill="{BG}"/><g stroke="{HI}" stroke-width="2">'
 for i in range(54):svg+=f'<path d="M260 53V182" transform="rotate({i*360/54} 260 260)"/>'
 svg+=f'</g><circle cx="260" cy="260" r="163" fill="{fill}" stroke-width="11"/><circle cx="260" cy="260" r="148" fill="{DK}" stroke="{WH}" stroke-width="3"/>'+art+f'<path fill="{WH}" stroke-width="6" d="M406 53l5 46 42 12-43 7-12 44-4-46-47-14 45-5Z M99 350l7 36 33 4-32 10-2 29-10-28-36-6 36-7Z"/></svg>'
 out=Image.open(BytesIO(resvg_py.svg_to_bytes(svg_string=svg))).convert('RGBA').resize((520,520),Image.Resampling.LANCZOS);out.save(artdir/('Air'+name+'.png'))
artdir=art
if __name__=='__main__':
 body()
 crest('Start',LIM,'<path d="M161 112L392 252 147 413 172 292 139 280Z"/><path fill="#fff6df" d="M257 119L457 249 270 388 272 334 371 252 252 176Z"/><path d="M118 294L293 231 198 335 213 275Z" fill="#070918" stroke="none"/>')
 crest('Keys',CYN,'<g transform="rotate(-12 260 260)"><path d="M94 237V147L166 129 186 115 247 119 286 99 332 114 342 146 388 129 426 156 422 237 394 278 380 334 340 362 265 366 240 336 155 331 159 282 122 276Z"/><path d="M170 135L172 231 201 242 247 220V124M253 223L293 237 341 219V146M341 220L384 239 418 218M272 352L259 303 354 256 312 194 222 226 211 264 252 273 294 246" fill="none"/><path fill="#fff6df" d="M136 323L363 345 327 409 147 390 121 361Z"/><path d="M171 346L196 383 206 343 247 386 258 348 296 392 311 358" fill="none"/></g>')
 crest('Off',RED,'<path d="M226 80L305 90 288 261 224 270Z"/><path d="M202 120Q43 186 115 345T405 350Q478 196 326 123L315 197Q423 284 310 347T204 194Z"/><path d="M88 393L383 159 411 192 111 427Z" fill="#fff6df"/>')
 crest('Rewind',LIM,'<path d="M57 279L257 107 246 194 442 97 420 389 243 321 241 402Z"/><path d="M226 181L124 267 218 322Z" fill="#fff6df"/><path d="M395 161L271 259 381 313Z" fill="#070918"/>')
 crest('Home',WH,'<path d="M222 423L263 147 323 417 276 396 240 430Z"/><path d="M229 292L293 321M233 344L299 282M157 137Q67 232 161 309M205 166Q140 223 207 265M358 137Q448 228 363 300M315 170Q380 218 319 274" fill="none" stroke="#20eee4" stroke-width="25"/><circle cx="260" cy="209" r="45" fill="#dcff14"/>')
 crest('Crate',LIM,'<path d="M92 171L317 80 400 323 161 409Z"/><path d="M162 129L421 173 383 399 138 347Z" fill="#fff6df"/><circle cx="283" cy="264" r="104" fill="#070918"/><circle cx="283" cy="264" r="67" fill="#20eee4"/><path d="M290 214L244 277H279L263 326 337 248H302L333 219Z" fill="#070918"/>')


