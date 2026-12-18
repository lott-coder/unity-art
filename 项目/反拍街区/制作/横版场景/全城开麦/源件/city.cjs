// BACKBEAT · 全城开麦. Editable artwork units = 1/108 world. Run offline with Node + sharp.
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
function dish(x,y,s,m=1){
 let a=b(-13,-35,28,176,H,K,9)+b(-57,76,113,30,V,K,7)+p('M-180 -165Q-185 80 19 3L-26 -103Z',url('Steel'),K,9)+p('M-181 -164Q-105 -53 19 3Q-18 -155 -181 -164Z',url('Night'),K,10)+l('M-180 -164Q-105 -53 19 3','#a589b3',5)+l('M-142 -146L-2 -195 -27 -70 M-88 -110L-4 -195',K,6)+b(-15,-207,32,23,V,K,6)+e(-80,-102,17,10,K)+l('M-6 -206H11',P,5)+glow(-2,-197,41,40,'Rose',.68)
 return g('translate('+x+' '+y+') scale('+s*m+' '+s+')',a)
}
function speaker(x,y,s,on){
 let cone=(x,y,r)=>at(x,y,e(0,0,114,114,url('Nickel'),K,11)+e(0,0,95,95,H,K,9)+e(0,0,81,81,url('Disc'),on?'#aa725e':'#754265',6)+loop(4,i=>e(0,0,74-i*8,74-i*8,none,K,2,.65))+e(0,0,42,42,V,K,6)+e(0,0,34,34,url('Steel'))+l('M-25 -9Q-15 -33 15 -22','#8e6a86',6),r/120)
 let a=b(-145,-278,290,556,url('Steel'),K,12,1,14)+b(-129,-263,258,525,B,K,6)+b(-123,-256,247,506,url('dots'))+cone(0,-137,112)+cone(0,111,127)+loop(4,i=>e(-110+220*(i%2),-235+(i>1?470:0),6,6,V,K,3))+b(-117,-11,234,7,on?A:'#824366')
 return at(x,y,a,s)
}
function van(x,y,col,flipped=1){
 let a=p('M-394 -13H365V-124L305 -138 210 -267H32L-12 -294H-401Z',url('Steel'),K,11)+p('M41 -249H181L238 -139H41Z',B,K,8)+p('M55 -232H97L55 -176Z M127 -232H144L66 -146H52Z','#795883')+b(-382,-278,361,204,col,K,6)+b(-382,-269,358,184,url('dots'),K,0,.33)+at(-234,-172,seal(false,'#ba8199'),1.43,-8)+(flipped===1?txt(-91,-141,'FM',66,H):g('scale(-1 1)',txt(111,-139,'OB',66,H)))+b(-376,-64,731,10,col)+b(324,-123,47,38,'#bf9888',K,5)+l('M-11 -270V-36 M36 -117h37 M231 -127V-58',K,7)
 for(let d of [-264,226])a+=at(d,-13,e(0,0,63,63,K)+e(0,0,43,43,H,V,6)+e(0,0,16,16,V,K,4)+loop(6,i=>at(0,0,b(-4,-35,8,14,V),1,60*i)))
 return g('translate('+x+' '+y+') scale('+flipped+' 1)',a)
}
function slats(x,y,w,h,c=V){
 return b(x,y,w,h,H,K,7)+loop(Math.floor(w/25),i=>b(x+i*25,y,14,h,c,K,0,.51))
}
function truss(x,y,w,h=93,shade=V){
 let count=Math.ceil(w/131)
 return at(x,y,b(0,0,w,h,H,K,9)+loop(count,j=>at(w*j/count,0,l('M0 0L'+(w/count)+' '+h+'M0 '+h+'L'+(w/count)+' 0',shade,8)+b(-3,0,8,h,K)))+b(-6,-7,w+12,15,B,K,4)+b(-6,h-5,w+12,16,B,K,5))
}


const route=require('./streets.json')
const pi=Math.PI,T=pi*2,sin=Math.sin,cos=Math.cos
const xml=(frame,picture,scale=1)=>{let [x,y,w,h]=frame;return '<svg xmlns="http://www.w3.org/2000/svg" width="'+Math.round(w*scale)+'" height="'+Math.round(h*scale)+'" viewBox="'+frame.join(' ')+'" preserveAspectRatio="none"><defs>'+definitions(pal.sky)+
grad('Track',[pal.mid,'#14152a','#22233b',pal.mid])+
grad('Floor',['#131126','#2b284b','#343054','#282541','#15152d'])+
grad('KeyLight',[[C,.89],[C,.44],[C,.13],[C,0]],'radial')+grad('PoolB',[[D,.89],[D,.39],[D,.13],[D,0]],'radial')+
grad('Tide',['#39365d','#214264','#1a1e43','#100e22'])+
grad('Beam',[[C,.34],[C,0]])+grad('MistB',[[D,.25],[D,.03]])+grad('Fade',[[K,0],[K,.2],[K,.65]])+
dot('hatch',K,7,1.7)+dot('print',C,9,1.3)+
'</defs>'+picture+'</svg>'}
const palettes=[
 ['#6dd2d1','#fcab75','#33536b','#121433','#242453','#326096','#ed858c','#6f4887'],
 ['#8ccde9','#e6ae87','#355879','#0d1934','#303769','#326589','#acbfd2','#343965'],
 ['#db8a55','#8dbabb','#674458','#171434','#302342','#79304a','#e8825b','#643853'],
 ['#ff966d','#88a5fc','#59406a','#1a1137','#341a5b','#7b3076','#ef7173','#56428b'],
 ['#cc94f1','#7cc2dd','#513b73','#141136','#302045','#713587','#ec6893','#482b73'],
 ['#f6ba72','#df7fac','#673a67','#141331','#211d53','#4f3789','#ff7883','#8056a1'],
 ['#f9a76a','#75cbd7','#444579','#221b44','#2a2869','#824581','#ff9276','#eb9e71'],
 ['#aba7f8','#e67da7','#46336a','#110f28','#1e183c','#402966','#906594','#3d3564'],
 ['#ffca79','#76ecdd','#705169','#281747','#572567','#ce4c8a','#ff9772','#ffcf7b']
]
let idx=0,pal,C,D,live=[],on=false
function init(i){idx=i;on=i===8;[C,D]=palettes[i];pal={mid:palettes[i][2],sky:palettes[i].slice(3)};live=[];seq=15611+Math.min(7,i)}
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
function panel(x,y,w,h,title,sub,col=C,tilt=0){
 let fs=Math.min(h*.58,(w-40)/(title.length*.58))
 let a=b(-w/2,-h/2,w,h,K,K,9,1,6)+b(8-w/2,8-h/2,w-16,h-16,H,col,3)+b(9-w/2,9-h/2,w-18,h-18,url('hatch'),K,0,.57)
 a+=stenc(0,sub?-h*.09:0,title,fs,col)+ (sub?txt(0,h*.32,sub,Math.min(h*.16,w/(sub.length+3)),col,'middle',4):'')
 return at(x,y,a,1,tilt)
}
function rail(x,w,y=413,h=124){
 return b(x,y,w,h,H,K,5,.38)+loop(Math.ceil(w/153),i=>b(x+i*153,y,10,h,H,K,4))+b(x,y,w,10,V,K,4)+b(x,y+4,w,2,C,K,0,.47)+b(x,y+h*.54,w,7,H,K,3)
}
function shade(){return b(-590,355,9360,192,url('Fade'))+b(-580,520,9380,22,K)}
function spikes(x,y,n,w,h,col=C){
 return at(x,y,loop(n,i=>{let a=R(8,h);return b(i*w,-a,w*.62,a,col,K,0,.46+rand()*.48)}))
}
function crowd(x,y,n,w,size=1,lights=false){
 let a=''
 for(let i=0;i<n;i++){
  let col=pick([H,B,K,'#171128']),s=R(65,118)*.01*size,t=R(0,2),hands=''
  for(let f of [-1,1]){
   let lift=R(0,42),dx=R(13,34)
   if(rand()<.68){
    hands+=l('M'+9*f+' 14L'+22*f+' '+(9-lift*.42)+' '+dx*f+' '+(-lift),col,9)+circ(dx*f,-lift,5,col)
    if(lights&&rand()<.55)hands+=at(dx*f,-lift,b(-3,-26,6,23,pick([C,D,A])),1,f*R(6,34))
   }
  }
  a+=at(x+w*i/n,y+R(-9,13),hands+circ(0,-4,11,col)+p('M-11 4L9 3 23 16 19 61 -22 58 -19 13Z',col)+l('M-9 -9Q-5 -18 4 -14',t===0?C:D,2,.49),s)
 }
 return a
}
function monoBridge(x,y,s){
 return at(x,y,l('M-910 227Q-560 210 -301 16Q-6 380 288 14Q576 229 944 225',H,6)+loop(2,i=>at(-310+i*600,0,b(-17,-47,34,456,H)+b(-9,-41,6,380,pal.mid)+b(-30,9,60,12,H)+light(0,-49,5,D)))+loop(45,i=>{let t=-880+i*40,u=Math.abs(t),z=u<300?180-168*(u/300)**2:215-190*((900-u)/600)**2;return b(t,z,3,249-z,H)})+b(-960,241,1920,37,H)+loop(80,j=>b(j*24-953,245,9,3,D)),s)
}
function skyline(){
 let a=b(-600,-300,5990,910,url('Sky')),i=Math.min(idx,7)
 a+=loop(129,k=>circ(R(-530,5230),R(-210,234),R(1,3),pick([C,D,ice]),K,0,rand()*.6))
 let mx=[1453,3468,2240,2138,2100,1323,3026,3355][i],my=[162,237,178,170,199,187,156,210][i],mr=i===7?163:i===6?132:109
 a+=glowD(mx,my,530,419,.42)+circ(mx,my,mr,on?'#ffdf9d':url('Moon'),K,0,i===7&&!on?.33:.84)+loop(13,k=>b(mx-mr-2,my-2+k*9,mr*2+5,1+k/4,H,K,0,.4))
 for(let j=0;j<46;j++){
 let x=R(-500,5130),y=R(-90,303),sx=R(24,230)
 a+=at(x,y,p('M-130 14L-34 -3 73 -8 138 -18 84 -5 114 -7 21 4 51 5Z',pick([C,D,ice,K]),K,0,rand()*.26),sx/100,i>=3?-6:3)
 }
 if(i>=6) a+=loop(14,k=>at(150+k*390,425,p('M0 0L-147 -780H-11Z',k%2?C:D,K,0,on?.24:.08),1,Math.sin(k*2)*39))
 for(let j=0;j<2;j++){
 let faces='',x=-642,base=[350,386,329,357,350,405,311,333][i]+j*53
 while(x<5350){
  let w=R(j?48:23,j?147:104),y=base-R(-47,135),c=j?pick(['#201d3a','#1c1b36','#2a2348']):pick(['#49365d','#3c305c','#493d6b']),d=R(0,2)
  faces+=b(x,y,w+2,555-y,c)+b(x,y,w*.21,555-y,B,K,0,.32)+b(x+w*.12,y-10,w*.46,12,c)
  if(d===1)faces+=p('M'+x+' '+(y+2)+'l'+w+' -31v33Z',c)+b(x+w-5,y-52,3,49,c)
  if(d===2)faces+=b(x+w*.36,y-57,5,55,c)+b(x+w*.18,y-33,w*.37,6,c)+light(x+w*.36,y-58,3,D)
  for(let k=0;k<Math.floor((w-10)/16);k++)for(let v=0;v<10;v++){
   const t=rand(),u=rand(),q=rand()
   if(t<(on?.79:.29))faces+=b(x+8+16*k,y+10+v*15,7,3+u*5,q<.6?C:D,K,0,(.24+q*.69)*(on?1:.59))
  }
  x+=w
 }
 a+=g('translate(0 0)',faces,j?.87:.42)
 }
 a+=at([2635,1390,3463,3886,1273,3271,2140,1504][i],62,p('M-60 395L-12 98H9L68 395Z',none,B,10)+loop(6,k=>l('M'+(-10-7*k)+' '+(110+k*47)+'l'+(25+14*k)+' 44h-'+(28+14*k),H,6))+b(-7,14,14,102,B)+b(-3,-48,6,93,H)+light(0,-52,5,D)+sealTag(0,66,.81),.9)
 if(i===0||i===2||i===3||i===6)a+=monoBridge(i===3?2239:1158,163,.75)+monoBridge(4231,229,.55)
 if(i<3||i===6){
 a+=b(-608,385,5920,177,url('Tide'))
 for(let h=0;h<609;h++)a+=b(R(-604,5299),R(386,526),R(4,77),R(1,5),pick([B,D,C,H]),K,0,rand()*.57)
 a+=loop(29,k=>b(mx-R(16,123),391+4*k,R(39,135),3,D,K,0,.37))
 }
 a+=b(-588,-264,5900,826,url('dots'),K,0,.14)
 return grp('NightCity',a)
}


