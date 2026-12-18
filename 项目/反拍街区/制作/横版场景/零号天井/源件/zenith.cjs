// BACKBEAT · 全城开麦 · 零号天井. Editable artwork units = 1/108 world. Run offline with Node + sharp.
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



const opacity=(a,v)=>g('translate(0 0)',a,v)
const C='#9ab5ea',D='#da738c',pal={sky:['#080818','#28203f','#594269','#91617a','#373455'],mid:'#393663'}
const snow='#f2dfff',te='#6eddd3',hot='#fcb876',steel='#302c50',purple='#6b598c'
const twin=(fn,x=960,y=0)=>at(x,y,fn(1))+flip(x,y,1,-1,fn(-1))
const trial=process.argv.includes('trial'),scenes=['ZeroCourt','ZeroRift','ZeroCourtLive']
const platesById={},drawJobs=[],flights=[30,78,92]
const old=require('../../全城开麦/源件/routes.json').details
let lit=false
function plate(id,box,data) {
 if(box[2]%4||box[3]%4)throw Error('box '+id)
 platesById[id]={id,box}
 let orig=xml(box,grp(id,data))
 fs.writeFileSync(path.join(plates,'ZC_'+id+'.svg'),orig)
 drawJobs.push(()=>sharp(Buffer.from(orig)).png().toFile(path.join(renders,'ZC_'+id+'.png')))
}
const ly=(x,y,h,c,op=1)=>at(x,y,b(-1,-h,2,h,c)+sparkle(0,-h,.31,c)+glow(0,-h,10,12,'Amber',.5),1,0,op)
const wline=(d,w,c,o=1)=>l(d,K,w+8,o)+l(d,c,w,o)
const gradSky=(id,colors)=>'<defs>'+grad(id,colors)+'</defs>'
const strip=(x,y,w,h,c)=>p('M'+x+' '+y+'l'+w+' '+(-h)+' -'+w*.48+' '+h*.65+' '+w*.11+' 1 -'+w*.58+' '+h*.49+'Z',c)
function sky(isLive){
 seq=30838
 let a=gradSky('Day',['#242153','#804885','#e87991','#ffca80','#fac680','#a3758f'])
 a+=b(-561,-262,3052,820,url(isLive?'Day':'Sky'))
 a+=loop(186,i=>circ(R(-81,2002),R(-190,290),i%11?1.6:3,ice,K,0,rand()*.54))
 a+=at(960,213,glow(0,0,825,545,isLive?'Amber':'Rose',isLive?.76:.59)+loop(61,k=>at(0,0,p('M-6 -132L'+R(-43,12)+' -1220 '+R(30,170)+' -1446 9 -152Z',k%3===0?gold:lilac,K,0,.03+rand()*.095),1,k*360/61)))
 // The dark disk and its thin corona stay behind the machinery and the city.
 const disk=isLive?'#ffdc9f':'#161127'
 let sun=circ(0,0,168,disk,isLive?gold:'#e496b7',4)+ring(0,0,174,isLive?'#f7c593':'#b073aa',2,.54)
 sun+=loop(9,j=>{let h=j*15+27,w=Math.sqrt(168**2-h**2);return b(-w,h,w*2,2+1.03*j,isLive?'#ef9385':'#31203a',K,0,.67)})
 if(!isLive)sun+=p('M-162 -29Q-149 -145 0 -167Q-144 -132 -162 -29Z','#de93b2')+circ(122,-115,7,'#da93b3')+glow(124,-111,70,57,'Rose',.45)
 a+=at(960,223,sun,trial?1.38:1.055)
 for(let f of [-1,1])a+=flip(960,260,1,f,loop(27,k=>at(R(17,864),R(-217,143),strip(0,0,R(80,459),R(10,61),pick([ice,D,purple,'#392d53'])),1,R(-11,9),.12+.34*rand())))
 a+=b(-566,-264,3080,845,url('hatch'),K,0,.14)
 for(let j=0;j<2;j++)for(let x=-566;x<2480;){
  let w=R(13,47),h=R(21,89)+j*6,y=315+j*39-h+sin(x*.013)*17,c=j?'#292443':'#423659'
  a+=at(x,y,b(0,0,w,h+102,c)+b(4,-5,w*.56,8,c)+b(3,3,4,h,ice,K,0,.08)+(rand()>.67?b(6,-22,2,26,c):''),1,0,isLive?.48:j?.82:.57)
  x+=w+2
 }
 return a
}
function building(x,y,w,h,depth){
 let c1=pick(['#231f40','#1c1c3b','#292349','#31284c','#33254a']),c2=pick(['#43325b','#3c335c','#42345b']),side=R(9,24),face=R(4,15),glints=''
 let a=p('M0 0L'+side+' -'+face+'H'+(side+w)+'L'+w+' 0V'+h+'H0Z',c2,B,2)+b(0,1,w,h,c1)+p('M'+w+' 0l'+side+' -'+face+'v'+h+'l-'+side+' '+face+'Z',B)
 a+=b(0,0,w,2,'#8b6e97',K,0,.36)+b(w-9,0,6,h,K,K,0,.26)
 if(w>40&&rand()>.5)a+=b(10,-17,19,13,B,K,2)+b(18,-31,2,21,H)
 for(let l1=6;l1<w-6;l1+=9)for(let v=10;v<Math.min(h,495-y);v+=12){
 let nc=x<814?te:x>1170?'#e199f2':hot
 a+=b(l1,v,5,6,rand()>.87?'#746180':B,K,0,.54)
 if(rand()>.42)glints+=b(l1,v,5,6,pick([nc,gold,'#ffe9be',hot,ice]),K,0,.84)
 }
 if(rand()>.58){a+=b(5,-37,3,34,B);glints+=light(6,-40,3,norm(x))}
 const br=x<740?0:x>1160?2:1
 lamps[br]+=at(x,y,glints,1,0,depth===0?.66:1)
 return at(x,y,a,1,0,depth===0?.91:1)
}
const norm=x=>x<864?te:'#e897ee',lamps=['','','']
function skyline(){
 seq=8598
 let a=b(-566,332,3098,225,'#252443')+loop(69,k=>b(R(-530,2390),R(334,490),R(12,138),2,ice,K,0,.18))
 for(let j=0;j<3;j++)for(let x=-557;x<2490;){
  let w=R(24+8*j,63+16*j),y=R(287+36*j,339+49*j)+Math.floor(42*sin(.0085*x+j*.84)),h=536-y
  a+=building(x,y,w,h,j);x+=w+14
 }
 // West harbour, spillway and cargo booms.
 a+=at(315,335,b(-220,-12,451,61,'#2c3656',B,3)+loop(34,k=>b(R(-195,176),R(-7,47),R(5,44),2,'#667197',K,0,.5))+p('M-134 -31L44 -25 127 -49 111 -11 61 -3H-99Z',H,K,4)+b(-94,-67,44,34,H)+b(-89,-62,30,6,'#5e5b79')+b(-81,-91,6,32,H)+b(-20,-52,94,22,B))
 for(let [x,y,s] of [[420,400,.93],[597,382,.62],[257,390,.54]]){
 let m=p('M-82 7L-36 -187H21L69 0 39 6 -7 -150 -24 -143 -58 1Z',H,B,6)+truss(-24,-212,48,99,steel)+at(-165,-192,truss(0,-8,252,25,'#554469'),1,-11)+l('M-158 -192L-16 -261 85 -239M-142 -173V-107M-134 -174V-107',B,5)+b(-21,-258,12,78,B)+b(-151,-117,34,22,H,K,4)+b(-35,-185,69,42,steel,K,7)+hazard(-27,-174,5,7,'#83637e')
 a+=at(x,y,m,s)
 lamps[0]+=at(x,y,light(-13,-266,5,te)+l('M-159 -196L77 -240',te,4)+b(-26,-179,57,6,gold),s)
 }
 // East glass mast and two lanes of elevated track.
 for(let [x,y,s] of [[1540,385,1],[1689,378,.67],[1363,381,.57]]){
 let mast=p('M-73 11L-32 -132 -43 -198 0 -298 45 -198 31 -127 68 0Z','#493a69',B,6)+p('M0 -289L6 -142 -39 -196Z',purple)+p('M4 -156L43 -195 31 -130 63 4H0Z',H)+b(-3,-355,6,75,B)+e(0,-161,77,18,none,B,13)+e(0,-161,77,18,none,'#7c608e',3)
 a+=at(x,y,mast,s)
 lamps[2]+=at(x,y,light(0,-352,4,hot)+e(0,-161,77,18,none,'#f3a1ec',5)+p('M0 -269L-20 -202 2 -163 23 -204Z',gold)+l('M28 -134L60 12 M-21 -137L-50 12','#cf94f6',4),s)
 }
 let rail='M1060 493C1190 382 1292 370 1644 335Q1896 316 1993 241'
 a+=loop(7,k=>b(1290+k*113,354-k*9,21,165,H,K,6))+wline(rail,37,'#40305a')+l(rail,B,23)
 lamps[2]+=l(rail,'#ffc593',5)+'<g stroke-dasharray="18 24">'+l(rail,'#fa78c0',11,.84)+'</g>'
 for(let d of [-1,1]){
 let rd='M'+(960+d*194)+' 517L'+(960+d*115)+' 367L'+(960+d*78)+' 314L'+(960+d*42)+' 302L960 301'
 a+=wline(rd,29,'#343054')+l(rd,B,19)+at(960,308,beam(-89,-9,178,33))
 lamps[1]+=l(rd,gold,3)+loop(11,k=>at(960+d*(80+11*k),313+18*k,b(1,0,4,9,k%2?gold:te)))
 }
 return a+b(-581,250,3120,291,url('Fade'),K,0,.92)
}


