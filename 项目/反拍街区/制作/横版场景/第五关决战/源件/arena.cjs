// BACKBEAT · 全城开麦 · 分线第五关. Editable artwork units = 1/108 world. Run offline with Node + sharp.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp')
const src=__dirname,out=path.join(src,'../预览'),plates=path.join(src,'分层'),renders=path.join(src,'烘焙')
for(const dir of [out,plates,renders])fs.mkdirSync(dir,{recursive:true})
let seq=100;
const rand=()=>((seq=Math.imul(1664525,seq)+1013904223>>>0)/4294967296),R=(a,b)=>Math.round(a+rand()*(b-a)),pick=a=>a[R(0,a.length-1)],loop=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
const K='#090918',B='#111026',H='#191734',V='#37305c',A='#ef9962',P='#db75b6',ice='#88a1df',gold='#ffce83',lilac='#ac83e1',teal='#638fb4',none='none'
function paint(c,s,w,o){return ' fill="'+c+'"'+(w?' stroke="'+s+'" stroke-linejoin="round" stroke-width="'+w+'"':'')+(o===1?'':' opacity="'+o+'"')}
const p=(d,c=K,s=K,w=0,o=1)=>'<path d="'+d+'"'+paint(c,s,w,o)+'/>',
l=(d,s=K,w=4,o=1)=>p(d,none,s,w,o),
b=(x,y,a,h,c=K,s=K,w=0,o=1,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+a+'" height="'+h+'" rx="'+r+'"'+paint(c,s,w,o)+'/>',
e=(x,y,r,t,c=K,s=K,w=0,o=1)=>'<ellipse cx="'+x+'" cy="'+y+'" rx="'+r+'" ry="'+t+'"'+paint(c,s,w,o)+'/>',
g=(tr,a,o=1)=>'<g transform="'+tr+'" opacity="'+o+'">'+a+'</g>',
at=(x,y,a,s=1,r=0,o=1)=>g('translate('+x+' '+y+') rotate('+r+') scale('+s+')',a,o),
grp=(id,a)=>'<g id="'+id+'">'+a+'</g>',
txt=(x,y,str,n,c=ice,anchor='middle',spacing=1,f='Impact')=>'<text x="'+x+'" y="'+y+'" fill="'+c+'" font-family="'+f+'" font-size="'+n+'" text-anchor="'+anchor+'" letter-spacing="'+spacing+'">'+str+'</text>',
grad=(id,colors,a='linear',vert=true)=>'<'+a+'Gradient id="'+id+'" '+(a=='linear'&&vert?'x2="0%" y2="100%"':'')+'>'+colors.map((c,i)=>'<stop stop-color="'+(Array.isArray(c)?c[0]:c)+'" stop-opacity="'+(Array.isArray(c)?c[1]:1)+'" offset="'+(i/(colors.length-1)).toFixed(3)+'"/>').join('')+'</'+a+'Gradient>',
url=n=>'url(#'+n+')',dot=(name,c,n,r)=>'<pattern id="'+name+'" patternUnits="userSpaceOnUse" width="'+n+'" height="'+n+'">'+e(n*.26,n*.26,r,r,c)+e(n*.76,n*.76,r,r,c)+'</pattern>'
const glow=(x,y,r,t,col='Amber',o=1)=>e(x,y,r,t,url(col),K,0,o)
function definitions(colors){return grad('Sky',colors)+grad('Block',['#2b234b','#3e315d','#27224a'])+grad('Mist',[['#282052',0],['#7461a4',.3]])+grad('Ink',[[K,0],[K,.55]])+grad('Pool',[['#8972d5',.18],['#8972d5',0]])+grad('Deck',['#18162e','#2b2847','#363250','#242042','#14122c'])+grad('Steel',['#514361','#30284b','#171530','#232242'])+grad('Nickel',['#736084','#2c284d','#100d27','#352c51'],'linear',false)+grad('Disc',['#493763','#1a1735','#322753','#15132a'],'linear',false)+grad('Honey',['#f5bd80','#ae6a85','#392453'])+grad('Night',['#534474','#332c5a','#191934'])+grad('Blue',['#8babe9','#7971b0','#342850'])+grad('Moon',['#ffefbe','#f4b780','#d8778e'])+
[['Amber','#ff9741'],['Rose','#fd489f'],['Lav','#a761ff'],['Cold','#68b7ff'],['Coal','#050419']].map(([k,c])=>grad(k,[[c,.86],[c,.35],[c,.11],[c,0]],'radial')).join('')+
dot('dots',K,9,1.65)+dot('paper','#fdc3a7',8,1.45)+dot('big',K,15,3.35)+dot('wash','#ab95f9',10,2)+
'<pattern id="mesh" width="34" height="54" patternUnits="userSpaceOnUse">'+l('M0 0L34 54 M34 0L0 54',K,3)+'</pattern>'}
function seal(on=false,col=A){
 let wave=loop(7,i=>{let h=[5,14,9,25,12,19,6][i];return b(-30+i*9,-h,6,h*2,col)})
 return e(0,0,49,49,K,K,5)+e(0,0,43,43,none,col,5)+wave+(!on?l('M-34 36L34 -36',K,19)+l('M-34 36L34 -36',col,10):'')
}
function record(x,y,r,lab=A){
 return at(x,y,e(0,0,99,99,url('Disc'),K,7)+loop(9,i=>e(0,0,46+i*6,46+i*6,none,K,1.6,.58))+p('M-88 -32A94 94 0 0 1 -49 -80L0 0 82 46A94 94 0 0 1 61 72Z',ice,K,0,.19)+p('M-82 -46L-72 -61 76 56 70 63Z',ice,K,0,.19)+e(0,0,39,39,lab,K,6)+e(0,0,8,8,K)+l('M-26 3Q-19 31 10 26',K,3),r/100)
}
function cable(x1,y1,x2,y2,drop,width=4,c=K){
 let d='M'+x1+' '+y1+'Q'+Math.round((x1+x2)/2)+' '+Math.round((y1+y2)/2+drop*2)+' '+x2+' '+y2
 return l(d,c,width)
}
function beam(x,y,w,h,accent=V){
 return b(x,y,w,h,B,K,7)+b(x+3,y,w-5,6,accent)+b(x+6,y+14,w-12,h-20,H)+loop(~~(w/65),i=>e(x+25+i*65,y+h*.57,5,5,K,accent,2))
}
function fence(x,y,w,h=128){
 return b(x,y,w,h,url('mesh'),K,5,.75)+b(x-4,y-4,w+8,9,H,K,3)+loop(Math.floor(w/130)+1,i=>b(x+i*130,y-10,9,h+11,H,K,3))
}
function lightbar(x,y,a,c=A,w=171){
 return at(x,y,b(-10,-10,w+20,26,H,K,6)+b(0,-1,w,7,c)+glow(w/2,5,w*1.12,40,c==ice?'Cold':'Amber',.46)+l('M18 -3V9M'+(w-15)+' -3v12',K,4),1,a)
}
function truss(x,y,w,h=93,shade=V){
 let count=Math.ceil(w/131)
 return at(x,y,b(0,0,w,h,H,K,9)+loop(count,j=>at(w*j/count,0,l('M0 0L'+(w/count)+' '+h+'M0 '+h+'L'+(w/count)+' 0',shade,8)+b(-3,0,8,h,K)))+b(-6,-7,w+12,15,B,K,4)+b(-6,h-5,w+12,16,B,K,5))
}


const pi=Math.PI,T=pi*2,sin=Math.sin,cos=Math.cos
const xml=(frame,picture,scale=1)=>{let [x,y,w,h]=frame;return '<svg xmlns="http://www.w3.org/2000/svg" width="'+Math.round(w*scale)+'" height="'+Math.round(h*scale)+'" viewBox="'+frame.join(' ')+'" preserveAspectRatio="none"><defs>'+definitions(pal.sky)+
grad('Track',[pal.mid,'#14152a','#22233b',pal.mid])+grad('Roll',['#18233e','#275068','#397d8d','#568c99'])+grad('Mirror',['#b48ddd','#60558d','#2f2c59','#8476be'])+grad('Foil',['#50376d','#9260a9','#5563a1','#2f2554'],'linear',false)+grad('Copper',['#b67862','#724a57','#442d45','#754558'])+
grad('Floor',['#131126','#2b284b','#343054','#282541','#15152d'])+
grad('KeyLight',[[C,.89],[C,.44],[C,.13],[C,0]],'radial')+grad('PoolB',[[D,.89],[D,.39],[D,.13],[D,0]],'radial')+
grad('Tide',['#39365d','#214264','#1a1e43','#100e22'])+
grad('Beam',[[C,.34],[C,0]])+grad('MistB',[[D,.25],[D,.03]])+grad('Fade',[[K,0],[K,.2],[K,.65]])+
dot('hatch',K,7,1.7)+dot('print',C,9,1.3)+
'</defs>'+picture+'</svg>'}
const cue=(key,x,y,s=1)=>{live.push({key,x,y,s});return ''}
const flip=(x,y,s,f,a)=>g('translate('+x+' '+y+') scale('+s*f+' '+s+')',a)
const flat=(x,y,s,u,a)=>g('translate('+x+' '+y+') scale('+s+' '+u+')',a)
const poly=(pts,fill,stroke=K,width=0,opacity=1)=>p('M'+pts.map(pt=>pt.join(' ')).join('L')+'Z',fill,stroke,width,opacity)
const circ=(x,y,r,c=K,line=K,sw=0,a=1)=>e(x,y,r,r,c,line,sw,a)
const ring=(x,y,r,c=C,w=6,a=1)=>circ(x,y,r,none,c,w,a)
const bolt=(x,y,r=6,col=V)=>circ(x,y,r,col,K,3)+b(x-r/2,y-1,r,2,K)
const glowC=(x,y,w,h=w,alpha=.55)=>glow(x,y,w,h,'KeyLight',alpha)
const glowD=(x,y,w,h=w,alpha=.55)=>glow(x,y,w,h,'PoolB',alpha)
const light=(x,y,r,c=C)=>glow(x,y,r*8,r*6,c===C?'KeyLight':'PoolB',.58)+circ(x,y,r,c)+circ(x-1,y-1,r*.48,'#ffdec4')
const sparkle=(x,y,s,c=C)=>at(x,y,p('M0 -32L4 -5 16 -1 4 4 0 32 -3 5 -15 0 -4 -4Z',c),s,9)
const feather=(x,y,n,dx,dy,c)=>at(x,y,loop(n,k=>p('M'+R(-dx,dx)+' '+R(-dy,dy)+'l'+R(8,44)+' -6 -10 6 -20 3Z',c,K,0,.23+rand()*.32)))
const sweep=(d,w,c=pal.mid)=>l(d,K,w+13)+l(d,c,w)+l(d,B,Math.max(2,w-12))
const stenc=(x,y,n,size,col=C,r=0)=>at(x,y,g('skewX(-10)',txt(0,size*.38,n,size,col,'middle',2)),1,r)
const sealTag=(x,y,s)=>at(x,y,seal(on,C),s,-8)
const hazard=(x,y,n,h=22,col=C)=>at(x,y,loop(n,k=>p('M'+k*h*1.6+' 0h'+h*.82+'l'+(-h*.58)+' '+h+'h-'+h*.82+'Z',col)))
function chain(x,y,n,rot,s,col='#866777'){
 return at(x,y,loop(n,i=>at(0,i*40,b(i%2?-7:-19,-29,i%2?14:38,59,none,K,18,1,15)+b(i%2?-7:-19,-29,i%2?14:38,59,none,col,8,1,15)+l('M-7 -26Q-16 -26 -16 -12',ice,2,.58))),s,rot)
}

let pal,C,D,live=[],on=false
const names=['Sluice','Spire']
const trial=process.argv.includes('trial')
const sets=[
 ['#7ec8c6','#ed9d67','#30485f','#101530','#172248','#344f78','#7ca3a8','#1c364b'],
 ['#d697ed','#8ad2e8','#66477e','#161032','#33215d','#815797','#e699a1','#775a99']
]
const init=i=>{[C,D]=sets[i];pal={mid:sets[i][2],sky:sets[i].slice(3)};live=[];seq=48221+i}
const frame=()=>[
 {name:'Sky',ppu:108,sort:-200,follow:.6,box:[-552,-252,3024,792]},
 {name:'Streetwall',ppu:108,sort:-190,follow:.1,box:[-552,-252,3024,792]},
 {name:'Ground',ppu:108,sort:-170,follow:0,box:[-552,504,3024,496]},
 {name:'Rim',ppu:108,sort:-160,follow:-.1,box:[-552,864,3024,468]}]
const opacity=(a,v)=>g('translate(0 0)',a,v)
const twin=(f,x=960,y=0)=>flip(x,y,1,1,f(1))+flip(x,y,1,-1,f(-1))
const terrace=(h)=>b(-575,515,3120,36,B,K,6)+b(-584,515,3174,6,h)+b(-583,532,3122,10,V)+b(-608,346,3170,188,url('Fade'))+b(-583,547,3122,5,C,K,0,.4)
function facetedCloud(x,y,w,h,c,d,alpha=1){
 let pts=[[-199,31],[-161,14],[-88,10],[-40,-14],[-12,-16],[24,-43],[31,-39],[53,-54],[98,-50],[144,-8],[187,4],[244,25],[176,31]]
 return flat(x,y,w/460,h/100,opacity(poly(pts,c)+p('M-199 31L-85 8 -74 14 -45 -15 -15 -21 -12 -16 21 -46 35 -45 55 -60 100 -54 153 -7 208 14 117 0 84 -36 35 -23 4 -5 -17 -7 -60 24Z',d)+p('M-199 31L-40 29 28 18 127 12 244 25 168 34 7 26Z',V,K,0,.44)+p('M-138 46L-33 40 41 42 -16 50Z M27 55L128 43 224 39 119 52Z',c),alpha))
}
function distant(i){
 let a=b(-624,-300,3281,902,url('Sky'))
 a+=loop(126,k=>circ(R(-469,2435),R(-189,322),R(1,3),pick([C,D,ice]),K,0,rand()*.57))
 let x=i?1235:824,y=i?144:59,r=i?138:91
 a+=glowD(x,y,r*3.6,r*2.8,.36)+circ(x,y,r,url('Moon'),K,0,.83)+loop(10,k=>b(x-r,y+10*k,2*r,1+k*.33,H,K,0,.41))
 a+=loop(25,k=>at(R(-543,2455),R(-106,345),p('M-160 17L-70 -2 77 -7 41 -1 142 2 -91 10Z',pick([ice,C,D]),K,0,rand()*.26),R(20,175)*.01,-5))
 if(i)a+=loop(15,k=>facetedCloud(-630+213*k,R(211,339),R(239,719),R(81,189),'#b27fae','#e8a2ad',.5))
 else a+=loop(3,k=>at(k*1565-420,0,p('M-537 482L-220 163 -181 195 34 92 171 216 292 164 541 296 660 205 1103 478Z','#203652')+p('M-218 166L-197 314 46 92 -174 198Z M660 205L842 380 610 224Z','#41647b')))
 for(let a0=0;a0<2;a0++)for(let x=-616;x<2564;){
  let w=R(46,121),h=R(89,217),z=546-h-a0*21,col=pick([H,'#312d55','#3b3a66','#1f213f'])
  a+=b(x,z,w,h+91,col)+b(x+14,z-R(4,16),w*.47,24,col)+b(x+4,z+3,w*.21,h,K,K,0,.33)
  for(let u=13;u<w-9;u+=15)for(let v=14;v<126;v+=20)if(rand()>.61)a+=b(x+u,z+v,8,R(3,9),pick([C,D,ice]),K,0,rand()*.47)
  if(rand()>.67)a+=b(x+w*.42,z-58,5,63,col)+light(x+w*.42,z-57,2.4,D)
  x+=w+R(2,11)
 }
 if(i){
  for(let [pos,s] of [[132,.79],[553,1.08],[1494,.78],[2027,1.2]]){
   a+=at(pos,414,p('M-42 131L-8 -165H9L51 131Z',none,H,9)+loop(8,k=>at(0,102-k*34,l('M-'+(42-k*4)+' 0h'+(84-k*8)+'l-'+(78-k*8)+' -32',H,4)))+b(-5,-245,10,113,H)+b(-2,-310,4,66,H)+light(0,-307,5,D)+b(-31,-196,64,44,pal.mid,K,7)+sealTag(0,-178,.44),s)
  }
  for(let k=0;k<13;k++)a+=facetedCloud(-610+254*k,R(376,475),R(329,611),R(113,253),'#514572','#957eb2',.87)
  a+=b(-608,476,3310,138,url('Fade'))
 }else{
  a+=b(-602,360,3362,198,url('Tide'))+loop(530,j=>b(R(-610,2470),R(357,526),R(5,52),R(1,4),pick([C,D,H]),K,0,.22))
  a+=loop(8,j=>at(-457+j*365,0,beam(-63,206,122,341)+b(-45,124,89,117,H,K,8)+hazard(-38,144,5,9,C)+light(0,116,6,D)))
 }
 return grp('OuterDistrict',a+b(-606,-266,3270,850,url('hatch'),K,0,.16))
}
function wheel(x,y,s,col){
 let a=ring(0,0,96,K,28)+ring(0,0,96,col,12)+loop(8,i=>at(0,0,b(-10,-84,20,68,col,K,7)+b(-14,-110,28,19,pal.mid,K,5),1,i*45))+bolt(0,0,27,col)
 return at(x,y,a,s,12)
}
function barrel(x,y,s,r){
 let side=p('M-129 -38H124L131 49 119 136Q1 184 -132 127Z',url('Copper'),K,12)
 side+=loop(8,i=>at(i*31-113,0,p('M0 -14L13 139 34 -15Z',none,B,7)+b(1,19,5,73,D,K,0,.66)))
 let head=circ(0,0,143,url('Copper'),K,12)+ring(0,0,122,H,15)+circ(0,0,106,'#b57661',K,8)+ring(0,0,99,'#db9f76',4)+circ(0,0,86,url('hatch'),H,2,.23)+loop(20,k=>at(0,0,bolt(0,-123,6,'#bf835e'),1,k*18))
 let mark=loop(3,k=>at(0,0,p('M-11 -14Q-66 -63 -3 -76Q49 -76 64 -20Q39 -48 7 -27L21 -17 14 7Z','#44283a'),1,120*k))+circ(0,0,19,'#62435a',K,4)
 return at(x,y,side+flat(0,-7,1,.79,head+mark),s,r)
}
function koi(x,y,s){
 let pic=p('M-107 21Q-88 -67 18 -69L-5 -106Q33 -109 69 -58L123 -80 154 -38 110 14 116 59 73 48Q16 93 -29 95L-93 66Z','#395c78',K,10)
 pic+=p('M-106 23Q-65 -42 28 -45L96 -67 49 -23 -21 22 -10 57 -72 61Z',C,K,6)+p('M-82 7L-8 -17 -23 21 -52 31Z',D,K,7)+circ(-40,9,10,K)+p('M-83 47L-49 39 10 29 -23 68 -53 63Z',K)+l('M5 61L55 33Q-12 83 114 31',D,6)+l('M-105 29Q-164 15 -172 58T-104 108M-94 42Q-141 59 -114 79',C,6)
 return at(x,y,pic,s,9)
}
function sluice(){
 let a=b(-598,-30,3200,556,url('Track'))
 // Contained vertical currents between buttresses.
 for(let x of [-293,368,1552,2213]){
 a+=at(x,0,b(-261,46,522,471,B,K,10)+b(-248,100,496,390,url('Roll'))+loop(34,k=>{let u=k*15-246,v=R(102,190);return p('M'+u+' '+v+'l'+R(1,16)+' 0 '+R(-26,19)+' '+R(157,350)+' -8 60Z',pick([ice,C,'#457d96',B]),K,0,rand()*.45+.09)})+loop(12,k=>at(-194+k*35,164+5*sin(k*9),p('M-6 0L9 -2 28 67 20 58 18 98 7 73 8 125 -1 45 -11 53Z',C,K,0,.15),1,3*sin(k*8)))+b(-249,90,498,369,url('hatch'),K,0,.12)+l('M-229 185Q-108 163 -21 179T234 166',C,7,.6)+b(-252,44,501,81,B,K,9)+hazard(-224,86,14,19,'#9b684f')+glowC(0,319,257,210,.31))
 if(x>0&&x<1920)a+=cue(x<960?'Undertow':'UndertowB',x<960?405:1515,203,1)
 }
 // Outer lock braces, narrow grade scales and pressure pipes.
 a+=twin(f=>b(702,-169,194,729,url('Steel'),K,14)+b(724,-124,154,658,H,K,9)+b(798,98,14,355,pal.mid)+loop(12,k=>b(748,103+23*k,k%3===0?46:22,6,k%3===0?D:ice,K,0,.77))+b(822,-127,31,626,url('Nickel'),K,7)+loop(4,k=>b(809,-109+k*143,54,32,H,K,5))+b(634,384,299,201,pal.mid,K,12)+p('M684 384L716 134H736L742 384Z',url('Steel'),K,8)+wheel(792,419,.62,'#a76c57')+b(713,6,175,52,B,K,7)+light(785,51,9,D))
 a+=twin(f=>b(206,-160,167,717,url('Steel'),K,12)+b(229,-171,113,658,B,K,9)+b(247,-120,66,579,url('Nickel'),K,5)+loop(5,k=>b(223,-32+118*k,120,42,H,K,6)+bolt(244,-9+118*k,7)+bolt(318,-9+118*k,7))+chain(384,-228,16,0,1.1,'#635170')+chain(161,-135,16,0,.8,'#94655e'))
 a+=truss(-620,-54,3240,105,'#2f4257')+beam(-591,51,3200,31,pal.mid)
 // The gate seals around an inset crest. Heavy cast ribs catch the rim light.
 a+=at(960,0,b(-219,20,438,532,url('Steel'),K,13)+loop(8,j=>b(-182,85+51*j,364,34,H,K,7))+b(-17,64,34,421,V,K,11)+l('M-199 -32V393L-288 481 M199 -32V393L288 481',K,24))
 a+=twin(f=>p('M31 95L75 36H199L331 161 307 206 387 262 304 303 351 363 163 461 73 386Z','#283548',K,13)+l('M137 60L325 235 226 347','#785164',16)+l('M136 66L306 224',D,4))
 // Left side carries the city's mute mark. The right has hand-stencilled pressure bars.
 a+=at(687,274,sealTag(0,0,.87)+p('M-44 19L-63 6 -57 22 -81 24 -55 34 -62 42 -39 41Z M22 -34L17 -55 31 -47 40 -69 47 -47 56 -50 44 -24Z',C)+l('M-13 43V81 M-1 46V58',C,6),1,-7,.54)
 a+=at(1232,276,p('M-43 7L8 -57 -3 -17 54 -25 -15 61 0 21 -42 34 -25 7Z',D,K,6)+l('M-49 -9L-17 -53 M10 61L48 13 M17 64L42 37',D,4)+b(44,-6,6,19,D),1,-3,.57)
 a+=twin(f=>at(693,37,cable(-46,-109,100,30,85,8,K)+cable(-33,-126,-45,55,52,7,B)+b(-59,38,31,27,B,K,5)+bolt(-44,51,6)))
 let crest=loop(20,j=>at(0,0,p('M-16 -155L-17 -190 15 -190 21 -155Z','#956254',K,8),1,j*18))+circ(0,0,164,url('Copper'),K,13)+ring(0,0,146,D,4)+circ(0,0,138,B,K,6)+ring(0,0,128,pal.mid,7)
 crest+=koi(-1,-3,.78)+loop(12,j=>at(0,0,bolt(0,-152,5,'#d29773'),1,30*j))
 a+=at(960,trial?201:277,crest,trial?1.3:1.04)+cue('Gauge',960,trial?201:277,trial?1.3:1.04)
 a+=twin(f=>chain(1133,-131,19,16,1.04,'#64506b')+truss(849,341,651,130,pal.mid)+barrel(1051,354,.83,-10)+barrel(1263,303,1.16,13)+barrel(461,378,.65,-21)+barrel(646,387,.93,-11)+glowD(566,375,179,95,.15))
 a+=truss(-591,458,3199,65,'#2e4152')+loop(11,i=>at(-391+i*263,434,b(-11,0,24,93,H,K,6)+b(-17,25,34,24,V,K,5)))
 a+=l('M-593 446H2513',K,14)+l('M-593 445H2513','#536779',3)+b(-572,396,3146,141,url('Fade'))
 a+=at(960,461,p('M-202 -19H200L179 48H-173Z',B,K,8)+stenc(0,12,'GATE  13',42,D)+hazard(-159,9,3,11,'#a76a59')+hazard(111,9,3,11,'#a76a59'))
 return grp('PressureLock',a)
}


function prismBlade(x,y,s,r,j){
 let c=j%2===0?'#6ea6b9':'#996caf'
 return at(x,y,p('M-8 -10L-67 -220 -41 -282 0 -346 51 -283 64 -219 14 -10Z',url('Mirror'),K,9)+p('M-7 -15L-54 -215 0 -171 42 -231 8 -6Z',B,K,3,.78)+p('M-58 -222L-38 -274 -5 -212 2 -174Z',D,K,4,.68)+p('M-37 -275L0 -333 12 -205 -7 -212Z',c)+p('M5 -332L47 -272 16 -229Z','#e6abdc',K,0,.7)+p('M7 -176L58 -226 27 -131Z','#d78bbc',K,4,.63)+l('M0 -7L2 -174 16 -204 4 -335',K,4)+l('M-31 -97L-65 -213 -34 -273',c,4)+l('M-15 -80L-52 -205',D,4,.52),s,r)
}
function floating(x,y,s,r){
 return at(x,y,p('M0 -77L36 -13 3 85 -37 1Z',url('Foil'),K,6)+p('M0 -66L-26 -5 4 19Z',D,K,0,.58)+p('M28 -12L7 14 2 -60Z','#ca9cc5')+p('M-26 5L3 25 1 65Z',V)+l('M-30 1L5 24 31 -9',K,4),s,r)
}
function spire(){
 let a=''
 a+=loop(7,k=>facetedCloud(-502+453*k,R(344,475),R(478,886),R(124,263),'#473869','#7568a1',.91))
 a+=twin(f=>p('M32 -221H1493V106L1142 111 559 -11 378 -63Z',url('Track'),K,16)+p('M338 -90L862 182 1097 168 875 119 550 -56Z',url('Foil'),K,13)+l('M338 -81L765 153 977 192',C,6,.72)+p('M219 -105L658 198 673 155 440 -41Z',url('Steel'),K,10)+l('M291 -59L647 175',D,5,.67))
 a+=twin(f=>at(822,20,p('M-52 -163L-36 102 -187 474H124L96 57 145 -150Z',url('Foil'),K,14)+p('M-47 128L0 194 -92 476H-160Z',B,K,7)+p('M10 218L93 80 113 473H-69Z',H,K,8)+p('M-13 107L51 157 8 387 35 161Z',C,K,0,.48)+l('M19 211L-48 472',D,6,.8)+l('M61 175L116 76',C,4)))
 a+=twin(f=>at(1147,10,l('M-300 491L115 -234M-172 503L252 -268',H,58)+l('M-300 491L115 -234M-172 503L252 -268',pal.mid,25)+l('M-301 491L115 -234M-152 503L267 -268',C,4)))
 a+=twin(f=>at(955,67,b(-8,-134,16,292,B,K,7)+floating(0,127,1.09,0)+floating(118,248,.7,14)+floating(296,307,.99,25)))
 a+=at(960,147,e(0,0,625,212,none,B,32)+e(0,0,625,212,none,'#906baa',12)+e(0,0,622,208,none,C,3)+e(0,0,558,188,none,H,16)+e(0,0,558,188,none,'#7eb3cc',4)+loop(25,j=>{let t=pi*j/24;return at(cos(t)*596,sin(t)*201,b(-5,-6,11,12,C,K,3),1,-90+180*j/24)}))
 a+=twin(f=>l('M593 95V250',K,6)+floating(593,278,.82,0)+l('M424 -72V83',H,6)+floating(424,95,.54,0)+floating(333,169,.33,16)+floating(472,304,.51,23))
 let crown=glowC(0,-162,458,351,.45)
 for(let j=5;j>=0;j--)for(let f of j===0?[1]:[-1,1]){
  let theta=j*14.3,scale=(trial?1.39:1.02)-j*.034
  crown+=prismBlade(0,0,scale,theta*f,j)
 }
 crown+=at(0,-53,p('M-180 62L-210 -35 -92 19 0 -93 94 18 208 -29 178 62Z',url('Foil'),K,10)+l('M-180 42H184',D,6)+ring(0,0,72,B,24)+circ(0,0,64,url('Night'),C,6)+floating(0,0,.67,0))
 a+=at(960,trial?350:414,crown,trial?1:1.08)
 a+=cue('Iris',960,trial?310:351,1)
 for(let dir of [-1,1]){
 a+=cue('Facet',960+dir*594,274,1.1)
 a+=cue('Nimbus',960+dir*423,371,.95)
 }
 a+=at(960,444,p('M-1272 65L-996 5 -770 -31 -518 2 -361 -8 -191 -52H196L364 -8 528 2 779 -31 945 -9 1398 41V132H-1383Z',H,K,11)+p('M-514 0H-342L-159 -37 187 -31 348 0H542L432 43H-424Z',url('Foil'),K,7)+b(-1576,33,3251,74,url('Track'),K,9)+l('M-1532 38H-352L-276 12H278L351 38H1543',C,5))
 a+=loop(25,k=>at(-492+127*k,436,p('M-40 69L-31 12 0 -11 33 12 46 71Z',B,K,4)+p('M-21 23L0 10 21 27 2 64Z',pal.mid)))
 a+=b(-575,396,3160,169,url('Fade'))+at(960,468,p('M-214 -29H212L161 39H-160Z',B,K,8)+stenc(0,0,'CROWN   14',41,C))
 return grp('HighAtrium',a)
}
function floor(i){
 let a=b(-591,504,3190,529,url('Floor'))+b(-591,528,3167,424,pal.mid,K,0,.21)
 for(let j=-5;j<12;j++){
  let x=960+j*277,dx=i?64*Math.sign(j):j*13
  a+=l('M'+x+' 549l'+dx+' 384',K,3,.4)+l('M'+(x+3)+' 549l'+dx+' 384',C,1,.18)
 }
 for(let y of i?[653,847]:[603,865])a+=b(-585,y,3192,4,K,K,0,.36)+b(-585,y+5,3155,1,ice,K,0,.24)
 let seal=''
 if(i){
 seal=loop(12,j=>at(0,0,p('M0 -136L-19 -193 0 -236 19 -193Z',none,C,5),1,30*j))+p('M0 -178L128 0 0 163 -128 0Z M-128 0H128M0 -171V152',none,C,7)
 seal+=p('M0 -141L18 0 86 -26Z M-14 -54L-90 0 -26 84Z',C,K,0,.47)
 a+=loop(6,j=>at(133+342*j,572,p('M-8 0L88 0 192 329 146 329Z',C,K,0,.036)))
 }else{
 seal=ring(0,0,222,D,12)+ring(0,0,187,D,3)+loop(24,j=>at(0,0,circ(0,-199,6,D),1,15*j))
 seal+=loop(3,j=>at(0,0,p('M-21 -29Q-151 -143 0 -157Q92 -149 110 -62Q69 -104 23 -69L42 -4 -1 -4Z',D),1,j*120))+circ(0,0,36,D)
 a+=loop(7,k=>at(k*280+144,583,loop(2,j=>at(0,304*j,b(-45,0,89,15,B,K,3,.44)+bolt(-33,6,4)+bolt(29,6,4)))))
 }
 a+=flat(960,738,1.35,.46,opacity(seal,trial?.41:.148))+e(960,739,379,124,none,C,4,.12)
 a+=twin(f=>at(737,721,glowC(0,0,206,287,.064)+glowD(-53,-146,142,156,.123)))
 a+=loop(354,j=>at(R(84,1837),R(563,905),p('M0 0L33 -5 28 -3 43 -4 26 1Z',pick([H,B,ice]),K,0,rand()*.16),rand()+.46,R(-9,6)))
 a+=terrace(i?'#756097':'#3a646f')+b(-610,919,3167,9,V,K,4)+b(-610,919,3167,4,C,K,0,.52)+b(-610,928,3167,71,url('Ink'))
 a+=twin(f=>b(875,548,674,414,H,K,0,.88)+b(875,549,6,375,C,K,0,.58)+loop(13,k=>p('M896 '+(559+28*k)+'l42 9 0 11 -42 -7Z',C,K,0,.42))+l('M812 560H868V573 M811 911H867V897',C,6,.48))
 return grp('Deck',a)
}
function edge(i){
 let a=b(-606,952,3210,422,B)+b(-591,952,3110,7,V)+b(-591,982,3150,407,K)
 if(!i){
 a+=loop(14,k=>at(k*248-575,971,b(0,0,230,156,url('Track'),K,7)+b(10,14,209,116,B,K,6)+hazard(28,39,5,24,'#34414c')+b(21,81,184,32,H,K,7)+bolt(40,94,7)+bolt(179,94,7)))
 a+=twin(f=>chain(276,978,23,-87,1.34,'#503c49')+b(385,941,122,237,H,K,9)+b(390,953,113,39,V,K,7)+bolt(411,972,11)+bolt(474,972,11)+b(394,1007,104,116,K))
 a+=l('M-636 1135H2661',V,24)+wheel(961,1081,1.03,'#41354b')
 }else{
 a+=loop(24,k=>at(-605+k*144,974,p('M-70 -6H72L42 88 -22 126 -52 72Z',url('Track'),K,11)+p('M-58 4L-27 48 10 97 57 3 12 24Z',B)+l('M-22 12L5 30 24 12','#574873',5)))
 a+=e(960,1167,799,155,none,K,43)+e(960,1169,799,155,none,'#43305c',17)+e(960,1169,799,155,none,'#755187',4)
 a+=twin(f=>b(655,942,100,196,H,K,8)+b(668,947,71,102,B,K,5)+floating(703,999,.58,0))
 }
 return grp('Rim',a)
}
const units=[
 ['Undertow',276,152,24,6,2.4],['UndertowB',276,152,24,6,2.8],['Gauge',336,336,20,5,4],
 ['Iris',348,321,24,6,5.2],['Facet',114,178,20,5,4.1],['Nimbus',320,122,24,6,6]
].map(([key,w,h,cells,cols,seconds])=>({key,w,h,cells,cols,seconds}))
function animated(key,t){
 let angle=t*T
 const soften=v=>Math.pow(sin(pi*v),2)
 if(key.startsWith('Under')){
 let lag=key==='Undertow'?.068:.61
 return loop(28,k=>{let u=(t*2+lag+k*.371)%1,h=16+13*sin(k*12),x=k*9-122+sin(k*87)*4,y=u*107-46
 return at(x,y,p('M-4 -21L-2 -37 6 -9 2 11 -3 21Z',k%3?C:ice)+b(5,-5,2,h,'#a5dadc'),.58+.14*sin(k),3*sin(k*6),soften(u)*.65)})+
 loop(15,k=>{let u=(t+k*.41+lag)%1;return at(-107+k*14+10*u,60-14*soften(u)+6*sin(5*k),p('M-28 8L-16 1 -24 -11 -8 -2 -7 -19 0 -8 13 -12 11 -4 26 -9 15 7Z',C)+circ(-14,-18,3,ice)+circ(6,-28,4,C),.43+u*.33,12*sin(u*T),soften(u)*.66)})
 }
 if(key==='Gauge')return loop(16,j=>{let u=.5+.5*cos(angle-j*pi/8)
 return at(0,0,b(-4,-162,9,9,D,K,0,.16+.74*u**4)+glowD(0,-153,13,12,.57*u**3),1,j*22.5)})
 if(key==='Nimbus')return loop(6,k=>{let u=(k*.173+t)%1
 return at(117-u*218,sin(k*2.4)*29,p('M-38 7L-13 -2 -10 -9 6 -16 19 -6 29 -4 48 4 18 8 13 5Z','#e2bbdf')+p('M-14 15L23 10 3 15Z',ice),1,2,.28*soften(u))})
 if(key==='Facet')return at(0,0,p('M-22 -4L0 -63 7 -2 -1 11Z',D)+p('M9 -7L24 -15 2 52Z',C)+glowD(0,0,46,65,.69)+sparkle(-7,-19,1.19,'#ffdbf1'),1,0,.12+.65*soften(t)**2)
 if(key==='Iris')return loop(9,k=>{
 let u=(k*.32+t)%1,sz=.96*soften(u)**4,v=k*pi/14-2*pi/7
 return at(sin(v)*142,42-156*cos(v),p('M-19 -14L1 -48 24 -15 0 31Z',k%2?D:C)+sparkle(-5,-8,1.05,'#ffdbec')+glowD(0,-3,33,39,.66),.72+sz*.12,k*13-52,.42*sz)})
}
async function sheet(o){
 let {key,w,h,cells,cols}=o
 init(units.indexOf(o)<3?0:1)
 let data=loop(cells,k=>grp('Frame'+k,at((k%cols)*(w+4)+w/2+2,Math.floor(k/cols)*(h+4)+h/2+2,animated(key,k/cells))))
 await exportPic(key,xml([0,0,(w+4)*cols,Math.ceil(cells/cols)*(h+4)],data))
}
async function exportPic(key,svg){
 fs.writeFileSync(path.join(plates,key+'.svg'),svg)
 await sharp(Buffer.from(svg)).png().toFile(path.join(renders,key+'.png'))
}
async function draw(i){
 init(i)
 let frames=frame(),n=names[i],pics=[distant(i),i?spire():sluice(),floor(i),edge(i)]
 if(trial){
 let p=await Promise.all(frames.map(async(f,k)=>({input:await sharp(Buffer.from(xml(f.box,pics[k],.5))).png().toBuffer(),left:0,top:(f.box[1]+252)*.5})))
 let raw=await sharp({create:{width:1512,height:792,channels:3,background:K}}).composite(p).png().toBuffer()
 await sharp(raw).extract({left:276,top:126,width:960,height:540}).png().toFile(path.join(out,'改前',n+'.png'))
 }else for(let [k,f] of frames.entries())await exportPic(n+'_'+f.name,xml(f.box,pics[k]))
 return {n,end:0,frames,live}
}
async function main(){
 if(!trial&&!process.argv.includes('static'))for(const unit of units)await sheet(unit)
 if(process.argv.includes('loops'))return
 let runs=[await draw(0),await draw(1)]
 if(trial)return
 fs.writeFileSync(path.join(src,'routes.json'),JSON.stringify({runs,details:units},null,2))
 fs.writeFileSync(path.join(src,'arena.js'),'window.StageKit='+JSON.stringify({runs,details:units})+';\n')
}
main().catch(e=>{console.error(e);process.exitCode=1})