function anchor(x,y,s,c=C){
 return at(x,y,l('M0 -91V112M-79 -56H79M-131 20Q-117 96 0 121Q118 92 133 12',c,28)+ring(0,-124,34,c,20)+p('M-151 48L-137 -14 -88 34 -114 26Z M150 47L140 -18 81 32 113 28Z M-38 117L0 153 38 114Z',c),s)
}
function crystal(x,y,s,c=C){
 return at(x,y,loop(6,i=>at(0,0,l('M0 0V-96M-28 -77L0 -50 28 -77 M-20 -105L0 -85 20 -105',c,10),1,60*i)),s)
}
function star(x,y,s,c=C){
 return at(x,y,poly(Array.from({length:16},(_,j)=>[sin(j*pi/8)*(j%2?47:125),cos(j*pi/8)*(j%2?47:125)]),none,c,12)+ring(0,0,33,c,9),s)
}
function wave(x,y,n,s=1,c=C){
 return at(x,y,loop(n,j=>at(0,j*51,l('M-182 0Q-134 -53 -85 0T13 0T111 0T209 0',c,19))),s)
}
function emblem(j,k){
 let a='',u=idx>6?7:idx
 if(u===0)a=k===0?wave(0,-62,3,1.25):k===1?hazard(-219,-77,5,62)+hazard(-219,12,5,62):stenc(0,0,'C 09',204)
 if(u===1)a=k===0?crystal(0,0,1.33):k===1?ring(0,0,190,C,10)+ring(0,0,143,C,6)+crystal(0,0,1):poly([[-144,-133],[144,-133],[144,15],[0,152],[-144,15]],none,C,19)+stenc(0,-18,'H',116)
 if(u===2)a=k===0?stenc(0,0,'DRY',142):k===1?loop(4,n=>at(-165+n*103,0,b(-69,-58,150,115,none,C,17,1,53),1,n%2?29:-29)):anchor(0,0,1.19)
 if(u===3)a=k===0?stenc(0,0,'R 03',165):k===1?loop(3,n=>at(-179+n*141,0,p('M-92 -113H-9L112 0 -9 113H-91L28 0Z',C))):g('scale(1.8 1)',l('M-135 92Q-14 72 52 -71L24 -74M53 -72L75 -22',C,36))
 if(u===4)a=k===0?ring(0,0,136,C,16)+stenc(0,0,'CUT',110):k===1?loop(4,r=>at(0,0,b(-112,-112,224,224,none,C,7),1,r*16)):star(0,0,1.58)
 if(u===5)a=k===0?stenc(0,0,'A 01',163):k===1?star(0,0,1.2):at(0,0,seal(false,C),3)
 if(u===6)a=k===0?wave(-127,-59,3,.83)+star(173,0,.96,D):k===1?record(0,0,193,C):stenc(0,0,'OB',187)
 if(u===7)a=k===0?stenc(0,0,'UP',169):k===1?loop(10,h=>b(h*37-180,-112+(h%2)*55,19,144,C)):at(0,0,seal(on,C),3.25)
 return g('translate(0 0)',a,.8)
}
function deck(){
 let u=Math.min(idx,7),W=10040,start=-600,end=6912
 let a=b(start,504,W,517,url('Floor'))+b(start,508,W,451,pal.mid,K,0,.16)
 const stride=[232,467,335,572,375,262,290,388][u]
 for(let x=-595;x<9450;x+=stride){
  let dx=R(-70,70),q=idx===4?113:dx*.48
  a+=p('M'+x+' 524l'+stride+' 0 '+q+' 415h-'+stride+'Z',pick([K,C,D,H]),K,0,rand()*.043)+l('M'+x+' 526l'+q+' 423',K,3,.51)+l('M'+(x+4)+' 526l'+q+' 423',D,1,.2)
  if(u===0||u===2||u===7)a+=loop(2,k=>bolt(x+19+k*12,583,4))
 }
 for(let y of [[633,838],[779],[626,808,889],[690,788],[608,724,859],[635,873],[610,712,817],[597,878]][u])a+=b(start,y,W,4,K,K,0,.33)+b(start,y+4,W,1,D,K,0,.18)
 if(u===0)a+=b(-620,839,W,17,H)+b(-620,855,W,3,V)+loop(44,j=>at(j*229-478,587,hazard(0,0,4,15,C),1,0,.24))
 if(u===1){
  a+=b(start,555,W,355,C,K,0,.065)+loop(99,i=>at(R(-463,9322),R(578,879),p('M0 0L84 -14 402 -31 153 -11 125 -7Z',ice,K,0,.08)))
  a+=loop(8,i=>at(-290+1268*i,735,g('skewX(-17)',b(-12,-178,25,352,i%2?D:C,K,0,.13))+e(0,0,210,86,none,C,6,.13)))
 }
 if(u===2)a+=loop(3,k=>at(960+k*3456,728,p('M-667 -140H581L683 140H-558Z',none,C,9,.18)+l('M-612 -107H552L616 104H-534Z',D,3,.18)))
 if(u===3)a+=b(start,583,W,6,C,K,0,.18)+b(start,884,W,6,D,K,0,.24)+loop(35,i=>b(i*279-507,729,137,9,C,K,0,.16))
 if(u===4)a+=loop(24,j=>at(j*408-593,706,p('M-181 -128H-58L174 142H65Z M-24 -128H3L235 142H212Z',C,K,0,.045)))
 if(u===5)a+=loop(43,j=>at(j*236-592,715,star(0,0,.44),1,0,.074))+loop(19,j=>b(j*513-383,833,288,5,C,K,0,.21))
 if(u===6)a+=loop(2,i=>at(0,618+i*213,l('M-610 0H2372C3460 0 2621 204 3649 209H4984C5488 210 5590 0 6370 0H9580',i?C:D,11,.14),1,0,.95))
 if(u===7)a+=loop(18,i=>at(i*562-411,571,loop(2,j=>at(0,j*312,l('M0 0H192L249 27H389L426 0H510',D,4,.21)+b(265,8,87,8,C,K,0,.19)))))
 // ground medallions use the actual battle world, independent of Streetwall
 for(let k=0;k<3;k++){
  let x=960+k*3456
  a+=glowC(x,710,874,275,on?.18:.071)
  let mark=emblem(u,k)
  if([1,2,4,5,6,7].includes(u)&&!(u===2&&k<2))mark=ring(0,0,311,C,10)+ring(0,0,279,D,4)+loop(32,i=>at(0,0,b(-3,-309,6,i%4?13:26,C),1,i*11.25))+mark
  a+=at(x,739,g('scale(1.41 .47)',mark),1,0,on?.37:.204)
 }
 for(let i=0;i<26;i++){let x=R(-600,9322)
  a+=glowD(x,554,R(93,220),R(150,389),.088)+at(x+R(-97,97),568,p('M-32 0L42 0 12 177 -59 216Z',D,K,0,.034))
 }
 a+=loop(840,()=>at(R(-597,9432),R(566,911),p('M0 2L29 -5 64 -5 48 -3 31 -3 13 2Z',pick([B,H,K,C]),K,0,rand()*.28),rand()+.17,R(-6,4)))
 a+=b(start,516,W,29,H,K,5)+loop(68,j=>b(j*149-610,517,141,4,pal.mid))+b(start,549,W,3,C,K,0,.53)+b(start,919,W,5,C,K,0,.45)+b(start,927,W,53,url('Ink'))
 for(let f of [1,-1])a+=flip(f===1?0:8832,0,1,f,b(-605,530,690,419,H,K,0,.8)+b(79,547,7,375,C,K,0,.58)+loop(12,k=>p('M16 '+(557+30*k)+'l48 -11 0 15 -48 10Z',C,K,0,.48)))
 for(let j of [0,32,64])for(let f of [-1,1])a+=flip(960+j*108+f*875,0,1,-f,l('M0 569V554H68 M0 896V915H68',C,7,.53)+loop(3,k=>b(76+k*18,905,11,8,C,K,0,.55)))
 for(let j=0;j<=64;j+=4)a+=at(960+j*108,936,b(-27,-9,56,18,B)+txt(0,5,String(j).padStart(2,'0'),16,C,'middle',2)+l('M-39 -6V6 M38 -6V6',C,3,.53))
 return grp('WorldDeck',a)
}
function chain(x,y,n,rot,s,col='#866777'){
 return at(x,y,loop(n,i=>at(0,i*40,b(i%2?-7:-19,-29,i%2?14:38,59,none,K,18,1,15)+b(i%2?-7:-19,-29,i%2?14:38,59,none,col,8,1,15)+l('M-7 -26Q-16 -26 -16 -12',ice,2,.58))),s,rot)
}
function fringe(){
 let a=b(-620,949,10800,458,B)+b(-620,950,10790,6,V)+b(-620,973,10800,373,K)
 for(let x=-600,i=0;x<10120;x+=451,i++){
 a+=b(x,976,433,76,H,K,6)+b(x+11,987,413,48,B)+bolt(x+13,1028)+bolt(x+418,987)
 if(idx===0)a+=at(x,997,wave(222,11,2,.56,'#3e4664')+b(6,-35,49,140,H,K,7))
 if(idx===1)a+=at(x,958,loop(11,j=>p('M'+j*39+' 6l'+R(10,21)+' '+R(18,83)+'L'+(j*39+R(30,39))+' 5Z','#323157',K,3)))+crystal(x+160,1004,.27,'#585581')
 if(idx===2)a+=chain(x,984,10,-84,1.09,'#433149')+b(x+270,942,88,156,B,K,9)+bolt(x+310,979,15)
 if(idx===3)a+=at(x+19,990,hazard(0,0,5,48,'#503444'))
 if(idx===4)a+=at(x,970,loop(7,k=>at(63*k,0,b(0,0,57,90,V,K,4)+b(5,14,47,57,B)+b(16,3,21,6,K)+b(16,78,21,6,K))))
 if(idx===5)a+=at(x,1010,star(212,0,.35,'#51354f')+loop(10,k=>b(k*43,41,21,21,'#50344d')))
 if(idx===6)a+=b(x,989,404,7,'#364161')+b(x,1018,400,7,'#664357')+loop(2,j=>circ(x+85+j*211,1001,23,H,'#575072',9))
 if(idx>6)a+=at(x,1046,spikes(8,0,23,18,on?97:33,on?'#916254':'#483c64'))
 a+=bolt(x+33,964,4)+bolt(x+401,964,4)
 }
 for(let i=0;i<12;i++){let x=i*945-595
 a+=cable(x,1015,x+959,979,154,18,K)+cable(x,1008,x+961,982,138,6,V)+b(x-19,945,81,159,H,K,8)+b(x-30,960,106,34,B,K,6)+bolt(x+19,978,9)}
 return grp('Near',a)
}
function config(){
 const item=(name,y,h,ppu,follow,sort)=>({name,ppu,sort,follow,box:[-552,y,3024+Math.ceil(6912*(1-follow)/12)*12,h]})
 return [item('Sky',-252,792,90,.6,-200),item('Streetwall',-252,792,90,.10,-190),item('Ground',504,492,81,0,-170),item('Rim',864,468,81,-.1,-160)]
}
function writeLayer(i,f,picture){
 const file=route[i][0]+'_'+f.name
 fs.writeFileSync(path.join(plates,file+'.svg'),xml(f.box,picture))
 let w=Math.round(f.box[2]*f.ppu/108),h=Math.round(f.box[3]*f.ppu/108),right=(4-w%4)%4,bottom=(4-h%4)%4
 const pic=xml(f.box,picture,f.ppu/108)
 f.box[2]=(w+right)*108/f.ppu;f.box[3]=(h+bottom)*108/f.ppu
 return sharp(Buffer.from(pic)).extend({right,bottom,extendWith:'copy'}).png().toFile(path.join(renders,file+'.png'))
}
async function build(i,mode){
 init(i)
 let frames=config(),n=route[i][0],run={n,end:64,frames,live}
 let old=fs.existsSync(path.join(src,n+'.json'))?JSON.parse(fs.readFileSync(path.join(src,n+'.json'))):null
 for(let k=0;k<4;k++){
  if((k===1&&mode==='rest')||(k!==1&&mode==='wall')){if(old)frames[k]=old.frames[k];continue}
  seq=1248+Math.min(i,7)*2031+257*k
  const content=k===0?skyline():k===2?deck():k===3?fringe():buildWall(i)
  await writeLayer(i,frames[k],content)
 }
 if(mode==='rest'&&old)run.live=old.live
 fs.writeFileSync(path.join(src,n+'.json'),JSON.stringify(run,null,2))
 console.log('Baked '+n+' '+mode)
}
async function execute(){
 let [mode,...ids]=process.argv.slice(2)
 if(mode==='pack')return pack()
 if(mode==='loops')return loops()
 if(mode==='proof')return proof(ids.map(Number))
 if(!['rest','wall','all'].includes(mode))throw Error('Use node city.cjs all 0 1 2 3 4 5 6 7 8 or choose rest / wall / proof / loops / pack')
 for(let j of ids)await build(+j,mode)
}