function holder(){return twin(f=>at(546,212,at(0,0,l('M-53 -182Q212 -263 230 -33V100Q205 212 84 211',K,44)+l('M-53 -182Q212 -263 230 -33V100Q205 212 84 211',steel,25)+l('M-53 -182Q212 -263 230 -33V100Q205 212 84 211',purple,5))+at(243,-301,truss(-45,0,78,526),1,17)+at(158,207,beam(-127,-29,374,72,purple)+bolt(34,-10,8,purple))+cable(183,-142,-32,203,132,7,H)+cable(117,73,-73,165,20,6,K)))}
function gantry(){
 let a=twin(f=>at(806,0,p('M-75 471L-15 -264H121L107 27 41 184 143 489Z',url('Nickel'),K,14)+p('M-100 529L29 -262H76L-5 545Z',H,K,9)+l('M-72 427L7 -214',purple,8)+loop(9,k=>at(-20-k*10,-180+k*80,p('M-22 59L-20 6 18 4 8 60Z',V,K,6)+b(-11,16,24,9,B))),1,-3))
 a+=twin(f=>at(751,292,p('M-107 -32L-46 -75H120L161 -53V204H-101Z',url('Track'),K,13)+truss(-99,-48,240,79)+b(-102,21,244,212,url('Steel'),K,8)+loop(2,k=>at(-43+112*k,95,circ(0,0,59,H,K,6)+circ(0,0,48,url('Disc'),K,7)+ring(0,0,35,purple,3)+circ(0,0,21,H,K,5)))+b(-119,174,277,46,V,K,7)))
 a+=twin(f=>l('M834 293Q699 302 636 419M813 318Q623 348 509 518',B,12)+cable(777,211,461,369,79,5,H))
 return a
}
function lift(){
 let a=b(-84,-247,1596,747,url('Track'),B,12)
 a+=loop(11,k=>beam(-54,-213+k*68,1572,66,V))+b(-33,142,1496,33,K)+b(-75,225,1655,146,H,K,10)
 a+=b(-59,257,1491,81,K)+loop(17,k=>p('M'+(5+74*k)+' 268l-36 28 36 30h32l-37 -30 37 -28Z',C,K,0,.38))+b(-76,112,433,318,B,K,14)
 a+=at(0,268,p('M0 -101A101 101 0 0 1 0 101L0 71A71 71 0 0 0 0 -71Z',purple,K,5)+p('M0 -64A63 63 0 0 1 0 64L0 45A45 45 0 0 0 0 -45Z',C)+l('M0 -44L24 -14 9 -14 9 32H0',D,9)+b(131,-71,151,144,K,V,7)+stenc(207,-1,'0',102,purple))+hazard(135,365,6,14,purple)+b(-72,420,1509,73,url('Steel'),K,9)
 return a
}
function boom(){
 // A cantilever with a heavy elbow and ceramic insulators.
 let a=p('M-452 -241H273L351 -19 132 168 16 275 -246 201 -168 128 -417 56Z',url('Track'),K,16)
 a+=p('M-508 -284L-192 -114 217 -34 128 113 -71 210 -93 144 -261 90 -497 -87Z',url('Steel'),K,11)
 a+=at(-259,-128,truss(-224,-49,502,107,'#705782')+b(-167,52,347,14,purple,K,4),1,18)
 a+=p('M-212 -91L72 -7 94 109 -218 47 -348 -11Z',B,K,10)+l('M-327 -27L41 68','#8f79b7',6)
 a+=loop(9,j=>at(-207+j*29,-68+j*8,p('M-12 0L9 4 11 59 -16 50Z',steel,K,4)+b(-9,37,18,8,j%3===0?D:purple),1,23))
 a+=p('M-29 -109L114 -148 258 -104 382 70 261 128 84 89Z',url('Steel'),K,12)+p('M30 -99L119 -124 242 -91 314 26 22 -31Z',H,K,6)+p('M90 -81L232 -54 263 -16 107 -45Z',purple)
 a+=at(174,82,circ(0,0,103,url('Steel'),K,13)+circ(0,0,82,B,K,6)+ring(0,0,68,purple,5)+loop(12,k=>at(0,0,bolt(0,-82,7,purple),1,k*30))+seal(0,'#9776a2'))
 a+=at(327,31,truss(-43,-52,384,100,purple)+b(-58,29,369,34,url('Nickel'),K,8)+b(3,33,255,7,C,K,0,.49)+b(246,-68,83,124,purple,K,7)+loop(5,i=>b(239+20*i,-65,16,120,H,K,6)),1,16)
 a+=l('M-245 64Q46 389 215 184Q321 335 580 155',K,10)+l('M-252 66Q-42 374 172 179 M190 160Q469 339 563 147',V,6)
 a+=p('M218 123L112 220 204 178 291 154Z',purple,K,7)+hazard(-191,87,7,16,'#8c6280')
 return a
}
function arc(r,a,b,reverse=false){
 let s=sin(a)*r,t=-cos(a)*r
 return (reverse?'L':'M')+s+' '+t+'A'+r+' '+r+' 0 0 '+(reverse?0:1)+' '+sin(b)*r+' '+(-cos(b)*r)
}
function petal(){
 let a=''
 const band=(r,w,phi,c,s=K,z=4)=>p(arc(r,-phi,phi)+arc(r-w,phi,-phi,true)+'Z',c,s,z)
 a+=band(233,71,.375,url('Steel'),K,9)+band(219,19,.37,B,K,5)+band(209,6,.34,purple,K,0)
 a+=band(188,18,.368,'#775375',K,5)+band(178,4,.33,D,K,0)
 a+=loop(5,i=>at(0,0,b(-6,-227,13,24,i===2?C:'#5f527c',K,4),1,(i-2)*8.2))
 a+=loop(2,i=>bolt((i?1:-1)*52,-188,6,'#b18cb6'))+p('M-34 -227L-18 -247H18L34 -227 13 -208 -13 -208Z',V,K,5)+b(-5,-240,10,26,C)
 return a
}
function transmitter(){
 let a=circ(0,0,168,url('Disc'),K,10)+circ(0,0,146,'#161528',K,8)+ring(0,0,136,purple,4)+ring(0,0,115,V,4)
 a+=loop(27,k=>at(0,0,b(-3,-132,6,k%3?9:22,purple),1,k*360/27))
 a+=at(0,3,e(0,0,59,89,none,'#bcaada',23),1,18)+l('M-108 81L103 -83',K,40)+l('M-109 86L108 -87',D,20)
 return a
}
function fenceLine(){
 let a=twin(f=>p('M181 525L313 448 498 423 623 441 783 414 1340 411 1577 507V554H203Z',url('Track'),K,10)+at(417,482,truss(-120,-27,573,70,'#484167')+b(-111,-29,483,9,purple,K,4),1,-4))
 a+=b(-559,462,3040,82,B,K,8)+loop(42,i=>at(-541+75*i,469,p('M-21 -3L-12 -15H17L25 4V50H-24Z',H,K,5)+b(-10,-5,21,5,purple)+bolt(0,25,5)))
 a+=b(-577,509,3142,16,B,K,7)+b(-574,513,3092,6,'#625278')
 a+=at(960,470,p('M-490 57L-358 -8 -182 -29H183L359 -7 490 57Z',url('Steel'),K,10)+b(-215,-25,430,64,B,K,6)+stenc(0,6,'ZERO  /  00',37,'#9c83b0'))
 return a
}
function floor(){
 seq=96
 let a=b(-579,516,3070,497,url('Floor'))+b(-598,523,3142,33,B)+b(-580,549,3171,7,'#675482')
 a+=p('M91 551H1838V919H82Z','#292746')+b(85,554,1749,360,url('Pool'),K,0,.26)
 for(let j=-4;j<5;j++){
 let x=960+j*227,dx=44*j
 a+=l('M'+x+' 554l'+dx+' 366',B,4,.47)+l('M'+(x+4)+' 554l'+dx+' 366',ice,1,.22)
 }
 let q=loop(3,j=>ring(0,0,288+j*33,purple,j===1?8:2))+loop(64,k=>at(0,0,b(-3,-342,6,k%8?14:43,ice),1,k*5.625))
 q+=loop(2,k=>at(0,0,e(0,0,171-k*37,202-k*39,none,ice,9),1,16))+l('M-208 153L196 -164',V,38)+l('M-208 153L196 -164',ice,17)
 a+=flat(960,735,1.21,.421,opacity(q,trial?.29:.124))
 a+=twin(f=>p('M415 716L635 588 852 590 855 891H653Z',B,K,0,.14)+l('M182 582H611L671 613H838 M137 889H667L713 861H838',purple,3,.31)+b(873,550,677,391,B,K,0,.82)+b(874,551,6,369,ice,K,0,.52)+l('M812 565H857V586M811 899H858V878',C,5,.45)+loop(11,k=>p('M892 '+(561+32*k)+'l47 10 0 14 -47 -10Z',purple,K,0,.65)))
 a+=loop(12,j=>at(155+146*j,573,loop(2,i=>at(0,i*327,b(-37,-6,77,14,H,K,2,.43)+bolt(-27,1,4)+bolt(23,1,4)))))
 a+=loop(373,j=>at(R(104,1810),R(570,902),strip(0,0,R(11,72),R(3,7),pick([K,B,ice])),1,0,.08*rand()))
 a+=b(-565,919,3068,11,H)+b(-566,919,3124,4,purple)+b(-570,929,3115,128,B)
 return a
}
function edge(){
 let a=b(-564,949,3096,403,K)+b(-565,956,3101,10,V)
 a+=loop(23,k=>at(-521+k*139,978,p('M-61 0H61L56 194 -52 107Z',url('Track'),K,6)+b(-55,7,110,47,B,K,5)+loop(7,j=>b(-50+j*15,29-(j%4)*3,9,13+(j%4)*3,V))))
 a+=twin(f=>at(390,1032,beam(-45,-94,122,196,V)+b(-21,-72,75,97,H,K,8)+hazard(-11,-52,3,14,purple)+bolt(13,-10,12,purple)+cable(62,2,434,38,112,15,V)+cable(52,5,612,-4,96,18,B)+l('M83 11Q233 149 558 -7',purple,5)))
 a+=at(960,1060,p('M-219 72L-134 -86H132L217 78Z',H,K,10)+truss(-103,-64,207,90,V)+p('M-87 -69L-44 -111 58 -109 95 -68 71 10 -70 8Z',url('Steel'),K,9)+seal(false,purple))
 return a
}


function liveCrest(){
 let a=glow(0,0,389,352,'Amber',.82)+twin(f=>p('M80 -3L142 -68 296 -97 256 -43 267 -47 215 -3 231 -4 151 58 66 72Z',url('Nickel'),K,9)+p('M114 -3L165 -49 272 -74 219 -35 165 -17 145 2Z',gold)+l('M110 36L191 7 226 -25',te,7),0,0)
 a+=circ(0,0,128,url('Night'),K,12)+ring(0,0,118,te,5)+ring(0,0,105,gold,3)+loop(11,j=>{let w=[11,23,45,33,54,85,54,33,45,23,11][j];return b((j-5)*16-5,-w,11,w*2,gold,K,0,1,5)})
 return a
}
function crowd(){
 seq=3366
 return loop(90,k=>{
 let x=-139+k*25,y=R(433,479),lr=R(-28,24)
 return at(x,y,p('M-22 6Q0 -15 23 8L42 70H-29Z',H)+circ(0,-13,14,H)+at(8,10,b(0,-44,10,67,B)+b(0,-64,9,38,pick([te,gold,'#ffa3de']))+glow(5,-45,25,23,'Amber',.34),1,lr),rand()*.57+.61)
 })
}
function platesAll(){
 plate('Dusk',[-552,-252,3024,800],sky(false))
 plate('Sunrise',[-552,-252,3024,800],sky(true))
 plate('Skyline',[-552,-10,3024,552],skyline())
 plate('Harbor',[-171,80,948,468],lamps[0])
 plate('Downtown',[695,80,564,468],lamps[1])
 plate('Uptown',[1150,12,1024,536],lamps[2])
 plate('Harness',[-176,-252,2272,748],holder())
 plate('Gantry',[-552,-252,3024,800],gantry())
 plate('Blast',[-200,-210,2320,716],at(960,236,loop(59,k=>at(0,0,p('M-2 -174L'+R(-43,32)+' -'+R(392,1005)+' 12 -324 10 -217Z',pick([C,D,lilac]),K,0,.13+.28*rand()),1,64+R(0,38)+(k%2===0?180:0)))))
 plate('Crane',[-538,-319,1272,680],boom())
 plate('Shutter',[0,-254,1488,768],lift())
 plate('Core',[-181,-182,364,364],transmitter())
 plate('Fin',[-114,-257,228,132],petal())
 plate('Stress',[-361,-259,724,516],glow(0,0,342,241,'Rose',.58)+loop(8,i=>at(0,0,l('M-4 -40L13 -78 -3 -89 7 -127 -22 -180 11 -214 -3 -254','#ffbac6',6)+l('M-4 -82L-19 -101 -15 -120 -63 -170','#df84be',3),1,22.5+i*45)))
 plate('Shard',[-43,-40,96,72],p('M-30 -13L12 -33 33 -8 6 28 -23 20Z',url('Steel'),K,7)+p('M-31 -14L13 -34 -4 -5Z',D))
 plate('Rails',[-552,381,3024,168],fenceLine())
 plate('Floor',[-552,500,3024,500],floor())
 plate('FloorLive',[-516,-201,1032,404],flat(0,0,1.21,.421,circ(0,0,248,'#302b46')+ring(0,0,221,gold,6,.5)+ring(0,0,297,te,4,.65)+loop(9,j=>{let h=[28,52,110,82,155,82,110,52,28][j];return b((j-4)*39-10,-h,23,2*h,gold,K,0,.71,8)})))
 plate('Lower',[-552,912,3024,424],edge())
 plate('OnAir',[-334,-248,668,496],liveCrest())
 plate('Fans',[-230,302,2396,256],crowd())
 plate('Console',[-330,-48,660,96],p('M-296 34L-223 -29 229 -29 304 34Z',B,K,6)+stenc(0,1,'ON   AIR',46,gold)+twin(f=>hazard(131,-10,4,15,te),0,0))
 plate('Output',[-968,-80,1936,140],twin(f=>b(167,-27,147,4,te)+b(486,-27,381,4,te)+loop(46,k=>k<10||k>20?b(174+k*15,-64,9,22+11*cos(k),k%4?gold:te):''),0,0)+circ(0,0,49,B,K,8)+seal(true,gold))
 plate('Razor',[-270,-72,568,152],loop(11,k=>at(R(-249,47),R(-44,43),strip(0,0,R(119,210),R(8,25),k%2?ice:'#ca84b8'),1,-3,rand()*.29+.12)))
}
const layer=[['Sky',0],['Streetwall',0],['Ambient',0],['Ground',0],['Rim',0],['WingL',0],['WingR',0]]