function freight(x,y,s,col,code){
 let a=b(0,0,523,220,col,K,9)+b(6,14,510,183,H,K,6,.45)+loop(18,i=>b(14+i*28,21,13,162,col,K,3,.64))+b(-1,196,525,17,B)+b(6,3,514,4,D,K,0,.53)
 a+=loop(4,j=>b(5+485*(j%2),3+185*Math.floor(j/2),29,27,B)+bolt(19+485*(j%2),15+185*Math.floor(j/2)))
 if(code)a+=b(39,60,354,82,H,K,6)+stenc(216,99,code,55,C)+hazard(51,153,6,12,D)+b(426,32,9,147,V,K,3)+b(476,32,9,147,V,K,3)
 return at(x,y,a,s)
}
function hook(x,y,s=1){
 return at(x,y,b(-13,-70,26,79,V,K,7)+circ(0,0,35,pal.mid,K,7)+ring(0,0,14,C,5)+l('M0 37V63C-89 109 44 176 37 82',K,30)+l('M0 37V63C-89 109 44 176 37 82',pal.mid,16)+p('M20 84L37 50 49 96Z',C,K,5),s)
}
function crane(x,y,s=1,f=1){
 let a=l('M-131 0L-21 -350H23L133 0 M-78 -182H90',K,49)+l('M-131 0L-21 -350H23L133 0M-78 -182H90',pal.mid,26)+l('M-134 0L-27 -344M34 -341L131 0',C,5,.51)
 a+=truss(-243,-422,1002,64,pal.mid)+b(-70,-534,102,171,pal.mid,K,11)+light(-14,-552,9,D)+l('M-172 -429L-13 -537 423 -431 M20 -524L714 -423',K,9)
 a+=b(-233,-352,138,97,H,K,10)+hazard(-203,-310,5,11,D)+b(-46,-347,201,120,V,K,11)+b(30,-329,104,69,H,K,6)+b(39,-320,84,11,D)+bolt(-19,-305,12)
 a+=b(412,-351,84,40,pal.mid,K,7)+l('M432 -322V-174 M468 -322V-174',K,8)+hook(450,-165,.86)+light(751,-393,7,C)
 return flip(x,y,s,f,a)
}
function lighthouse(x,y){
 let a=p('M-104 481L-49 66H45L106 481Z',url('Steel'),K,11)
 a+=p('M-56 115L52 83 63 157 -67 203Z M-76 270L75 208 85 291 -87 361Z','#b86261',K,7)+p('M17 94L41 65 97 479H25Z',K,K,0,.33)
 a+=b(-47,6,91,63,D,K,8)+b(-35,18,68,35,'#ffd993')+p('M-74 6L0 -54 72 6Z',H,K,8)+l('M0 -53V-102',K,7)+b(-97,66,192,23,V,K,7)+l('M-85 72V25H-44M42 24H83V67',K,6)
 a+=glowD(0,31,151,123,.62)+loop(4,j=>b(2,j*77+121,16,28,H,K,4))+b(-66,364,82,116,H,K,8)+sealTag(-22,360,.58)
 return at(x,y,a,.93)
}
function pier(){
 let a=rail(-634,9366,435,112)
 a+=at(83,201,p('M-560 112H995L854 273H-528Z','#363454',K,11)+l('M-400 151H953','#9a505b',14)+loop(10,k=>circ(24+77*k,179,13,B,K,4))+b(205,-66,300,174,url('Steel'),K,8)+b(185,-115,339,67,H,K,9)+loop(8,k=>b(203+k*40,-101,24,27,C,K,0,.67))+l('M386 -119V-214M328 -186H436',K,8)+b(74,-51,92,154,B,K,6)+b(74,-33,91,41,'#93566a')+stenc(619,205,'NIGHT  98',29,D))
 a+=lighthouse(1227,84)+cue('Lantern',1227,114,1.39)+freight(-218,332,.95,'#615073','SEA / 3')+panel(625,304,340,135,'TIDE','H A R B O R',C,-7)
 a+=crane(2745,509,.65,-1)+freight(1685,379,.65,'#614567')+freight(1998,366,.73,'#335566','98.6')+truss(1641,505,1785,85)
 a+=l('M3132 39V471M3054 58H3194',K,19)+cable(2420,148,3132,54,97,7)+cable(3132,46,3845,70,112,7)
 a+=crane(3827,510,.97)+crane(4954,463,.57,-1)+truss(3151,430,1922,122)+panel(3910,288,348,108,'PIER 7','FREIGHT',D,-5)
 a+=b(4160,410,669,39,B,K,5)+cue('Runner',4495,428,1.15)
 a+=freight(5191,319,1,'#554474','03')+freight(5663,338,.9,'#335871','SHIP')+freight(5396,120,.91,'#854855')+lightbar(5408,110,-3,C,438)
 a+=crane(6241,511,.81,1)
 for(let j=0;j<5;j++)for(let k=0;k<(j===1?3:j===2?2:j===4?3:2);k++)a+=freight(6289+j*531+(j%2?4:0),315-k*224,1,['#374762','#964d63','#4b537c','#295c70'][(k+j*2)%4],k===0&&j===0?'HOLD':'')
 let paint=p('M-484 28L-334 -47 -414 -123 -85 -73 142 -181 83 -112 467 -167 318 -57 495 75 94 52 -145 133 -81 58 -481 161 -321 57Z','#237486',K,10)
 paint+=wave(-143,-61,3,1.03,'#6bc8ca')+at(6,-4,whale(),1.04,-12)+feather(0,0,72,412,153,C)
 a+=at(7174,244,paint,1,-5)+lightbar(6703,55,-3,C,347)+panel(7762,309,313,142,'C 09','CONTAINER',C,4)+cue('Lantern',7716,79,.73)+b(7660,84,121,11,H,K,5)+light(7716,75,11,D)
 a+=loop(11,j=>at(j*830-184,463,b(-36,0,72,71,B,K,7)+b(-53,-18,106,30,pal.mid,K,6)+b(-47,-16,94,4,C)))
 a+=loop(6,i=>cue('Ripple',584+1202*i,452,.92))
 return grp('Harbor',a+shade())
}
function icicles(x,y,w,h=1){
 let a=b(x,y,w,13,'#5d89ab',B,5)
 let k=0
 while(k<w-17){let dx=R(8,28),len=R(17,124)*h
 a+=at(x+k,y+8,p('M0 0L'+(dx*.52)+' '+len+' '+dx+' 0Z',pick(['#6990bb','#81a5c5','#59739d']),H,2)+p('M2 0L'+(dx*.54)+' '+len*.61+' '+(dx*.55)+' 0Z','#caf1ec',K,0,.48));k+=dx+R(0,10)}
 return a+b(x,y-2,w,9,'#a2ccdf')
}
function frost(){
 let a=b(-603,-298,9310,834,url('Track'))+loop(24,i=>at(-540+393*i,-118,b(0,0,364,705,url('Night'),K,11)+b(9,21,335,456,ice,K,0,.08)+b(13,21,334,471,url('dots'),K,0,.17)+b(0,177,363,14,H)+b(165,0,12,608,H)+p('M11 281L149 101V39L8 207Z M183 92V155L265 44H217Z',C,K,0,.23)))
 a+=truss(-567,1,9290,74)+loop(8,j=>at(1282*j-465,0,b(-87,-80,172,666,H,K,10)+b(-54,0,98,515,V)+b(-47,3,10,436,C,K,0,.42)+hazard(-59,283,5,18)))
 a+=loop(5,j=>at(j*204,244,circ(0,0,96,V,K,7)+circleFan(0,0,81)))
 for(let x of [581,1767,5667])a+=at(x,0,b(-89,2,176,538,url('Steel'),K,11)+loop(7,j=>b(-66,94+j*65,126,32,B,K,5)))
 a+=b(602,100,1110,443,B,K,10)+b(675,156,932,383,url('Steel'),K,9)+loop(2,i=>at(i*456+704,171,b(0,0,432,385,'#345471',K,9)+loop(13,j=>b(j*31+6,14,12,370,'#467095',K,0,.39))+b(64,100,288,95,B,K,8)+b(80,119,256,54,url('Blue'),K,6)+b(18,264,390,14,H)))
 a+=icicles(596,68,1160,.94)+panel(1129,176,574,149,'ICE BOX','COLD STORAGE',C,-4)+crystal(871,420,.7)+stenc(1380,416,'-18°',78,C)+cue('Rime',947,431,1.4)
 a+=loop(5,k=>at(2030+k*193,202,b(-49,-54,181,416,'#414873',K,8)+b(-38,-42,158,92,H,K,6)+loop(5,j=>b(-22,j*15-31,128,5,V))+stenc(43,127,'0'+(k+1),54,D)))
 a+=icicles(1943,132,985,.66)+cue('Rime',2581,415,1)
 for(let j=0;j<3;j++){
 let y=224+j*113
 a+=at(3000-j*144,y,b(0,0,2292,100,H,K,8)+b(5,0,2283,7,C)+loop(29,i=>at(38+i*78,-8,b(-32,-73,65,78,'#384969',K,6,1,9)+b(-27,-64,55,10,'#63749e')+b(-28,-25,56,10,B)))+crowd(45,-46,54,2150,.82,j===1))
 }
 a+=b(3032,61,2144,25,H,K,8)+loop(3,j=>at(3330+671*j,70,p('M-124 0H126L117 156 0 199 -116 164Z',j===1?'#90617a':'#32658c',K,9)+p('M-96 26H95V145L0 173 -96 146Z',none,C,5)+stenc(0,94,['09','ICE','88'][j],72,C)))
 a+=rail(2590,3123,407,141)+icicles(2630,392,3022,.59)+cue('Rime',3480,377,1.35)+cue('Rime',4569,421,1.1)
 a+=loop(3,j=>at(5612+j*201,130,b(0,0,187,435,url('Steel'),K,9)+b(24,0,12,381,C,K,0,.44)+b(-8,97,198,34,H,K,6)+b(-8,226,198,28,V,K,6)))
 a+=icicles(5551,108,769,.58)+crystal(5800,304,.76,D)+cue('Rime',6084,299,.95)
 a+=at(7149,214,b(-608,-178,1210,341,H,K,15,1,22)+b(-588,-157,1171,297,B,C,5)+b(-569,-141,1134,263,url('print'),K,0,.28)+loop(2,k=>at(-416+k*825,-15,b(-141,-91,285,195,K,V,7)+stenc(0,-15,k?'06':'09',123,k?C:D)+txt(0,77,k?'GUEST':'HOME',30,ice)))+crystal(-5,-40,.74)+stenc(0,80,'NINTH',49,C))
 a+=icicles(6539,15,1205,.51)+icicles(6540,361,1203,.87)+cue('Runner',7136,338,1.02)+lightbar(6270,122,-3,ice,189)+lightbar(7794,122,3,ice,188)
 a+=loop(3,k=>at(k*716+6251,460,beam(0,0,702,73)+hazard(5,13,30,14,'#6583a1')))+cue('Rime',7481,423,1.26)+cue('Rime',6762,436,.93)
 return grp('ColdStore',a+shade())
}
function circleFan(x,y,r){return at(x,y,ring(0,0,91,K,9)+loop(6,i=>at(0,0,p('M0 0Q-60 -24 -26 -79Q53 -76 9 -23Z','#6887aa',B,5),1,60*i))+circ(0,0,16,B)+loop(4,k=>ring(0,0,19+k*20,K,2)),r/100)}
function dock(){
 let a=b(-584,387,9260,173,url('Steel'))+rail(-605,9291,429,139)
 a+=p('M-619 -214H1951L1782 99 1504 216 1313 403 -499 401Z','#562f47',K,14)+p('M-621 -259H2000L1803 68 1585 135 -598 181Z','#323354',K,11)+l('M-550 144L1558 100 1821 8',C,13,.57)+loop(10,i=>at(i*216-428,52,circ(0,0,31,K)+ring(0,0,25,V,5)))
 a+=loop(6,j=>at(j*370-220,309,p('M-94 245L-54 0H58L93 245Z',url('Steel'),K,9)+b(-93,0,182,35,H,K,8)+b(-103,155,211,25,B,K,6)))
 let prop=loop(4,i=>at(0,0,p('M-30 -24C-139 -133 -45 -194 52 -199C159 -200 153 -112 38 -1Z','#9c6152',K,11)+l('M-64 -94Q-70 -164 36 -181',C,8),1,i*90))
 a+=at(817,266,prop+circ(0,0,61,'#754657',K,10)+bolt(0,0,39),1.06,17)+panel(1351,241,371,123,'DRY 05','DOCKSIDE',D,-6)+chain(274,-35,12,4,1.22)+cue('Cinder',1593,354,1.2)
 a+=crane(2011,491,.94,1)+freight(2357,320,.93,'#75465a','K O')+chain(2219,-154,16,-11,1.07)
 a+=truss(2748,454,2672,81,'#85546a')+l('M3002 0V518 M5184 0V518',K,118)+l('M3002 0V510 M5184 0V510',pal.mid,81)
 a+=loop(2,i=>at(i*2182+3002,0,b(-94,-102,189,191,V,K,8)+b(-91,303,184,126,H,K,8)+hazard(-74,325,6,17,D)+light(0,384,10,C)+bolt(0,54,18)))
 for(let k=0;k<2;k++)a+=cable(3010,21+k*23,5186,21+k*23,233,13)
 a+=loop(15,i=>{let t=i/14,y=37+925*t*(1-t);return b(3014+i*155,y,7,464-y,B)})
 a+=chain(2986,-66,18,-54,1.09,'#906570')+chain(5216,-60,18,54,1.07,'#906570')+chain(4052,-221,12,-6,.93)+hook(4097,202,.95)+rail(2993,2277,399,86)+cue('Runner',4015,468,1.13)+cue('Cinder',3461,383,.97)
 a+=b(5316,118,3136,439,url('Night'))+loop(5,j=>at(j*616+5391,-30,slats(-44,0,95,535)+chain(0,43,9,4,.95)))
 a+=truss(5344,39,3418,82)+freight(5289,359,.8,'#793e51','FIGHT')+chain(5780,124,3,0,.86)+hook(5780,246,1.2)
 a+=loop(2,k=>crowd(5904,384+k*76,62,2545,1.22,true))+glowC(7180,227,634,443,.39)
 let crest=loop(18,i=>at(0,0,p('M-12 -124L-4 -202 15 -130Z','#a6674e'),1,i*20))+circ(0,0,155,B,K,15)+ring(0,0,136,C,7)+anchor(0,9,.79,D)+p('M-87 -129L-127 -203 -43 -170 0 -243 49 -166 125 -207 90 -129Z',C,K,9)
 a+=at(7178,241,crest,.93)+panel(6659,229,373,117,'ANCHOR','DOCK UNION',C,-8)+panel(7669,229,352,117,'KING','RINGSIDE',C,8)
 a+=loop(3,j=>l('M6080 '+(303+j*77)+'Q7102 '+(353+j*71)+' 8190 '+(301+j*77),K,21)+l('M6080 '+(303+j*77)+'Q7102 '+(353+j*71)+' 8190 '+(301+j*77),j===1?'#955269':'#886b6b',10))
 for(let f of [-1,1]){let x=7179+f*849;a+=at(x,213,b(-44,0,86,342,V,K,10,1,16)+b(-61,70,122,191,'#713449',K,8,1,18)+anchor(0,167,.38,D))+cue('Cinder',x+f*60,316,.87)}
 return grp('Shipyard',a+shade())
}
function buildWall(i){
 let f=i===0?pier:i===1?frost:i===2?dock:i===3?viaduct:i===4?prism:i===5?concert:i===6?square:tower
 return b(-598,-285,9381,153,H)+f()
}
async function proof(ids){
 for(let i of ids){
  init(i);seq=1248+Math.min(i,7)*2031+257
  let pic=buildWall(i),name=route[i][0]
  fs.writeFileSync(path.join(out,name+'-layout.svg'),xml([-552,-252,9252,792],pic,.25))
  console.log(name,live.length)
 }
}