const dust={key:'ZC_Corona',w:296,h:244,cells:28,cols:7,seconds:3.5}
async function drawCorona(){
 initDust()
 function initDust(){
  const {key,w,h,cells,cols}=dust,box=[0,0,(w+4)*cols,(h+4)*Math.ceil(cells/cols)]
  let data=loop(cells,index=>{
   let phase=index/cells
   let motes=loop(26,j=>{
    let u=(phase+j*.18397)%1,r=97+28*(1-u),z=sin(pi*u)**2,dir=(j%2)*pi
    let phi=dir-.86+((j*.723)%1)*1.55+u*.21
    let x=cos(phi)*r,y=sin(phi)*r*.87
    let obj=p('M-1 -1L5 -1 11 0 2 1 -1 1Z',j%3?C:D)+circ(0,0,1.55,snow)
    return at(x,y,obj,.6+.46*z,phi*180/pi,z*.73)
   })
   let ringlight=loop(3,j=>{
    let theta=(j/3+phase)*T,x=cos(theta)*97,y=sin(theta)*97
    return at(x,y,glow(0,0,19,8,'Rose',.63)+p('M-13 1L-1 -2 13 0 0 1Z','#e59bbe')+circ(0,0,1.93,'#fad6ec'),1,theta*180/pi+90,.81)
   })
   return grp('Dust'+index,at(2+index%cols*(w+4)+w*.5,2+Math.floor(index/cols)*(h+4)+h*.5,motes+ringlight))
  })
  fs.writeFileSync(path.join(plates,key+'.svg'),xml(box,data))
 }
 await sharp(path.join(plates,dust.key+'.svg')).png().toFile(path.join(renders,dust.key+'.png'))
}

const idlist=['Null','Pulse','Salute','Halo','Runner','Static']
let allDetails=old.filter(o=>idlist.includes(o.key)).concat(dust)
function rig(n,k){
 let parts=[]
 // key = frame index, pivot x/y, clockwise degrees, uniform scale, opacity
 const put=(id,layer,sort,keys,flip=false)=>{
  if(keys.length===0)throw Error(id)
  let name='P'+String(parts.length).padStart(2,'0')+'_'+id
  parts.push({id,name,layer,sort,flip,keys:keys.map(([f,x=0,y=0,r=0,s=1,a=1])=>({f,x,y,r,s,a}))})
 }
 const keep=(id,layer,sort,x=0,y=0,r=0,s=1,a=1,flip=false)=>put(id,layer,sort,[[0,x,y,r,s,a]],flip)
 const rise=(id,layer,sort,x,y,s,d,e)=>put(id,layer,sort,[[0,x,y,0,s,0],[d,x,y,0,s,0],[e,x,y,0,s,1]])
 const slide=(id,layer,sort,start,peak,end)=>{
  if(k===0) put(id,layer,sort,[start])
  if(k===1) put(id,layer,sort,[start,...peak,end])
  if(k===2) put(id,layer,sort,[[0,...end.slice(1)]])
 }
 keep('Dusk','Sky',-224)
 if(k===2)rise('Sunrise','Sky',-223,0,0,1,2,61)
 keep('Skyline','Sky',-222)
 if(k===2){
  rise('Downtown','Sky',-221,0,0,1,2,21)
  rise('Harbor','Sky',-221,0,0,1,18,36)
  rise('Uptown','Sky',-221,0,0,1,33,54)
  for(let [x,y,s,d] of [[527,178,1.14,27],[1370,152,1.22,44],[263,252,.89,45],[1660,250,.85,53]])rise('Salute','Ambient',-220,x,y,s,d,d+20)
 }
 if(k!==2){
  keep('Static','Ambient',-219,968,208,0,1.1,.52)
  keep('Static','Ambient',-219,871,236,180,.65,.59)
 }
 keep('Harness','Streetwall',-218)
 keep('Gantry','Streetwall',-217)
 for(let side of [-1,1]){
  let flip=side>0,x=960+side*790
  if(k<2)put('Crane','Streetwall',-215,k===0?[[0,x,36]]:[[0,x,36],[9,x+5*side,37],[19,x-22*side,60,side*-2],[28,x+80*side,8,side*7],[51,x+280*side,-144,side*12],[69,x+344*side,-166,side*16],[78,x+332*side,-165,side*15]],flip)
  else put('Crane','Streetwall',-215,[[0,x+332*side,-165,side*15],[41,x+418*side,-254,side*23],[59,x+515*side,-363,side*31]],flip)
 }
 if(k===1)for(let j of [-1,1])put('Razor','Sky',-216,[[0,960+j*381,183,0,1,0],[24,960+j*381,183,0,1,0],[51,960+j*247,176,0,1,1],[78,960+j*226,206,0,1,.76]],j<0)
 if(k===2)for(let j of [-1,1])put('Razor','Sky',-216,[[0,960+j*226,206,0,1,.76],[29,960+j*362,174,0,1,0]],j<0)
 if(k===1)rise('ZC_Corona','Ambient',-223,960,223,1.825,27,55)
 if(k===2)put('ZC_Corona','Ambient',-223,[[0,960,223,0,1.825,1],[19,960,223,0,1.825,0]])
 if(k===1)put('Blast','Streetwall',-213,[[0,0,0,0,1,0],[17,0,0,0,1,0],[26,0,0,0,1,.96],[44,0,0,0,1,.34],[67,0,0,0,1,0]])
 if(k===0){
  keep('Core','Streetwall',-212,960,227)
  keep('Null','Ambient',-209,960,227,0,1.12)
 } else if(k===1){
  put('Core','Streetwall',-212,[[0,960,227],[12,960,227,0,.97],[19,960,226,-6,1.04],[24,960,221,5,.91],[36,960,215,16,.51,0]])
  put('Null','Ambient',-209,[[0,960,227,0,1.12],[14,960,227,0,1.12],[28,960,227,-26,1.33,0]])
  put('Stress','Streetwall',-208,[[0,960,225,0,1,0],[7,960,225,0,1,0],[17,960,225,0,.87,.5],[22,960,225,0,1,1],[32,960,225,4,1.2,0]])
 }
 // The torn arcs move into the upper side walls and stay there until the station responds.
 for(let i=0;i<8;i++){
  let a=22.5+i*45,sg=i<4?1:-1,j=i<4?i:7-i
  let ex=960+sg*[524,568,547,477][j],ey=[251,212,195,215][j],er=a+sg*[13,-3,7,-15][j]
  let t=18+j*2
  let first=[0,960,227,a],end=[78,ex,ey,er,.86]
  let lead=176*Math.sin(a*pi/180),dy=-76*Math.cos(a*pi/180)
  if(k!==2)slide('Fin','Streetwall',-211,first,[[t-4,960,227,a],[t,960-sg*9,230,a-sg*3,.98],[t+9,960+lead,208+dy,a+sg*9,1.01],[48+j*2,ex+sg*42,ey-29,er+sg*7,.86],[65+j,ex-sg*7,ey+3,er-sg*1,.86]],end)
  else put('Fin','Streetwall',-211,[[0,...end.slice(1)],[15,ex,ey,er,.86],[55+j*3,ex+sg*154,ey-117,er+sg*44,.7,0]])
 }
 if(k===1)for(let i=0;i<18;i++){
  let angle=pi*(.11+i*.097),h=i%3,r=130+22*h,sg=i%2?1:-1,t=17+i%9,dx=sin(angle),dy=-cos(angle),x=960+dx*r,y=205+dy*r,sz=.23+.15*h
  put('Shard','Streetwall',-207,[[0,x,y,0,sz,0],[t,x,y,0,sz,0],[t+6,x+dx*41,y-29,sg*22,sz,1],[t+20,x+dx*219,Math.min(389,y+dy*40-33),sg*104,sz,.91],[t+39,x+dx*358,Math.min(449,y+185),sg*213,sz,0]])
 }
 if(k===2){
  for(let [x,y,r,sz,alpha,sort] of [[968,208,0,1.1,.52,-219],[871,236,180,.65,.59,-219],[316,404,0,.48,.63,-199],[1604,404,0,.48,.63,-199]])put('Static','Ambient',sort,[[0,x,y,r,sz,1],[12,x,y,r,sz,0]])
  rise('Fans','Streetwall',-206,0,0,1,12,53)
  put('OnAir','Streetwall',-205,[[0,960,374,0,.7,0],[17,960,369,0,.78,0],[52,960,233,0,1.07,1],[66,960,251,0,1,1],[92,960,251,0,1,1]])
  rise('Halo','Ambient',-204,960,251,.95,51,73)
  rise('Pulse','Ambient',-203,588,385,1.15,24,46)
  rise('Pulse','Ambient',-203,1332,385,1.15,41,62)
 }
 keep('Rails','Streetwall',-201)
 if(k===2){
  rise('Console','Streetwall',-200,960,471,1,13,30)
  rise('Runner','Ambient',-198,960,518,1.4,15,41)
 }else for(let x of [316,1604])keep('Static','Ambient',-199,x,404,0,.48,.63)
 if(k===0)for(let s of [-1,1])put('Shutter','Streetwall',-194,[[0,960,0],[3,962,0],[10,960+372*s,-24],[23,960+993*s,-64],[30,960+1250*s,-87]],s<0)
 keep('Floor','Ground',-170)
 keep('Lower','Rim',-160)
 if(k===2){rise('FloorLive','Ground',-169,960,735,1,12,46)
  rise('Output','Rim',-159,960,1060,1,23,61)}
 keep('Wings','WingL',-150,-204,540)
 keep('Wings','WingR',-150,2124,540,0,1,1,true)
 let fin=0
 for(let item of parts){
 if(item.id==='Fin')item.sort=-183+fin++
 else if(item.sort<-211)item.sort+=28
 else if(item.sort<=-194)item.sort+=34
 else if(item.sort===-170)item.sort=-159
 else if(item.sort===-169)item.sort=-158
 else if(item.sort===-160)item.sort=-156
 else if(item.sort===-159)item.sort=-155
 }
 return {n,ticks:flights[k],parts}
}
async function main(){
 platesAll()
 await drawCorona()
 let runs=scenes.map(rig)
 let layout={runs,plates:Object.values(platesById),layers:layer.map(([name,amount])=>({name,amount})),details:allDetails}
 fs.writeFileSync(path.join(src,'kit.json'),JSON.stringify(layout,null,2))
 fs.writeFileSync(path.join(src,'kit.js'),'window.Kit='+JSON.stringify(layout)+';')
 const wanted=process.argv.slice(2).filter(v=>platesById[v])
 for(let [i,job] of drawJobs.entries())if(!wanted.length||wanted.includes(layout.plates[i].id))await job()
 console.log('OK',runs.map(s=>[s.n,s.parts.length]))
}
main().catch(e=>{console.error(e);process.exitCode=1})