function whale(){
 return p('M-270 -38Q-81 -187 112 -73L233 -123 325 -83 244 -50 305 43 213 21 153 -14Q2 216 -228 67L-155 38 -253 15Z','#4d619c',K,15)+p('M-226 1Q-26 41 113 -36Q-40 111 -212 53Z',K)+p('M-162 -9L-104 19 -83 -17 -40 4 -17 -36 6 -20 39 -44Q-46 77 -162 -9Z','#fcc695')+p('M-153 -71L-32 -52 -101 -22Z',D,K,8)+p('M-79 89L97 48 34 142Z M-66 -95L55 -165 36 -79Z','#7199c4',K,11)+l('M114 -62L153 -40M127 -75L170 -52',C,7)+glowD(-92,-43,76,42,.36)
}


function ribbon(d,wide,col,detail=true){
 let a=l(d,K,wide+16)+l(d,pal.mid,wide)+l(d,B,wide-14)+l(d,H,wide*.57)+l(d,col,4,.54)
 if(detail)for(let k of [-1,1])a+=at(0,k*wide*.28,l(d,k<0?D:C,7,.77)+l(d,k<0?D:C,20,.17))
 return a
}
function lamp(x,y,s=1,f=1){
 return flip(x,y,s,f,l('M0 0V-307Q0 -361 72 -361H118',K,12)+l('M-2 -50V-321',pal.mid,4)+b(-19,-86,36,88,H,K,6)+b(71,-377,86,27,H,K,6)+b(82,-359,69,9,D)+glowD(123,-348,121,53,.57)+p('M84 -351L12 -71H238L145 -351Z',url('MistB'),K,0,.38))
}
function bent(x,y,s,c){
 return at(x,y,p('M-101 320L-45 138 -232 31 -232 -17H219V30L49 132 92 310Z',url('Steel'),K,11)+p('M-31 138L-171 37H159L24 139 57 289H-61Z',B)+b(-224,2,436,10,c)+b(-52,194,99,19,c,K,0,.37),s)
}
function flyover(){
 let a=b(-200,-47,400,49,H,K,6)+truss(-318,12,636,70)+b(-88,61,172,628,pal.mid,K,11)+b(-54,85,109,598,H,K,7)+loop(6,j=>b(-37,j*78+84,75,58,V,K,6))
 return a
}
function viaduct(){
 let a=''
 for(let [x,y,s] of [[-160,213,1.5],[1211,171,1.4],[2325,314,1],[3601,279,1.1],[4932,221,1.4],[6555,301,1],[8066,86,1.5]])a+=bent(x,y,s,D)
 a+=ribbon('M-789 76C722 -354 922 232 2504 301S3942 -15 5272 123S7032 538 8998 -7',83,D)
 a+=ribbon('M-730 249C657 664 740 -104 2117 163S4160 642 5257 308S6731 45 8954 297',98,C)
 a+=at(153,0,flyover())+at(1953,0,flyover())+truss(45,39,2077,46)
 a+=panel(925,171,699,188,'R 03','NORTH   RAMP',D,-3)+at(1512,146,p('M-96 -78H94V99H-96Z',H,K,12)+p('M-75 67Q-65 -8 11 -9L8 -47 78 9 6 70 10 34Q-25 30 -39 68Z',C),.96,-4)
 a+=b(511,335,16,151,H,K,5)+at(522,342,seal(false,D),1.1,-12)+lamp(461,512,.84,-1)+lamp(1813,532,.97,-1)+cue('Tail',1906,158,.94)
 a+=b(2750,18,114,476,H,K,11)+hazard(2765,241,5,11,D)+truss(2247,385,943,103)+rail(1983,1378,369,171)+lamp(2767,499,1.19)+b(2316,180,24,222,H,K,7)+at(2328,200,circ(0,0,81,B,K,8)+ring(0,0,76,C,8)+stenc(0,0,'98',66,C),.96,-10)
 let river='M2792 53Q3567 48 3950 277T5258 290Q5802 94 6121 368'
 a+=ribbon(river,116,C)
 for(let j of [0,1,2,3,4]){
 let y=j*14+33
 a+=l('M2783 '+y+'Q3567 '+(y-8)+' 3950 '+(y+223)+'T5258 '+(y+235)+'Q5802 '+(y+38)+' 6121 '+(y+313),j%2===0?C:D,3,.64)
 }
 for(let [x,y,s] of [[3130,70,.83],[3608,196,1],[4094,347,1.3],[4719,385,1.13],[5432,234,1]])a+=at(x,y,b(-43,-33,85,35,K,V,4,1,9)+b(-24,-45,52,24,H,K,6)+b(-28,-35,58,8,D)+b(-37,-17,22,8,C)+b(11,-17,21,8,C)+glowC(-15,-8,88,24,.72),s,11)
 a+=cue('Tail',3481,104,.97)+cue('Tail',4598,388,1.12)+lamp(3163,521,1.03)+lamp(4933,529,1.32,-1)+lamp(5248,530,.89,-1)
 a+=b(6081,304,95,214,H,K,11)+at(5572,-2,flyover())+at(6484,-78,flyover())+truss(5396,85,1050,91)+panel(5994,234,497,152,'EXIT 5','S K Y L I N E',C,-5)
 for(let x of [6698,7641]){
 a+=at(x,69,p('M-124 462L-35 -155H32L111 463H67L-4 -42 -74 463Z',url('Steel'),K,12)+l('M-54 128H50M-74 270H70',K,17)+l('M-104 442L-16 -87M22 -84L94 441',D,5)+light(0,-19,10,C))
 for(let f of [-1,1])for(let j=0;j<8;j++){
 let d='M'+(x+f*13)+' '+(42+16*j)+'L'+(x+f*(154+63*j))+' 422'
 a+=l(d,K,9)+l(d,j%2?C:D,3,.84)
 }}
 a+=truss(6167,401,2645,122)+rail(6180,2688,356,83)+cue('Tail',6860,399,.96)+cue('Tail',7728,399,1.07)
 a+=l('M6968 233V398M7497 202V394',K,15)+panel(7228,235,578,137,'SKYWAY','CROSS CITY',D,-4)+lamp(8199,489,1.13,-1)
 a+=rail(-610,9408,461,81)+loop(43,j=>at(-520+j*215,474,p('M0 0H191L212 64H-12Z',B,K,6)+b(2,4,174,7,pal.mid)+b(14,22,62,8,j%2?D:C)))
 return grp('SlipRoad',a+shade())
}
function lens(x,y,s){
 let a=circ(0,0,154,B,K,14)+ring(0,0,141,pal.mid,11)+ring(0,0,127,D,3)+loop(28,k=>at(0,0,b(-2,-147,4,k%7?6:17,C),1,k*360/28))
 a+=loop(8,k=>at(0,0,p('M-87 -83Q-36 -130 16 -114L48 -34 -15 -55Z',k%2?'#645798':'#9559a0',K,5),1,45*k))+circ(0,0,53,B,K,5)+ring(0,0,45,C,4)+circ(0,0,29,url('Blue'))+circ(11,-12,9,'#f3cbff')
 return at(x,y,a,s)
}
function shears(x,y,s){
 return at(x,y,p('M0 0L168 -83Q172 -38 13 11L171 84Q107 81 -7 23L-66 57 -82 27 -19 5 -79 -21 -77 -54Z',C,K,7)+ring(-104,-42,41,D,18)+ring(-106,52,41,D,18)+bolt(0,4,12),s)
}
function film(x,y,n,angle){
 return at(x,y,b(-7,-3,165*n+11,135,B,K,8)+loop(n,k=>at(k*165,0,b(6,18,153,91,url('Night'),K,5)+loop(4,j=>b(8+j*41,1,28,9,pal.mid)+b(8+j*41,118,28,9,pal.mid))+flat(79,65,.36,.36,k%2?shears(0,0,1):star(0,0,.74,D)))),1,angle)
}
function mirrorBin(x,y,s,k){
 let a=p('M-136 -230L116 -256 153 232 -116 258Z',B,K,11)+p('M-119 -215L99 -234 136 212 -100 238Z',url('Night'),k%2?C:D,6)
 a+=p('M-108 -132L-34 -215 59 -222 -105 -13Z M-90 140L111 -94 114 -44 -86 199Z M-82 207L118 -24 119 -4 -80 222Z',C,K,0,.22)
 a+=loop(4,j=>at(0,0,p('M-7 -66L0 -181 23 -111 0 -45Z',j%2?D:C,K,4,.62),.75,90*j+28+13*k))+(k%3===1?lens(0,0,.35):k%3===0?star(0,0,.44,D):at(0,0,seal(false,C),.92))
 return at(x,y,a,s,k%2?8:-3)
}
function mandala(x,y){
 let a=circ(0,0,245,H,K,11)+ring(0,0,229,D,3)+loop(16,j=>at(0,0,p('M-33 -86L-35 -167 0 -259 37 -170 27 -91 0 -142Z',j%2?'#9362ab':'#447da2',K,7)+p('M0 -224L23 -174 0 -188 -18 -163Z',j%2?C:D)+p('M-18 -162L0 -179 22 -165 0 -89Z',V,K,5)+circ(0,-164,7,C),1,22.5*j))
 a+=loop(8,j=>at(0,0,p('M-27 -59L0 -144 30 -61Z',j%2?D:C,K,7),1,j*45+11.25))+lens(0,0,.42)
 return at(x,y,a,.91)
}
function prism(){
 let a=b(-610,-270,9387,838,url('Track'))+loop(24,j=>at(j*410-543,-133,b(0,0,345,663,url('Night'),K,14)+b(317,1,23,661,pal.mid)+p('M7 443L306 65V254L9 586Z',D,K,0,.1)))+b(-594,-249,9332,299,B)
 a+=film(-623,21,10,8)+film(1057,327,9,-7)+lens(-119,234,1.8)
 a+=b(383,86,1026,455,H,K,14)+b(486,198,815,353,B,C,7)+b(876,188,16,375,V,K,7)+b(558,264,660,130,url('Track'),K,8)+shears(872,329,.83)
 a+=at(356,138,b(0,-33,1107,95,B,K,11)+hazard(26,-22,9,74,C),1,-7)+at(353,140,b(0,0,1106,79,B,K,11)+hazard(25,11,12,57,D))+panel(1240,333,236,126,'CUT','ROOM 04',C,5)
 a+=lens(1794,240,1.17)+cue('Glint',1770,239,1.24)+truss(1900,424,836,93)
 a+=film(2188,366,6,-19)+at(2550,196,record(0,0,175,C),.85)
 a+=b(2760,43,2729,486,url('Night'),K,13)+loop(11,k=>mirrorBin(2860+k*245,249,.72+Math.abs(5-k)*.096,k))
 a+=truss(2602,-9,2948,72)+truss(2817,461,2646,74)+panel(4082,377,434,83,'REFLEX','',D,-4)
 for(let x of [3157,4094,4843])a+=cue('Glint',x,239,1.1)
 a+=lens(5435,325,1.14)+film(5543,-24,7,18)+film(5563,388,6,-15)
 a+=b(6197,-56,2194,586,url('Track'),K,11)+loop(14,j=>at(7181,248,p('M-38 -64L-162 -1393 18 -1496 59 -46Z',j%2?C:D,K,0,.12),1,360*j/14))
 for(let f of [-1,1])for(let i=0;i<3;i++)a+=mirrorBin(7181+f*(383+262*i),242,i===0?.83:1.03,i)
 a+=mandala(7181,247)+cue('Prism',7181,247,1.36)+cue('Glint',6489,256,1.2)+cue('Glint',7838,210,1.1)+film(8203,0,5,38)
 return grp('CutRoom',a+shade())
}
function rig(x,y,s,f,c=C){
 return flip(x,y,s,f,l('M0 -269V-82',K,7)+b(-14,-87,28,82,B,K,6)+at(0,0,b(-66,-37,124,71,V,K,7)+p('M51 -28L93 -44V42L51 35Z',pal.mid,K,6)+b(90,-37,8,73,c)+p('M94 -38L581 -88V154L94 36Z',url('MistB'),K,0,.8)+glowC(103,0,121,68,.48),1,28))
}
function concert(){
 let a=cable(-600,41,1464,31,163,6)+cable(1432,41,3291,-36,147,7)+truss(-596,-94,2376,132)
 a+=b(-489,171,1418,378,url('Steel'),K,10)+loop(7,j=>at(-410+j*185,175,b(0,0,165,365,H,K,7)+b(9,4,7,300,pal.mid)))+speaker(139,308,.84,false)
 a+=at(957,52,b(-456,127,933,383,pal.mid,K,12)+b(-393,151,806,349,url('Steel'),K,9)+loop(3,j=>at(j*242-348,176,b(0,0,213,189,B,K,7)+b(14,14,184,142,url('Night'))+b(66,133,95,42,H,K,6)+txt(103,64,'0'+(j+1),48,D)))+b(-488,358,988,43,H,K,8)+b(-502,-25,1010,160,H,K,13)+b(-475,-3,957,118,B,C,6)+stenc(0,58,'TICKETS',99,C)+star(-357,57,.38,D)+star(357,57,.38,D))
 a+=cue('Runner',931,420,1.04)+rig(1603,99,1,1,D)+truss(1555,375,922,154)+panel(2048,301,430,163,'LIVE','ANTENNA',D,-8)
 for(let j=0;j<6;j++){
  let x=2446+j*515,y=167+Math.round(Math.sin(j*1.15)*67)
  a+=at(x,y,l('M27 -354V114M451 -422V114',K,9)+b(-16,85,514,93,H,K,7)+b(0,140,482,43,B,K,6)+loop(3,k=>at(0,-66+k*59,b(0,0,480,46,V,K,5)+crowd(9,-33,19,444,.75,true)))+rail(0,480,35,80)+b(4,150,449,7,j%2?C:D)+b(42,193,393,6,B)+b(201,166,83,44,B,K,5)+stenc(243,186,'B '+(j+1),23,D))
 }
 a+=at(3256,456,crowd(0,0,85,2397,1.22,true))+at(2584,493,crowd(0,0,82,2346,1.13,false))+truss(2581,-33,3172,70)
 for(let j of [0,2,4])a+=cue('Runner',2686+j*515,318+Math.round(Math.sin(j*1.15)*67),.69)
 a+=speaker(5634,317,.86,false)+speaker(5952,286,1.01,false)+truss(5975,33,2521,67)
 a+=rig(6276,109,1.28,1)+rig(8066,109,1.28,-1)+crowd(6098,421,102,2426,1.14,true)
 a+=at(7181,276,circ(0,0,210,B,K,13)+ring(0,0,191,pal.mid,20)+ring(0,0,179,C,5)+loop(22,j=>at(0,0,circ(0,-191,5,C),1,j*360/22))+p('M-96 -273L0 -154 97 -277',none,K,17)+at(0,0,record(0,0,148,D))+sealTag(0,0,1.13))
 for(let f of [-1,1]){
 a+=speaker(7181+f*598,298,.93,false)+speaker(7181+f*842,354,.67,false)+cue('Pulse',7181+f*358,342,.94)
 a+=at(7181+f*362,175,star(0,0,.61,C),1,f*12)
 }
 a+=beam(6034,483,2521,51)
 return grp('Antenna',a+shade())
}

function fountain(x,y){
 let jets=''
 for(let f of [-1,1])for(let j=0;j<4;j++){
 let size=R(60,120)*.01
 let d='M'+(f*(162+j*51))+' 410q'+(142*f)+' '+(-552+94*j)+' '+(f*(359-42*j))+' 4'
 jets+=l(d,B,15)+l(d,j%2?D:'#64a7d8',8,.83)+l(d,'#b0dfe2',2,.71)
 }
 // freeze statue. Weight on straight wrist, high sneaker, elbow catching opposite thigh
 let figure=p('M-26 326L-68 325 -92 314 -60 306 -55 207 -92 185 -59 132 -4 116 34 128 86 193 59 218 29 195 4 230 -27 224 -42 301Z','#272343',K,10)
 figure+=p('M-76 143L-178 102 -235 139 -267 98 -190 31 -45 68 -19 -11 22 -88 65 -58 18 99 -3 135 -55 155Z','#38466a',K,11)
 figure+=p('M-240 146L-311 145 -325 124 -270 87 -222 91Z M9 -92L26 -119 61 -114 140 -71 135 -57 28 -50Z',D,K,10)
 figure+=l('M-310 137L-237 130M26 -111L132 -67',C,7)+p('M-72 138L-160 98 -188 119 -206 80 -118 89Z M-34 109L6 -52 43 -36 6 28Z',D,K,0,.58)
 figure+=p('M-60 125L31 139 93 181 62 213 26 178 9 210 -65 190 -86 152Z',pal.mid,K,8)+p('M-83 144L-25 156 15 136 -15 183Z',C)
 figure+=p('M78 187L136 117 162 105 141 150 161 139 165 157 87 228 59 211Z','#554574',K,9)
 figure+=at(20,229,circ(0,0,38,B,K,9)+p('M-29 22L16 37 77 56 38 26 59 17 33 -12Z',D,K,6)+l('M15 -1L-11 16',C,8),1,12)
 figure+=p('M-48 202L-41 229 -51 301 -63 302Z',D)+feather(-3,66,27,205,93,D)
 return at(x,y,jets+glowD(0,175,449,317,.53)+ring(0,209,174,C,12,.82)+ring(0,209,156,D,5,.78)+loop(22,j=>at(0,209,b(-4,-193,9,19,C),1,j*360/22))+at(41,134,figure,.704)+b(-178,364,367,114,url('Steel'),K,12)+e(0,364,197,21,pal.mid,K,9)+e(0,432,674,41,B,K,11)+b(-668,440,1343,96,url('Steel'),K,9)+e(0,438,664,32,'#387498',K,7)+l('M-648 435Q-41 478 637 437',D,9)+stenc(0,493,'FREESTYLE',41,D))
}
function square(){
 let a=monoBridge(2780,108,1.18)+rail(-611,9400,438,108)+loop(8,k=>lamp(-400+k*1298,495,1.03+.19*(k%2),k%2?1:-1))
 a+=loop(2,k=>at(214+k*1333,62,b(-58,0,118,540,url('Steel'),K,10)+b(-49,36,11,420,k?C:D)+b(-85,-50,174,101,H,K,10)+b(-108,293,216,232,H,K,10)))
 a+=truss(22,32,1762,112)+b(342,175,1094,328,H,K,11)+loop(8,k=>at(380+k*132,203,b(0,0,111,339,url('Night'),K,7)+b(48,0,9,157,V)+b(0,136,111,8,H)+b(9,175,94,172,B,K,5)))
 for(let f of [-1,1]){
 let col=f<0?D:C
 a+=at(899+f*339,194,b(-347,-115,694,241,B,K,12)+b(-330,-95,660,200,H,col,5)+(f<0?wave(-278,-38,3,.61,D):star(212,0,.65,C))+stenc(-f*68,-13,f<0?'TIDE':'SKY',86,col)+stenc(-f*71,55,f<0?'COAST 03':'CITY 03',31,col),1,f*4)
 }
 a+=at(895,208,circ(0,0,119,B,K,9)+ring(0,0,103,C,8)+l('M-74 -30H71 M-72 34H74 M39 -58L79 -31 35 2 M-31 1L-77 35 -38 66',D,16),.88)
 a+=cue('Runner',870,361,1.16)+truss(1698,348,1141,148)+crowd(1666,341,44,1072,.89,true)
 a+=at(2032,68,l('M30 -126V228M351 -133V244',K,8)+panel(189,57,465,146,'JUNCTION','LINE    05',C,-5))
 a+=speaker(2913,352,.72,false)+speaker(5279,356,.77,false)+crowd(2824,400,95,2734,1.12,true)+crowd(2533,449,104,3394,1.14,false)+fountain(4082,6)
 for(let x of [3621,4543])a+=cue('Spray',x,298,1.13)
 a+=cue('Ripple',4077,452,1.2)
 a+=truss(5461,15,2693,53)+b(5494,0,41,449,V,K,9)+b(8126,0,41,464,V,K,9)+rig(5907,99,1.07,1)+rig(7957,90,1,-1)
 a+=crowd(5505,350,96,2854,1.2,true)+at(6101,39,plateTV())+dish(6614,238,.81,-1)+dish(7459,231,1.01,1)+dish(7981,217,.75,-1)
 a+=van(6028,462,'#5d4f83')+van(8115,475,'#486481',-1)+van(6806,470,'#345b70')+van(7513,465,'#935372',-1)
 a+=b(6966,7,414,135,H,K,8)+panel(7172,96,388,136,'RELAY','O B   •   05',C,-5)+loop(2,k=>cue('Pulse',6637+k*1060,345,.88))
 a+=at(7192,367,b(-89,-88,177,223,H,K,10)+speaker(0,0,.45,false))
 return grp('Confluence',a+shade())
}
function plateTV(){return at(0,0,b(-168,0,416,233,H,K,7)+b(-147,14,376,199,B,C,4)+spikes(-114,178,26,12,117,D)+sealTag(42,122,1.37))}
function transmitter(x,y,s){
 let a=l('M-96 474L-18 -8H18L98 476M-79 344H78M-51 250H54',K,23)+l('M-83 435L-11 0H9L89 439',pal.mid,8)+loop(6,j=>{let w=28+j*11;return l('M-'+w+' '+(59+j*64)+'l'+(w*2+8)+' 63h-'+(w*2+14)+'l'+(w*2+9)+' -63',V,8)})
 a+=b(-7,-86,14,139,B,K,5)+b(-45,-48,90,12,H,K,5)+light(0,-90,7,on?C:D)+loop(5,i=>at(-83,55+i*36,b(0,0,169,24,H,K,6)+b(5,6,150,9,i<2?D:C,K,0,on?.87:.26)))
 return at(x,y,a,s)
}
function core(x,y){
 let a=''
 for(let f of [-1,1]){
  a+=flip(0,0,.85,f,p('M119 122L276 57 317 -84 719 -205 636 -47 547 -33 474 66 332 203 109 216Z',url('Steel'),K,15)+p('M168 171L298 90 336 -58 670 -161 609 -76 454 -22 396 100 324 152Z',B,K,6)+l('M220 158L333 94 368 -22 643 -122',C,7)+loop(7,k=>at(459+k*37,-1-k*12,p('M-19 2L16 -11 -13 68 -50 96Z',k<3?pal.mid:V,K,7)))+p('M192 -75L385 -164 628 -250 584 -195 257 -92Z',C,K,8,.67))
 }
 a+=circ(0,0,232,K)+ring(0,0,214,V,26)+ring(0,0,198,C,6)+ring(0,0,175,pal.mid,6)+loop(32,k=>at(0,0,b(-5,-226,11,k%4===0?42:19,k%4===0?D:pal.mid,K,3),1,k*11.25))
 if(on){
  a+=circ(0,0,169,url('Night'))+ring(0,0,151,D,6)+loop(7,k=>at(k*33-98,0,b(-9,-[21,46,85,123,85,46,21][k],18,2*[21,46,85,123,85,46,21][k],C,K,0,1,8)))+glowC(0,0,308,257,.31)
 }else{
  a+=circ(0,0,167,B)+ring(0,0,153,D,3)+at(0,0,g('skewX(-12)',e(0,0,68,118,none,C,34)+e(0,0,51,96,none,D,4)+l('M-102 113L102 -113',B,37)+l('M-98 105L97 -106',D,15)))+glowD(0,0,151,177,.15)
 }
 return at(x,y,a,.9)
}
function tower(){
 let col=on?C:D,a=''
 for(let j=0;j<9;j++)a+=transmitter(-340+j*1126,131+(j%3)*60,.86+(j%3)*.07)
 a+=rail(-603,9383,456,82)
 a+=b(-610,-155,2821,687,url('Night'),K,10)+loop(6,j=>at(-431+j*481,0,slats(-144,-61,241,606)+b(-86,-44,14,512,pal.mid)))
 a+=truss(-593,26,2826,59)+at(943,36,p('M-617 505L-569 76 -420 -61H407L558 55 626 508Z',url('Steel'),K,13)+p('M-498 492V128L-343 -6H322L470 133V492Z',B,K,12)+b(-405,147,809,361,H,K,9)+loop(2,k=>at(-380+k*383,164,b(0,0,366,366,url('Night'),K,7)+b(12,0,342,7,C)+b(32,16,6,305,pal.mid)+b(305,16,5,305,pal.mid)+stenc(184,228,k?'06':'FL',122,C)))+loop(2,j=>at(-525+1017*j,154,b(0,0,55,341,H,K,6)+b(16,7,18,290,col))))
 a+=panel(917,117,625,129,'SKYLIFT','CROWN   STATION',C)+cue('Runner',917,224,1.03)
 a+=b(1652,-72,231,691,H,K,8)+loop(4,k=>at(1712,67+k*108,p('M0 59L51 0 101 59H74L49 31 21 59Z',k===0?C:pal.mid)))
 a+=truss(2145,382,867,121)+dish(2394,318,1.1,-1)+rig(2622,36,.91,1)+at(2748,205,b(-80,-319,42,712,H,K,8)+sealTag(-51,71,.78))
 a+=b(3016,-36,1913,567,url('Night'),K,13)+b(3054,37,1841,394,K,K,9)
 for(let j=0;j<6;j++){
  let x=3061+j*305
  a+=at(x,0,b(0,-8,297,543,B,K,7)+b(12,19,271,404,url('Track'),K,8)+b(27,64,244,321,H,K,4)+loop(23,k=>b(35,k*12+85,226,3,V,K,0,.6))+b(6,460,282,14,col,K,0,.35)+loop(4,k=>bolt(42+k*71,406,5)))
  if(!on)a+=at(x+150,226,seal(false,col),1.22)+at(x+150,346,txt(0,0,'NET   0'+j,26,ice))
  if(on)a+=spikes(x+56,302,14,14,169,C)+at(x+150,346,txt(0,0,'LIVE   0'+j,25,D))
  a+=cue(on?'Pulse':'Static',x+148,244,.97)
 }
 a+=truss(2857,-22,2268,65)+panel(3978,91,662,113,on?'LINKED':'NO SIGNAL','MASTER   BUS',col,-3)+rail(2859,2333,436,92)
 a+=at(5272,-9,b(-113,-125,219,685,url('Steel'),K,11)+b(-79,0,150,530,H,K,7)+loop(9,j=>b(-65,j*57,121,13,V))+sealTag(-2,241,1.13))
 a+=b(5471,444,3433,86,H,K,8)+cable(5335,-51,6132,108,192,11)+cable(5317,100,6168,214,158,6)
 for(let f of [-1,1]){
  let x=7181+f*907
  a+=transmitter(x,66,1.14)+transmitter(x+f*333,161,.75)+truss(x-240,415,481,75)
  a+=at(x,321,speaker(0,0,.73,on))+rig(x,51,.91,-f)
  if(on)a+=cue('Salute',x-f*276,137,1.31)+cue('Salute',x+f*235,226,.91)
  else a+=cue('Static',x-f*55,323,.98)
 }
 a+=loop(2,j=>crowd(5899,436+j*54,124,2673,.98,on))
 a+=b(6722,413,929,127,url('Track'),K,11)+loop(2,k=>truss(6570+781*k,382,417,97))
 a+=at(7181,254,core(0,0))+panel(7181,448,604,103,on?'ON AIR':'ZERO','',col)
 a+=cue(on?'Halo':'Null',7181,253,1.24)
 if(on)a+=cue('Runner',7178,510,1.25)+cue('Pulse',6647,374,1.52)+cue('Pulse',7717,374,1.52)
 return grp('SignalCrown',a+shade())
}

const animations=[
 ['Lantern',362,100,24,6,3.6],['Ripple',386,78,20,5,3],['Runner',452,40,24,6,2.4],
 ['Rime',454,155,24,6,4.8],['Cinder',176,238,24,6,2.6],['Tail',559,102,24,6,2.4],
 ['Glint',163,188,24,6,4],['Prism',352,352,20,5,3.5],['Pulse',188,164,20,5,2],
 ['Spray',267,225,20,5,2.5],['Static',207,144,24,6,3],['Null',352,352,24,6,4.8],
 ['Halo',352,352,20,5,2],['Salute',324,280,24,6,3.2]
].map(([key,w,h,cells,cols,seconds])=>({key,w,h,cells,cols,seconds}))
function sparkleFrame(k,t){
 const ph=T*t,a=(t=>Math.sin(t*pi)**2),dot=(x,y,r,c)=>circ(x,y,r,c)+glow(x,y,12*r,7*r,c===ice?'Cold':'Amber',.4)
 switch(k){
 case 'Lantern':{
 let q=cos(ph),s=.3+.7*Math.abs(q)
 return at(0,0,p('M0 -7L'+q*171+' -39V40L0 6Z',url('MistB'),K,0,s)+glowD(q*72,0,98,24,.39*s)+glowD(0,0,77,38,.5*s)+circ(0,0,5+4*s,'#fff2bd'))
 }
 case 'Ripple':
 return loop(9,j=>{let u=(t+j*.377)%1,x=-166+38*j+sin(T*u)*6,y=sin(j*4)*23+u*12-6
 return at(x,y,p('M-20 1L0 -2 28 0 2 3Z',j%3?ice:'#f8b186')+l('M-10 7H8',D,2),1,0,.57*a(u))})
 case 'Runner':
 return loop(22,j=>{let x=j*20-210,s=(.5+.5*cos(ph-j*.29))**5;return b(x-4,-2,10,6,'#ffc590',K,0,.21+.62*s)+glowD(x,0,14,15,.69*s)})
 case 'Rime':
 return loop(14,j=>{let u=(t+j*.237)%1,x=-138+j*17+u*48,y=39-u*48+sin(j*2.3)*17;return at(x,y,e(0,0,77,27,'#7398d1')+p('M-77 1L-44 -11 -33 -7 -19 -25 33 -19 41 -14 94 -8 53 -2 74 14 34 13 -16 25Z','#769cd3'),.7+u*.19,6*sin(u*T),a(u)*.173)})+
 loop(23,j=>{let u=(t+j*.17)%1;return circ(-203+16*j+u*36,61-117*u,1+j%3,ice,K,0,.81*a(u))})
 case 'Cinder':
 return loop(19,j=>{let u=(t+j*.26)%1;return at(-46+4*j+22*u+10*sin(u*7+j),93-u*193,dot(0,0,1+j%3,j%3?A:ice)+p('M-2 2L0 15 2 -2Z',A),.68+u*.25,16*cos(u*3+j),.81*a(u))})
 case 'Tail':
 return loop(3,j=>{let u=(t+j*.41)%1;return at((u-.5)*342,j*15-15,p('M-96 1L-54 -1 0 -2 6 1 -2 3Z',j===1?'#ffc486':'#fb7e95')+dot(0,0,3.4,A)+glow(0,0,57,13,'Rose',.66),1,-3,.94*a(u))})
 case 'Glint':
 return loop(4,j=>{let u=(t+.24*j)%1;return at(-54+j*32+u*12,61-u*120,sparkle(0,0,1.07,D)+glowD(0,0,27,28,.71)+circ(0,0,4,'#fbedfa'),.22+a(u)**4*.86,-7,.97*a(u)**2)})
 case 'Prism':
 case 'Null':
 case 'Halo':{
 let u=k==='Prism',m=k==='Null',h=m?3:u?8:12,col=m?'#d797de':u?'#95cdf1':'#ffe199'
 return loop(h,j=>{let z=sin(ph+j)**2
 return at(0,0,p('M-18 -143L0 -164 18 -142 0 -152Z',col)+glow(0,-152,21,18,m?'Rose':u?'Cold':'Amber',.7)+circ(0,-152,4,'#ffefd2'),1,j*360/h+t*360/h,.37+.42*z)})+
 loop(3,j=>{let z=(t+j/3)%1;return ring(0,0,(m?1-z:z)*28+107,col,m?2:4,a(z)*.38)})
 }
 case 'Pulse':
 return loop(13,j=>{let level=(sin(j*78+ph*2)+cos(j+ph*3)+sin(ph)+3)/6,ht=15+115*level,x=13*j-77;return at(x,68,b(-4,-ht,8,ht,j%4?gold:'#8accf1',K,0,.73)+b(-4,-ht-7,8,4,'#ffc998')+glowD(0,-ht,11,10,.39))})
 case 'Spray':
 return loop(24,j=>{let u=(t+j*.336)%1,angle=j*42,dx=sin(angle)*105,y=94-4*u*(1-u)*(127+63*cos(j));return at(dx*u,y,p('M-3 1L0 -9 3 1 0 5Z','#b2ecea')+circ(0,0,2,ice),.97,17*dx/100,.75*a(u))})+glowD(0,74,116,29,.18+.16*sin(ph))
 case 'Static':
 return loop(7,j=>{let z=(t+.169*j)%1;return at(sin(j*16)*22,z*120-60,b(-61,0,122,3+j%2,'#cb94ea')+b(-49,7,38,2,ice),1,0,.37*a(z)**4)})
 case 'Salute':
 return loop(3,j=>{
 let u=(t+.31*j)%1,x=[-52,2,58][j],y=[-8,18,-27][j],radius=Math.pow(u,.68)*[64,79,56][j]
 let c=j===1?ice:j===0?'#ffdb95':'#ffa3d3'
 return at(x,y,glow(0,0,46,49,'Amber',.37*(1-u))+loop(15,k=>{let r=radius*(1-(k%3)*.073),v=k*T/15+j
 return at(r*sin(v),-r*cos(v)+u*u*24,p('M-2 2L0 -9 2 2 0 10Z',c)+circ(0,0,2.8,c),.57+.83*(1-u),v*180/pi)}),1,0,Math.min(1,u*17)*(1-u**2))
 })
 }
 throw Error(k)
}
async function loops(){
 for(let o of animations){
 const {key,w,h,cells,cols}=o
 init(({Lantern:0,Ripple:0,Runner:2,Rime:1,Cinder:2,Tail:3,Glint:4,Prism:4,Pulse:5,Spray:6,Static:7,Null:7,Halo:8,Salute:8})[key])
 let sheet=loop(cells,k=>grp('Frame'+k,at((k%cols)*(w+4)+w/2+2,Math.floor(k/cols)*(h+4)+h/2+2,sparkleFrame(key,k/cells))))
 let svg=xml([0,0,(w+4)*cols,Math.ceil(cells/cols)*(h+4)],sheet)
 fs.writeFileSync(path.join(plates,key+'.svg'),svg)
 await sharp(Buffer.from(svg)).png().toFile(path.join(renders,key+'.png'))
 console.log('Cycle '+key)
 }
}
function pack(){
 let runs=route.map(r=>JSON.parse(fs.readFileSync(path.join(src,r[0]+'.json'))))
 for(let run of runs){
 if(run.live.length<3||!run.live.every(k=>animations.some(a=>a.key===k.key)))throw Error('Invalid cues '+run.n)
 for(let f of run.frames)if(!fs.existsSync(path.join(renders,run.n+'_'+f.name+'.png')))throw Error(f.name)
 }
 let layers=Object.fromEntries(animations.map(v=>[v.key,{...v,ppu:108,file:'源件/烘焙/'+v.key+'.png'}]))
 fs.writeFileSync(path.join(src,'reel.js'),'window.Reel='+JSON.stringify({runs,layers,route})+';\n')
 fs.writeFileSync(path.join(src,'routes.json'),JSON.stringify({runs,details:animations},null,2))
 console.log('Ready: '+runs.length+' routes / '+animations.length+' cycles')
}


if(require.main===module)execute().catch(e=>{console.error(e);process.exitCode=1})
