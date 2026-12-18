// BACKBEAT · Signal Hill. Editable artwork units = 1/108 world. Run offline with Node + sharp.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp')
const src=__dirname,out=path.join(src,'../预览'),plates=path.join(src,'分层'),renders=path.join(src,'烘焙')
for(const dir of [out,plates,renders])fs.mkdirSync(dir,{recursive:true})
let seq=100;
const rand=()=>((seq=Math.imul(1664525,seq)+1013904223>>>0)/4294967296),R=(a,b)=>Math.round(a+rand()*(b-a)),pick=a=>a[R(0,a.length-1)],loop=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
const K='#090918',B='#111026',H='#191734',V='#37305c',A='#ef9962',P='#db75b6',ice='#88a1df',gold='#ffce83',lilac='#ac83e1',teal='#638fb4',none='none'
function paint(c,s,w,o){return ' fill="'+c+'"'+(w?' stroke="'+s+'" stroke-width="'+w+'"':'')+(o===1?'':' opacity="'+o+'"')}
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
const skies=[['#171531','#252453','#50396f','#c66a83','#4e345e'],['#140f2d','#261949','#604881','#ae5877','#392951'],['#130f30','#2c224a','#995473','#f6aa60','#513157'],['#120e2a','#26235a','#5b4b9b','#b970a5','#e3a293'],['#110d24','#2b183b','#693157','#bf5368','#4a2245'],['#16142c','#51356a','#db6380','#f99f73','#fad698']]
let stage=0;
const svg=([x,y,w,h],a,scale=1)=>'<svg xmlns="http://www.w3.org/2000/svg" width="'+w*scale+'" height="'+h*scale+'" viewBox="'+[x,y,w,h].join(' ')+'"><defs>'+definitions(skies[stage])+'</defs>'+a+'</svg>'
const draw=(frame,art,scale=1)=>sharp(Buffer.from(svg(frame,art,scale)),{limitInputPixels:false})
const cross=(x,y,c,r)=>at(x,y,p('M-11 0L-2 -1 0 -17 2 -1 11 0 2 1 0 17 -2 1Z',c),r,11)
const spray=(x,y,rx,ry,n,c,k=3)=>loop(n,()=>{let a=R(0,628)*.01,t=rand(),s=.6+rand()**3*k;return e(~~(x+rx*Math.cos(a)*t),~~(y+ry*Math.sin(a)*t),s,s*.79,c,K,0,R(4,10)/10)})
const scrape=(x,y,rx,ry,n,c=K)=>loop(n,()=>{let u=R(x-rx,x+rx),v=R(y-ry,y+ry),h=R(3,26);return p('M'+u+' '+v+'l'+h+' -3 -'+R(1,9)+' 3 -'+h+' 2z',c,K,0,rand()*.65)})
function rays(x,y,t=0,c=K){return at(x,y,loop(32,i=>at(0,0,p('M-1 -42L0 -'+R(46,72)+' 1 -42z',c),1,i*11.25)),1,t)}
function seal(on=false,col=A){
 let wave=loop(7,i=>{let h=[5,14,9,25,12,19,6][i];return b(-30+i*9,-h,6,h*2,col)})
 return e(0,0,49,49,K,K,5)+e(0,0,43,43,none,col,5)+wave+(!on?l('M-34 36L34 -36',K,19)+l('M-34 36L34 -36',col,10):'')
}
function record(x,y,r,lab=A){
 return at(x,y,e(0,0,99,99,url('Disc'),K,7)+loop(9,i=>e(0,0,46+i*6,46+i*6,none,K,1.6,.58))+p('M-88 -32A94 94 0 0 1 -49 -80L0 0 82 46A94 94 0 0 1 61 72Z',ice,K,0,.19)+p('M-82 -46L-72 -61 76 56 70 63Z',ice,K,0,.19)+e(0,0,39,39,lab,K,6)+e(0,0,8,8,K)+l('M-26 3Q-19 31 10 26',K,3),r/100)
}
function mast(x,y,s){let str=p('M-80 420L-14 134H14L80 420Z',none,H,10)+l('M-48 420L-7 125H7L48 420 M0 150V5',H,8)+l('M0 110V33','#9869a2',3)
 for(let i=0;i<7;i++){let w=17+i*8,d=148+i*39;str+=l('M-'+w+' '+d+'h'+2*w+'l-'+(w*2+8)+' 39m8 -39l'+(w*2+8)+' 39',H,5)}
 str+=b(-38,103,76,50,B,K,5)+e(0,128,54,54,H,K,6)+at(0,128,seal(false,'#ce849e'),.86)+b(-66,179,132,10,K)+b(-55,179,38,3,P)+l('M-24 90V46 M24 90V46 M-15 77H15',H,4)+b(-6,14,12,11,H)+e(0,6,4,5,'#ffd298')+glow(0,6,30,31,'Rose',.91)
 return at(x,y,str,s)
}
function buildings(top,maxH,minW,maxW,fill,chance,density){
 let x=-750,str=''; while(x<6280){let w=R(minW,maxW),y=R(top-maxH,top+maxH),c=pick(fill),d=R(12,w/2+9)
 str+=b(x,y,w+1,650-y,c)+b(x+w*.72,y,w*.28,650-y,K,K,0,.24)+b(x+8,y-d*.3,w*.6,d*.3+2,c)+b(x+w*.3,y-d*.46,w*.21,d*.5,c)
 if(rand()<.54)str+=l('M'+(x+d)+' '+y+'v-'+R(30,90)+'m-8 13h18',c,2)
 if(rand()<.22)str+=b(x+6,y+10,w*.51,3,pick([P,ice,lilac]),K,0,.47)
 for(let i=0;i<w-14;i+=density)for(let j=0;j<Math.min(520-y,170);j+=density*1.4){
 if(rand()<chance)str+=b(x+i+6,y+j+20,density*.45,R(2,density*.83),pick([lilac,ice,A,'#f493bd']),K,0,rand()*.41+.12)}
 if(w>65&&rand()<.49)str+=b(x+w*.74,y+20,w*.15,106,url('dots'),K,0,.52)
 x+=w-1}
 return str
}
function cable(x1,y1,x2,y2,drop,width=4,c=K){
 let d='M'+x1+' '+y1+'Q'+Math.round((x1+x2)/2)+' '+Math.round((y1+y2)/2+drop*2)+' '+x2+' '+y2
 return l(d,c,width)
}
function pole(x,y,s=1){
 return at(x,y,p('M-10 -34L-19 540H17L10 -34Z',B,K,6)+l('M-9 -32L-12 450',V,4)+loop(2,i=>at(0,i*60,b(-86,0,177,10,H,K,4)+loop(5,j=>b(-79+j*37,-15,9,18,K)+b(-82+j*37,-12,15,5,K))))+b(-49,112,43,81,H,K,6)+b(-40,117,5,71,V)+l('M-35 198Q-48 246 -4 219 M3 97q75 14 3 58',K,6)+b(-14,297,31,21,'#645071',K,2),s,-3)
}
function beam(x,y,w,h,accent=V){
 return b(x,y,w,h,B,K,7)+b(x+3,y,w-5,6,accent)+b(x+6,y+14,w-12,h-20,H)+loop(~~(w/65),i=>e(x+25+i*65,y+h*.57,5,5,K,accent,2))
}
function posters(x,y,s=1,angle=0){
 return at(x,y,b(-4,0,78,112,'#534663',K,5)+p('M0 0H70V90L56 88 27 103 23 99 0 108Z','#a48690')+b(5,23,60,52,H)+txt(35,20,'98.6',22,K)+at(35,50,seal(false,'#a48690'),.43)+loop(4,i=>b(6,79+i*4,53-i*6,2,H))+scrape(35,72,28,32,14,'#ead4ab'),s,angle)
}
function vent(x,y,s=1){
 return at(x,y,b(0,0,160,100,V,K,6,1,3)+b(2,5,155,6,'#725887')+b(98,17,54,74,H)+loop(10,i=>b(103,21+7*i,41,3,V))+e(51,52,39,39,H,K,5)+loop(5,i=>at(51,52,p('M1 -1C-51 -20 -12 -51 0 -24Q5 -15 1 -1Z',V),1,72*i))+e(51,52,12,12,B)+loop(7,i=>b(16,30+i*7,70,2,K)),s)
}
function stair(x,y,s=1,mirror=1){
 return g('translate('+x+' '+y+') scale('+mirror*s+' '+s+')',p('M-18 255L320 -8H489V3H324L-18 289Z',H,K,9)+l('M-10 151L316 -102H480 M-10 190L316 -64H480',K,7)+loop(14,i=>l('M'+(i*24)+' '+(148-i*18.55)+'v118',K,5)+b(i*24,233-i*18.55,33,9,K))+loop(6,i=>b(i*30+318,-104,6,102,K))+l('M0 278L327 12H500','#574573',5))
}

function fence(x,y,w,h=128){
 return b(x,y,w,h,url('mesh'),K,5,.75)+b(x-4,y-4,w+8,9,H,K,3)+loop(Math.floor(w/130)+1,i=>b(x+i*130,y-10,9,h+11,H,K,3))
}
function shoes(x,y,s){let shoe=p('M-11 0L13 2 14 28Q21 40 46 41L50 54 22 54 -15 49Z','#86648c',K,5)+l('M-14 40L45 48 M-8 12L6 13 M-9 22L8 23',K,4)
 return at(x,y,l('M-24 37L0 0 14 57',K,3)+at(-24,35,shoe,.94,33)+at(12,56,shoe,1,5),s)
}
function roofBlocks(x,y,s=1){
 return at(x,y,b(0,0,360,625,url('Night'),K,8)+b(280,0,80,545,H)+b(297,27,55,510,url('dots'))+loop(4,i=>at(12,i*147+10,loop(4,j=>at(j*66,0,b(0,0,49,87,pick([B,B,H,url('Honey')]),K,6)+l('M24 0V87 M0 24H50 M0 54H50',K,5)+b(-5,84,56,9,V,K,3)))))+loop(4,i=>beam(-9,i*149-21,380,26))+b(203,-60,118,40,B,K,5)+l('M219 -65v-79m-25 23h70M180 -87h65',K,5),s)
}
function awning(x,y,w){
 return at(x,y,p('M0 0H'+w+'l32 61H-21Z',H,K,6)+loop(~~(w/40),i=>p('M'+i*40+' 0h19l'+Math.floor(i*2-14)+' 59h-20Z','#6e456c'))+b(-20,58,w+50,21,H,K,6)+loop(~~(w/22),i=>b(i*22,60,11,16,V)))
}
function shutter(x,y,w,h){
 return b(x,y,w,h,url('Steel'),K,10)+loop(~~(h/16),i=>b(x+2,y+12+16*i,w-4,4,K,K,0,.68)+b(x+2,y+16+16*i,w-4,1,'#826a94',K,0,.4))+p('M'+x+' '+y+'h'+w+'v38l-'+w+' 128z',K,K,0,.4)+b(x-14,y,13,h,H,K,5)+b(x+w,y,13,h,H,K,5)
}
function arrow(col){
 return p('M-100 -12L0 -18 -8 -44 60 0 -20 40 -5 17 -108 19Z',col,K,6)+l('M-91 -1H32M12 -14L37 0 10 15',K,3)
}
function storefront(alt){
 // vinyl shop hand-painted WAX ligature
 let wax='M-174 -48L-144 -52 -145 7 -122 -37 -101 -39 -99 9 -65 -53 -37 -56 -88 46 -115 47 -118 8 -140 51 -166 55Z M-68 47L-6 -45 26 -49 36 43 2 45 2 25 -23 27 -35 46Z M-12 6L2 5 1 -19Z M35 -49L68 -55 85 -26 113 -60 154 -64 103 -4 142 46 101 45 79 15 58 43 22 46 64 -4Z'
 let board=at(330,249,p('M-267 -76L257 -95 214 67 -282 75Z',K,K,8)+p('M-256 -62L238 -83 202 58 -267 60Z',H,'#825684',7)+at(-217,-9,record(0,0,118,'#e37b8e')+at(0,0,seal(false,'#de8ca6'),.81),1,-6)+glow(0,-10,313,151,'Rose',.4)+p(wax,'#ae4777',K,14)+at(1,-6,p(wax,'#fa9f9a','#eb639e',3))+scrape(0,16,132,30,32,H)+at(97,54,b(-106,-16,209,30,B,K,3)+txt(0,7,'R E C O R D S',21,'#ca91a4'),1,2),alt?1.28:.86,alt?4:-5)
 return roofBlocks(-103,-141,1.46)+b(-99,118,674,421,'#3c2c51',K,8)+loop(25,i=>b(-83,122+i*17,649,3,B,K,0,.7))+shutter(-54,261,398,274)+b(387,266,127,266,H,K,10)+b(400,280,100,132,url('Night'),K,6)+l('M454 292V413 M406 336H496 M479 425v28',K,7)+awning(-84,234,605)+b(-60,323,583,200,url('Ink'))+posters(532,342,.65,-6)+at(139,427,seal(false,'#84698d'),1.13,-12,.79)+board+vent(-39,430)+glow(169,302,265,123,'Rose',.19)
}
function lightbar(x,y,a,c=A,w=171){
 return at(x,y,b(-10,-10,w+20,26,H,K,6)+b(0,-1,w,7,c)+glow(w/2,5,w*1.12,40,c==ice?'Cold':'Amber',.46)+l('M18 -3V9M'+(w-15)+' -3v12',K,4),1,a)
}
function traffic(x,y){
 return at(x,y,b(0,0,57,149,H,K,8,1,9)+loop(3,i=>at(28,30+45*i,e(0,0,19,19,i===1?'#d69562':V,K,5)+p('M-23 -2Q-22 -36 21 -16L27 -7 15 -9Q-5 -15 -23 -2Z',K)))+glow(29,77,88,88,'Amber',.39)+b(-15,74,11,108,K)+b(-42,144,68,19,K))
}
function tag(){
 let fill='#9055ae',edge='#d892af',blu='#7281cf'
 let boom='M-464 76L-412 14 -545 -52 -404 -31 -448 -134 -243 -54 -280 -118 -141 -69 -54 -135 -17 -85 144 -160 141 -95 380 -131 316 -58 542 -106 438 -12 511 8 362 41 407 93 149 69 179 113 70 103 -86 141 -104 102 -274 146 -256 68 -429 117Z'
 let a=spray(0,-44,665,211,1265,'#734995',8)+loop(14,i=>{let x=R(-452,443);return at(x,6,b(0,0,5,R(101,230),fill)+b(12,0,2,R(104,205),blu))})+p(boom,H,lilac,18)+p(boom,url('wash'),K,9)+scrape(0,40,554,99,137,lilac)
 let wild='M-460 -99L-321 -90 -294 -59 -318 -19 -280 -23 -313 37 -445 93 -393 -23 -435 -24Z M-368 -56L-375 -32 -347 -51Z M-388 21L-365 9 -381 7Z M-313 50L-235 -90 -145 -104 -188 -56 -160 31 -215 45 -219 19 -253 27 -274 68Z M-221 -44L-240 -5 -221 -11Z M170 -47L226 -92 338 -101 296 -38 249 -53 211 -13 249 20 316 -1 278 59 205 63 156 19Z M298 64L342 -86 408 -68 374 -18 454 -95 488 -67 386 3 449 29 461 79 350 23 345 60Z'
 a+=at(0,19,p(wild,K,K,24))+p(wild,blu,K,14)+at(0,-5,p(wild,'#9166bf',edge,3))+p(wild,url('dots'),K,0,.51)+l('M-450 -83L-348 -78 M229 -78L297 -84 M-301 52L-235 -68 M414 25L385 16','#d09fc3',6)
 let tape=p('M-172 -91L-129 -121H143L174 -86 151 91H-162Z',K,edge,7)+p('M-154 -90H159L138 84H-142Z','#674683',K,7)+b(-137,-77,275,111,blu,K,9,1,15)+b(-125,-63,248,87,H,K,7,1,42)+b(-45,-45,90,48,'#382545',K,6)
 for(let side of [-1,1])tape+=g('scale('+side+' 1)',e(78,-18,37,37,edge,K,6)+e(78,-18,18,18,B)+loop(6,i=>at(78,-18,b(-4,-30,8,13,B),1,60*i))+l('M7 -21L155 -88',K,15)+l('M20 -38L108 -78',edge,6)+p('M-2 45H113L96 80 -2 76Z',K)+loop(5,i=>at(20*i,46,p('M-10 0L2 22 10 0Z','#c289ae'))))
 tape+=p('M-77 -135L-98 -208 -31 -160 -4 -231 32 -160 84 -202 72 -133Z','#e6946c',K,10)+l('M-61 -149L59 -153',K,6)+l('M-7 -183l7 -15 5 12',gold,3)
 a+=at(-13,1,tape,.93,-6)+spray(-343,75,120,57,97,blu,5)+spray(358,59,98,51,117,P,5)+at(-487,-53,rays(0,0,9,'#89669f'),.9)+scrape(104,5,446,119,66,H)
 return at(722,273,a,.96,-4,.81)
}
function carriage(x,y){
 let a=b(0,0,899,306,url('Steel'),K,9,1,21)+b(3,26,892,18,'#bc7059')+b(5,47,888,9,B)+b(5,189,888,39,'#6a3f51')+b(5,233,890,5,'#805263')+b(3,268,894,23,B)
 for(let i of [0,1]){
 let u=29+451*i
 a+=at(u,0,b(0,51,117,236,V,K,6,1,8)+loop(2,j=>b(9+56*j,76,42,103,url('Honey'),K,5,1,6))+l('M58 52V286',K,5)+b(7,207,101,12,H)+b(142,69,263,111,url('Honey'),K,8,1,12)+b(149,82,247,8,'#f3bb84')+loop(6,j=>b(159+42*j,97,22,64,'#5c3e54',K,0,.49))+p('M152 139L193 78H250L173 173H153Z M193 171L277 78H297L223 171Z','#ffca92',K,0,.35)+l('M268 70V179 M338 70V179M142 105H406',H,7)+b(208,195,91,23,B,K,4)+txt(255,213,'L 0 2',19,'#a77676'))
 }
 return at(x,y,a)
}
function pillar(x){
 return at(x,0,p('M-131 61L-35 192V516H39V190L167 41Z',H,K,9)+b(-36,-50,76,562,url('Nickel'),K,8)+b(-70,301,144,237,B,K,6)+b(-62,311,17,209,'#503657')+b(-66,333,137,25,'#a56059')+b(-66,369,137,8,'#845561')+loop(5,i=>e(19,95+43*i,6,6,K,V,2))+l('M-32 93V282 M-66 341V491','#b67c7a',5))
}
function dish(x,y,s,m=1){
 let a=b(-13,-35,28,176,H,K,9)+b(-57,76,113,30,V,K,7)+p('M-180 -165Q-185 80 19 3L-26 -103Z',url('Steel'),K,9)+p('M-181 -164Q-105 -53 19 3Q-18 -155 -181 -164Z',url('Night'),K,10)+l('M-180 -164Q-105 -53 19 3','#a589b3',5)+l('M-142 -146L-2 -195 -27 -70 M-88 -110L-4 -195',K,6)+b(-15,-207,32,23,V,K,6)+e(-80,-102,17,10,K)+l('M-6 -206H11',P,5)+glow(-2,-197,41,40,'Rose',.68)
 return g('translate('+x+' '+y+') scale('+s*m+' '+s+')',a)
}
function monitor(x,y,on){
 let col=on?'#d09875':'#b3658c'
 let a=b(-146,-88,292,171,url('Nickel'),K,9,1,8)+b(-133,-72,266,129,B,K,5,1,6)+loop(8,i=>b(-117,-56+14*i,230,2,V))+b(-120,-60,241,108,url('wash'),K,0,.23)+loop(5,i=>b(-96+i*34,65,15,5,H))+b(101,65,14,6,col)
 a+=on?loop(36,i=>{let n=R(1,9);return b(-120+i*6.67,24-n*8,4,n*8,i%3===0?gold:col)}):l('M-120 -3H-52M52 -3H120',col,4)+at(0,-7,seal(false,col),1)
 return at(x,y,a,.83)
}
function speaker(x,y,s,on){
 let cone=(x,y,r)=>at(x,y,e(0,0,114,114,url('Nickel'),K,11)+e(0,0,95,95,H,K,9)+e(0,0,81,81,url('Disc'),on?'#aa725e':'#754265',6)+loop(4,i=>e(0,0,74-i*8,74-i*8,none,K,2,.65))+e(0,0,42,42,V,K,6)+e(0,0,34,34,url('Steel'))+l('M-25 -9Q-15 -33 15 -22','#8e6a86',6),r/120)
 let a=b(-145,-278,290,556,url('Steel'),K,12,1,14)+b(-129,-263,258,525,B,K,6)+b(-123,-256,247,506,url('dots'))+cone(0,-137,112)+cone(0,111,127)+loop(4,i=>e(-110+220*(i%2),-235+(i>1?470:0),6,6,V,K,3))+b(-117,-11,234,7,on?A:'#824366')
 return at(x,y,a,s)
}
function desk(on){
 seq=492;let a=p('M392 386H1528L1737 490V559H177V490Z',url('Steel'),K,10)+p('M403 399H1511L1678 479H237Z',K)
 for(let j=0;j<36;j++){
 let u=412+j*31.2,v=(j-17.5)*8.1,f=rand()
 a+=g('matrix(1 0 '+(v/74).toFixed(3)+' 1 '+u+' 402)',b(0,0,24,74,H)+b(9,15,4,54,K)+b(3,18+Math.round(f*41),17,7,'#726685')+b(3,4,6,4,on?A:V)+b(12,4,6,4,on?lilac:'#864766'))}
 return a+b(184,488,1551,10,H,K,4)+b(196,491,1526,2,on?'#bd7a75':'#835379')+b(131,482,1669,72,url('Ink'))
}
function studio(){
 let on=stage==5,col=on?gold:'#de7b9c',rim=on?'#ac685c':'#753658';
 let a=loop(2,i=>g('translate('+(i*1920)+' 0) scale('+(1-i*2)+' 1)',
 p('M-150 -110H645L520 62 168 360H-100Z',url('Steel'),K,15)+b(-91,-64,313,620,H,K,8)+loop(12,j=>b(-38+j*24,-46,12,426,K))+
 p('M644 -55H715L397 427H316Z',V,K,9)+l('M692 -33L397 409',rim,10)+p('M724 -106H791L662 395H630Z',B,K,9)+p('M551 83H629L374 426H311Z',K)+b(0,338,500,196,url('Steel'))+p('M365 358H754L674 423H224Z',H,K,7)+l('M457 73L690 60 449 390',V,6)+speaker(144,251,1.01,on)+speaker(341,327,.68,on)+
 at(516,320,i&&!on?g('scale(-1 1)',monitor(0,0,on)):monitor(0,0,on),1,-7)+b(660,312,39,103,B,K,5)+b(685,329,273,68,H,K,7)+loop(12,j=>b(693+j*21,338,12,37,V))+lightbar(384,21,0,col,249)+cable(99,-15,667,-10,127,9)+cable(206,-122,613,-10,158,3)))
 a+=beam(266,-32,1390,85)+p('M412 33L711 93H1211L1500 33Z',H,K,6)+l('M564 57H1354',rim,6)+l('M774 61V245 M990 61V246',K,9)+at(881,246,b(-228,-66,456,124,K,K,8,1,16)+b(-214,-55,428,100,'#391c3c',rim,5,1,7)+b(-206,-50,412,91,url('big'),K,0,.55)+txt(20,27,on?'ON AIR':'MUTE',85,col,'middle',6)+at(-148,-6,seal(on,col),.81)+glow(7,0,301,109,on?'Amber':'Rose',.23),.79)
 // broadcast microphone in suspension ring
 let mic=b(-29,-71,58,132,url('Nickel'),K,7,1,26)+loop(11,i=>b(-24,-56+i*7,49,3,K))+b(-33,28,66,10,K)+b(-8,62,15,23,H,K,5)+l('M-44 1V42Q-39 71 -4 71Q44 71 44 23V0',K,10)+l('M-44 1V42Q-39 71 -4 71Q44 71 44 23V0','#a4748d',4)+b(-18,77,35,9,K)+b(-26,-43,4,47,'#a68aa6')
 a+=l('M1427 45L1195 264 1110 241 M1447 55L1213 289 1107 257',K,8)+cable(1118,258,1415,-42,129,5)+e(1203,277,18,18,V,K,7)+at(1109,253,mic,.84,26)+desk(on)
 a+=b(-82,354,2092,170,url('Ink'))+glow(943,232,488,198,on?'Amber':'Rose',.19)
 return grp('ControlRoom',a)
}




const names=['Street','Alley','Platform','Roof','Radio','OnAir']
const keys=['Arrow','Cooler','Sweep','Wind','Carrier','Signal']


// V2 · at 108 design units/metre the first camera covers x=0…1920.
// StreetProgress spacing = 32; every landmark and its ambient drawing travel together.
const rail=32*108,middle=rail*.9,last=middle*2,radio=28*108*.9
let live=[]
const cue=(key,x,y,s=1)=>{live.push({key,x,y,s});return ''}
const floorInk=['#d278a2','#9a7ad4','#db9664','#809ad7','#b1658a','#c68861']
function mapFrame(i){
 let n=i<4?64:28,def=(name,y,h,f,ppu,sort)=>({name,ppu,sort,follow:1-f,box:[-552,y,3024+Math.ceil(n*108*f/12)*12,h]})
 // No chopped image panels. One overscanned, separately painted plate per scroll track.
 return [def('Sky',-252,792,.4,90,-200),def('Streetwall',-252,792,.9,90,-190),def('Ground',504,492,1,81,-170),def('Rim',864,468,1.1,81,-160)]
}
function panorama(i){
 let full=6100,rad=i>=4
 let a=b(-640,-260,full,846,skies[i][0])+b(-640,-79,full,640,url('Sky'))+b(-640,-75,full,520,url('dots'),K,0,.18)+loop(220,()=>e(R(-500,5450),R(-48,278),R(1,2),1.3,ice,K,0,rand()*.61))+loop(21,()=>cross(R(0,5090),R(20,255),lilac,R(22,65)/100))
 let [x,y,r,tx]=[[2050,169,91,3381],[2398,182,86,1925],[3285,145,77,3900],[1532,159,113,3606],[927,132,80,1338],[927,132,80,1338]][i]
 a+=glow(x,y,r*3.25,r*3.3,'Rose',.65)+e(x,y,r,r,url('Moon'))+e(x,y,r,r,url('paper'),K,0,.39)+loop(11,j=>b(x-r,y+j*.081*r,r*2,j*.38,'#593264',K,0,.65))
 a+=loop(40,()=>at(R(-120,5022),R(64,306),p('M-181 0L-15 -7 9 -2 111 -4 55 3 -38 6 -15 2 -191 2Z',pick(['#e786af','#da977f','#664879'])),R(38,138)/100,-4,.39))
 let t=[287,303,299,358,293,293][i]
 a+=buildings(t,71,36,98,['#5f4876','#664871','#714878'],.2,9)+b(-620,151,full,310,url('Mist'))+buildings(t+70,91,56,135,['#362958','#483565','#463256'],.28,12)
 if(i!==3)a+=mast(tx,rad?-12:36,rad?1.45:1.06)
 // bridges behind the rail and roof
 if(i===2||i===3)a+=at(683,409,l('M-1400 5H4700',H,25)+loop(10,j=>at(j*506-500,0,p('M-53 5L-13 81 -15 156H12V63L52 0Z',H)+cable(0,-61,506,-61,54,4,H)+b(-5,-76,10,107,H))))
 a+=buildings(t+151,69,75,170,[H,'#231c40','#352445'],.31,11)+b(-624,309,full,306,url('Ink'))
 if(i===5)a+=loop(27,j=>loop(5,h=>b(1905+j*13,296+h*8,8,5,(h+j)%3===1?gold:'#e6a0ac',K,0,(h+j)%3?.93:.29)))+glow(2091,299,296,115,'Amber',.46)
 return grp('District',a)
}
function ground(i){
 let rad=i>=4,D=rad?28*108:rail*2,X0=-600,W=D+3380,cap=floorInk[i],a=b(X0,516,W,500,url('Deck'))+b(X0,516,W,451,cap,K,0,.032)
 let dx=[289,360,187,337,259,259][i]
 for(let x=-772;x<D+2960;x+=dx){
 let off=(x-800)*.008,cut=R(-32,32)
 a+=at(x,518,l('M0 0l'+(cut+off)+' 467',K,3,.42)+l('M4 0l'+(cut+off)+' 467',ice,1,.16))
 }
 for(let y of [[634,836],[653,870],[583,646,724,810,915],[601,734,861],[629,809],[629,809]][i])a+=b(X0,y,W,4,K,K,0,.35)+b(X0,y+4,W,1,ice,K,0,.2)
 function zebra(x,y,r,s=1){
 return at(x,y,loop(7,j=>p('M'+j*68+' 0h43l'+(r+j*7)+' 138h-53z','#877383',K,0,.44)),s)
 }
 function manhole(x,y){
 return at(x,y,e(0,0,113,43,H,K,3,.64)+e(0,0,93,35,none,'#5e577c',4,.73)+loop(7,j=>at(0,j*7-21,b(-62,0,123,4,K))),1,0,.78)
 }
 function crates(x,y,k){return at(x,y,g('skewX(-26)',loop(8,n=>b(n*41,0,15,47,'#887286',K,0,.5))+txt(420,51,k,67,'#695678')),1,0,.7)}
 if(i===0){
 a+=l('M-560 723H9440M-560 746H9440','#684d69',4,.59)+loop(32,j=>b(j*300-144,730,156,9,'#79637e',K,0,.51))
 a+=zebra(172,566,-80)+zebra(1369,765,38)+manhole(2674,639)+crates(1905,844,'09')+manhole(3352,823)
 a+=zebra(3744,561,-90,1.39)+zebra(4393,763,51,1.03)+manhole(5155,664)+at(6001,799,l('M-447 39H130Q240 39 282 -29L418 -248',ice,15,.23)+l('M-454 68H157Q280 66 306 -24L456 -248',ice,7,.2))
 a+=at(7890,718,g('scale(1 .34)',loop(4,j=>e(0,0,291+j*55,291+j*55,none,'#856481',8,.53))+at(0,0,seal(false,'#94617f'),5.22,0,.47)))+crates(6782,594,'FM')+manhole(8531,820)
 }else if(i===1){
 a+=spray(1158,764,457,123,438,'#74679f',9)+at(874,739,g('scale(1 .33)',p('M-339 -147L-145 -248 -210 -74 -63 -163 -117 -18 255 -171 209 -33 429 58 42 9 108 191 -44 104 -226 252 -161 117 -450 86 -242 51Z','#685991',K,0,.52)))
 a+=manhole(1721,823)+crates(2221,568,'S2')+manhole(3148,723)+at(4313,734,g('skewX(-18)',b(-374,-125,748,250,none,'#715e94',7)+loop(13,j=>b(-348+j*55,-119,25,236,V))+txt(0,43,'F  /  02',106,'#8c74a2')),1,0,.48)+manhole(5240,837)+manhole(6453,609)
 a+=at(7839,756,g('scale(1 .33)',loop(2,j=>e(0,0,370+j*58,334+j*59,none,'#9272ac',9))+p('M-224 94L-279 -126 -112 -41 -43 -232 71 -47 247 -182 193 94Z M-219 123H198V162H-213Z','#966791')),1,-2,.43)+spray(7440,814,317,91,286,'#966991',5)
 }else if(i===2){
 a+=b(X0,551,W,29,'#7f6168',K,0,.84)+loop(670,j=>b(j*15-466,553,8,24,'#42334b',K,0,.84,2))
 for(let x of [322,929,1530])a+=at(x,760,p('M-90 -44H44L43 -81 127 0 43 70 43 39 -87 39Z','#94868e',K,0,.25),.76)
 a+=loop(9,j=>at(2064+j*478,610,loop(3,k=>b(k*60,0,36,51,'#756379',K,0,.46))+l('M-20 64H176',ice,3,.28)))
 a+=loop(4,j=>at(2874+j*970,814,txt(0,33,'C'+(4-j),78,'#756982')+l('M-136 -8V-42H135V-8 M-136 10V40H132V10','#756982',5),1,0,.56))
 a+=at(7890,743,g('scale(1 .56)',txt(0,164,'02',380,'#8d7486')+l('M-482 131V-111H-245M221 -111H477V138','#9a7484',15)),1,0,.45)
 }else if(i===3){
 a+=e(967,735,434,137,none,'#70628d',9,.56)+loop(4,j=>e(966,737,226+j*41,65+j*13,none,'#726d96',4,.51))+manhole(2263,776)+crates(2832,590,'S')+at(4416,726,e(0,0,481,154,none,'#756a9a',16,.41)+e(0,0,448,139,none,'#77679c',4,.57)+g('scale(1 .45)',txt(0,119,'H',307,'#524d76')))
 a+=loop(3,j=>at(5318+407*j,771,g('skewX(20)',b(0,0,206,91,H,K,4)+loop(9,n=>b(12+n*21,7,9,76,K))),1,0,.57))
 a+=at(7854,744,g('scale(1 .35)',loop(4,n=>e(0,0,189+n*79,189+n*79,none,'#80649a',10))+at(0,0,seal(false,'#706790'),3.2)),1,0,.5)
 }else{
 let x=960+D
 a+=loop(2,j=>b(-70,609+j*251,2960,7,'#8f5784',K,0,.58))+at(956,740,g('scale(1 .5)',txt(0,96,'STUDIO   A',185,'#785779')),1,0,.47)+loop(5,j=>at(1688+j*283,748,loop(9,k=>b(-88,8*k,157,4,K)),1,0,.4))
 a+=at(x,714,e(0,0,599,191,B,K,7,.51)+g('scale(1 .318)',record(0,0,591,cap),.57)+g('scale(1 .318)',at(0,0,seal(i===5,'#937092'),3.9),.44))
 }
 // Puddle fragments and fluorescent pools follow ground, never the scrolling wall.
 for(let x=114;x<D+2030;x+=R(451,789)){
 let y=R(568,626)
 a+=glow(x,y,238,268,i===2?'Amber':i===3?'Cold':'Lav',.17)
 if(!rad&&i!==2)a+=at(x,0,loop(23,()=>{let u=R(-135,137),v=R(602,894);return p('M'+u+' '+v+'l'+R(14,154)+' -3 -29 5 -50 0z',cap,K,0,R(4,16)*.01)}))
 }
 a+=loop(94,()=>at(R(-30,D+2011),R(597,938),p('M0 3L65 -3 47 0 169 4 124 5 163 13 45 7 -28 11 -66 4Z',K,K,0,.27)+scrape(6,4,123,9,8,K),R(33,115)/100))+loop(96,()=>scrape(R(-80,D+2010),R(563,932),96,6,9,pick([K,'#746b88',K])))+b(X0,523,W,411,url('dots'),K,0,.09)
 a+=b(X0,518,W,28,H,K,5)+loop(83,j=>b(X0+134*j,518,127,5,i===2?A:'#655781',K,0,.78))+b(X0,548,W,4,cap,K,0,.58)+b(X0,918,W,5,cap,K,0,.65)+b(X0,929,W,65,url('Ink'))
 let xs=rad?[0,28]:[0,32,64]
 for(let j of xs)for(let dir of [-1,1])a+=g('translate('+(960+j*108+dir*875)+' 0) scale('+(-dir)+' 1)',l('M0 567V554H64 M0 898V914H64',cap,8,.63)+loop(3,k=>b(74+k*20,907,12,8,cap,K,0,.66)))
 for(let j of [0,1])a+=g('translate('+(j*(D+1920))+' 0) scale('+(j?-1:1)+' 1)',b(-605,536,690,420,K,K,0,.59)+b(80,549,6,375,cap,K,0,.64)+loop(12,n=>p('M17 '+(n*30+558)+'l46 -10 0 13 -46 11Z',cap,K,0,.56)))
 for(let j=0;j<=D/108;j+=4)a+=at(960+j*108,936,b(-27,-9,56,18,B)+txt(0,5,String(j).padStart(2,'0'),16,'#897598','middle',2)+l('M-39 -6V6 M38 -6V6',cap,3,.57))
 return grp('Road',a)
}
function foreground(i){
 let n=i<4?64:28,end=Math.ceil(n*108*1.1)+2571
 let a=b(-608,948,end+644,409,B)+b(-608,949,end+644,8,V)+b(-612,969,end+644,420,K)+b(-640,1000,end+684,162,H)+loop(102,j=>at(j*117-580,960,b(0,0,5,30,K)+b(8,0,38,4,'#63577c')+b(-9,32,21,140,B)))
 for(let x=-180;x<end;x+=R(370,946))a+=at(x,1004,b(-138,0,276,72,V,K,6)+loop(14,j=>b(-132+j*19,5,13,59,K)))
 a+=b(-595,976,end+656,340,url('Ink'))
 for(let x=97;x<end;x+=R(670,1288))a+=at(x,948,p('M-92 218L-68 28 -47 -12 37 -12 53 28 91 197Z',K)+l('M-44 1H29L43 34',V,5)+cable(-9,26,849,61,174,18)+cable(25,43,536,63,81,6))
 return grp('Near',a+trim(i,end))
}

function shutterBank(x,y,w,num=1){
 return at(x,y,b(-18,-180,w+36,724-y,url('Night'),K,8)+loop(num,j=>shutter(j*w/num+7,0,w/num-30,534-y))+beam(-45,-74,w+90,65))
}
function van(x,y,col,flipped=1){
 let a=p('M-394 -13H365V-124L305 -138 210 -267H32L-12 -294H-401Z',url('Steel'),K,11)+p('M41 -249H181L238 -139H41Z',B,K,8)+p('M55 -232H97L55 -176Z M127 -232H144L66 -146H52Z','#795883')+b(-382,-278,361,204,col,K,6)+b(-382,-269,358,184,url('dots'),K,0,.33)+at(-234,-172,seal(false,'#ba8199'),1.43,-8)+(flipped===1?txt(-91,-141,'FM',66,H):g('scale(-1 1)',txt(111,-139,'OB',66,H)))+b(-376,-64,731,10,col)+b(324,-123,47,38,'#bf9888',K,5)+l('M-11 -270V-36 M36 -117h37 M231 -127V-58',K,7)
 for(let d of [-264,226])a+=at(d,-13,e(0,0,63,63,K)+e(0,0,43,43,H,V,6)+e(0,0,16,16,V,K,4)+loop(6,i=>at(0,0,b(-4,-35,8,14,V),1,60*i)))
 return g('translate('+x+' '+y+') scale('+flipped+' 1)',a)
}
function plate(x,y,n,line,col=ice,r=0){
 return at(x,y,b(-157,-56,318,109,B,K,8)+b(-148,-47,300,90,none,col,3)+txt(0,5,n,51,col)+txt(2,30,line,18,col,'middle',3),1,r)
}
function arrowSign(x,y,s=1){
 return at(x,y,b(-148,-44,336,87,B,K,10)+b(-140,-36,321,71,none,'#976689',4)+txt(-28,22,'98.6 FM',63,'#cb91a7')+at(118,0,arrow('#c58193'),.65,-21),s,-7)+cue('Street',x+10*s,y-9*s,s)
}
function slats(x,y,w,h,c=V){
 return b(x,y,w,h,H,K,7)+loop(Math.floor(w/25),i=>b(x+i*25,y,14,h,c,K,0,.51))
}
function hvac(x,y,s=1,offset=0){return vent(x,y,s)+cue('Alley',offset+x+55.13*s,y+48.72*s,s/1.56)}
function truss(x,y,w,h=93,shade=V){
 let count=Math.ceil(w/131)
 return at(x,y,b(0,0,w,h,H,K,9)+loop(count,j=>at(w*j/count,0,l('M0 0L'+(w/count)+' '+h+'M0 '+h+'L'+(w/count)+' 0',shade,8)+b(-3,0,8,h,K)))+b(-6,-7,w+12,15,B,K,4)+b(-6,h-5,w+12,16,B,K,5))
}
function signalBridge(x,y,w){
 return at(x,y,truss(0,0,w,82)+loop(2,i=>at(i*(w-20),0,p('M-37 0H44L28 45 60 150 18 205 59 542H-32L-8 214 -49 157 -15 45Z',url('Nickel'),K,8)+l('M-31 145L23 101 M-23 192L44 151',K,8)+b(-58,303,114,44,V,K,6))))
}
function shopRun(){
 let a=roofBlocks(-643,-104,1.71)+roofBlocks(-31,-138,1.82)+roofBlocks(529,36,1.1)+roofBlocks(1442,105,1.14)+roofBlocks(1772,-16,1.36)+roofBlocks(2203,-54,1.46)+roofBlocks(2773,9,1.2)+roofBlocks(3138,112,1.25)+roofBlocks(4659,76,1.39)+roofBlocks(5095,-32,1.63)+roofBlocks(5754,102,1.32)+roofBlocks(6119,-172,1.54)+roofBlocks(7667,13,1.35)+roofBlocks(8111,-238,1.72)
 a+=b(-625,39,9541,504,url('Ink'))+fence(545,395,1240,137)+fence(3265,403,1484)+fence(5773,365,2601,173)
 a+=pole(1425,49,1.06)+pole(954,254,.68)+cable(616,32,1410,56,95,6)+cable(553,26,1417,86,127,3)+cable(-223,-173,627,85,127,7)+cable(925,250,1436,47,62,2)
 a+=at(277,0,storefront(false),1.05)+b(-268,85,480,453,V,K,6)+shutter(-180,164,364,372)+hvac(30,382,1.33)+pole(799,36,1.06)+lightbar(1096,249,0,ice,174)+l('M1283 525V233H1070',K,12)+b(977,431,127,100,V,K,7)+posters(809,317,.78,-7)+b(1390,404,83,130,B,K,5)
 a+=at(1574,0,shutterBank(0,223,1132,3)+awning(0,158,703)+b(-35,20,781,122,H,K,8)+txt(354,108,'MIDNIGHT DINER',82,'#956498','middle',5)+at(795,175,record(0,0,139,'#925895'))+loop(4,i=>at(89+i*174,250,l('M0 -50V-5',K,6)+e(0,0,37,52,'#ac5f76',K,6)+loop(5,j=>b(-33,-28+j*14,68,4,'#653253'))+b(-16,49,32,9,K)+glow(0,0,86,92,'Amber',.19)))+posters(1061,317,1.14,6))
 a+=glow(1883,251,514,155,'Rose',.19)+van(2761,480,'#754f7c')+pole(3201,-47,1.25)+pole(4812,-45,1.17)
 a+=cable(3178,-34,4808,-41,182,7)+cable(3148,-3,4817,-26,191,3)+cable(3202,62,4824,5,73,6)+shoes(3981,145,1.29)+shoes(3738,144,.83)+shoes(4396,122,.96)+spray(4131,171,153,81,14,'#e09397',2)
 a+=at(3463,161,l('M-84 373V25Q-84 0 -63 0H92',K,21)+l('M-92 355V22Q-92 -8 -65 -8H98','#624d72',5)+traffic(0,0))+at(4487,178,l('M95 369V0H-65',K,19)+traffic(-30,-8))+plate(3304,325,'BLOCK 9','E A S T',lilac,-7)+b(3527,497,1012,38,H,K,6)
 a+=signalBridge(4922,40,1421)+b(5050,137,955,389,H,K,9)+slats(5050,149,954,363)+shutter(5228,228,628,312)+lightbar(5359,187,0,A,306)+b(5047,387,912,153,url('Ink'))+stair(4912,238,1.18)+at(5674,297,seal(false,'#766493'),1.68,-8)+hvac(5753,403,1.35)+posters(6012,285,1.06,3)+posters(6082,304,1.32,-11)+pole(6722,83,.98)
 a+=cable(6044,55,6723,116,108,7)+cable(6710,79,7980,12,111,6)+cable(6781,57,7990,-82,152,3)+pole(7806,-34,1.16)+van(7837,470,'#8a566d',-1)+dish(8012,118,.54,1)+b(7909,150,181,24,H,K,5)+l('M7904 182V68H7950',K,7)
 a+=l('M7011 521V74M7430 521V63',K,21)+l('M7005 495V77M7424 514V73','#7e649a',5)+arrowSign(7156,196,2.18)+plate(7214,361,'TOWER','R A D I O    H I L L','#c5809e',-5)+at(6868,353,seal(false,'#c27d9d'),1.26)+glow(7239,188,550,180,'Rose',.15)
 a+=pipe(3668,509,1)+pipe(2281,508,.88);return grp('RecordDistrict',a)
}
function wall(x,y,w,h){
 let a=b(x,y,w,h,url('Steel'),K,7)
 for(let j=0;j<h/34;j++)a+=at(x,y+j*34,b(0,0,w,4,B,K,0,.54)+loop(Math.floor(w/126),k=>b(k*126+j%2*63,0,4,33,B,K,0,.54)+(rand()<.14?b(k*126+7+j%2*63,6,116,23,'#955e88',K,0,.15):'')))
 return a
}
function can(x,y,s,col,angle=0){
 return at(x,y,b(-35,-127,70,131,col,K,6,1,7)+p('M-34 -125Q-28 -154 0 -156Q24 -153 34 -125Z','#9483b5',K,5)+b(-8,-169,21,16,V,K,4)+b(-26,-108,52,76,url('big'),K,0,.66)+at(0,-68,seal(false,col),.5)+b(-35,-11,70,7,'#876993'),s,angle)
}
function backLane(){
 let a=roofBlocks(-551,-117,1.5)+roofBlocks(1287,1,1.36)+roofBlocks(1671,-16,1.32)+roofBlocks(2587,107,1.08)+roofBlocks(3782,-46,1.6)+roofBlocks(4316,92,1.33)+roofBlocks(5379,-101,1.44)+roofBlocks(7457,-130,1.59)+b(-595,50,9419,483,url('Ink'))
 a+=wall(-430,-156,1814,697)+beam(-382,-28,1818,73)+shutter(70,92,464,466)+b(1161,-50,134,590,url('Nickel'),K,6)+fence(1348,330,680,204)
 // a sprayed cat with torn stencil teeth, sprayed by a tipped can
 let cat=p('M-219 8L-194 -156 -79 -68 6 -91 104 -70 211 -148 182 17 215 64 82 139 -38 167 -190 89Z','#6b63ab',K,21)+p('M-190 -110L-124 -55 -181 -20Z M173 -103L170 -33 131 -57Z','#dd7baa')+p('M-142 -29L-40 32 -90 42 -169 30Z M28 36L137 -38 150 28 96 40Z','#ec967f',K,9)+p('M-87 75H83L53 109 -46 123Z',K)+p('M-60 79L-37 110 -22 79 M15 79L38 99 51 79',lilac)+p('M-33 41L2 60 25 38Z',K)
 a+=at(829,260,spray(0,0,419,186,521,'#af638c',7)+p('M-403 54L-220 -43 -318 -81 -159 -56 -13 -170 199 -66 348 -93 281 -25 430 -16 165 60 -45 167 -237 115Z','#894470')+loop(23,j=>b(R(-224,220),15,5,R(70,220),'#75508a'))+cat+scrape(0,0,209,153,54,H),.98,-7)+can(354,518,1.06,'#954978',21)+can(506,516,.81,'#64549a')+can(418,521,.65,'#ac766e',-8)+lightbar(652,74,-6,ice,286)+posters(1263,253,1.5,-12)+hvac(90,351,1.87)
 a+=at(1943,0,shutterBank(0,172,843,2)+b(35,21,210,438,url('Nickel'),K,11)+loop(3,j=>at(0,j*123+87,b(-6,0,301,23,H,K,6)))+plate(523,123,'INK','NO   SIGNAL','#b383be',8)+at(620,350,record(0,0,111,'#723d67'))+hvac(655,410,1.2,1943))
 a+=glow(771,179,453,173,'Cold',.17)+cable(1206,20,2422,6,108,6)+cable(1332,12,2457,0,151,4)+shoes(1811,160,1.01)+fence(2781,331,3759,213)+pole(2997,44,1.04)+pole(5110,-57,1.2)+cable(2998,32,5126,-40,159,6)+cable(2938,66,5111,-25,171,5)
 a+=wall(3392,-178,1405,720)+shutter(3910,337,410,220)+b(3614,-84,657,387,H,K,7)+loop(6,i=>b(3623+i*107,-73,71,305,url('Night'),K,7))+glow(3881,177,565,335,'Rose',.33)
 a+=stair(3661,135,1.36)+stair(4515,-99,1.36,-1)+beam(3393,154,533,30)+beam(4094,122,679,34)+l('M3565 0V525M4556 -111V526M4632 -100V525',K,13)+loop(22,i=>b(4554,i*24,82,6,K))+plate(4242,259,'FIRE','E S C A P E','#e69082',-5)+lightbar(3487,198,0,A,230)+b(3389,381,1415,162,url('Ink'))
 a+=glow(3958,250,397,195,'Amber',.13)+wall(5413,-42,856,578)+b(5436,0,747,449,url('mesh'),K,6,.72)+truss(5231,78,1216,81)+at(5820,397,record(0,0,164,'#785296'))+loop(5,j=>at(5350+j*196,519,can(0,0,R(7,13)*.1,pick(['#6f6199','#a86a72']),R(-13,12))))+cable(4636,38,5518,0,154,4)+cable(4647,55,5445,26,227,3)
 a+=wall(6271,-97,2198,642)+beam(6252,-28,2271,74)+at(6452,10,tag())+b(6240,390,2136,147,url('Ink'))+hvac(7630,362,1.48)+lightbar(6486,70,-4,ice,253)+lightbar(7335,61,3,ice,335)+pole(6368,-79,1.21)+posters(6529,386,.96,9)+posters(6462,311,1.13,-8)+stair(7896,82,1.38)+l('M7817 -68V207Q7817 234 7860 234H8234',K,27)+l('M7817 -68V207Q7817 234 7860 234H8234','#705580',15)+cable(6150,-54,8202,-50,123,7)
 a+=pipe(3913,517,1.22)+pipe(5987,520,.76);return grp('Underpass',a)
}

function make(j){
 stage=j;seq=118603+Math.min(j,4);live=[]
 let sky=panorama(j)
 seq=29061+Math.min(j,4);let mid=[shopRun,backLane,subway,highRoof,stationHQ,stationHQ][j]()
 mid=b(-623,-309,10008,270,K)+beam(-629,-144,9651,74)+mid+b(-603,351,9541,169,url('Ink'),K,0,j===3?.42:.63)
 seq=17693+Math.min(j,4);let floor=ground(j)
 seq=10001+Math.min(j,4);let rim=foreground(j)
 return [sky,mid,floor,rim]
}
async function exportRoute(j){
 let frames=mapFrame(j),parts=make(j),n=names[j]
 let report={n,end:j<4?64:28,frames,live}
 for(let k=0;k<frames.length;k++){
 if(process.env.BB_LAYER && frames[k].name!==process.env.BB_LAYER){frames[k]=JSON.parse(fs.readFileSync(path.join(src,n+'.json'))).frames[k];continue}
 let f=frames[k],file=n+'_'+f.name
 fs.writeFileSync(path.join(plates,file+'.svg'),svg(f.box,parts[k]))
 let sc=f.ppu/108,[x,y,w,h]=f.box
 let xml=svg(f.box,parts[k]).replace('width="'+w+'" height="'+h+'"','width="'+Math.round(w*sc)+'" height="'+Math.round(h*sc)+'"')
 await writePlate(xml,file,f)
 }
 fs.writeFileSync(path.join(src,n+'.json'),JSON.stringify(report,null,2))
 console.log(n,live.length)
}




function clockface(x,y,s=1){
 return at(x,y,e(0,0,84,84,H,K,9)+e(0,0,69,69,'#d2a480',B,6)+loop(12,i=>at(0,0,b(-3,-63,6,11,B),1,30*i))+l('M-48 -16L0 0 9 -37',K,7)+e(0,0,7,7,K),s)+cue('Platform',x-7*s/.9,y+s/.9,s/.9)
}
function ticket(x,y,n,s=1){
 return at(x,y,b(-93,0,186,380,url('Steel'),K,8,1,9)+b(-82,18,164,94,B,K,4)+b(-68,31,137,55,V)+txt(0,71,'0'+n,43,'#e2a077')+b(-40,144,81,18,K)+loop(4,j=>b(-29,180+j*27,56,14,j===0?A:B))+b(-74,283,156,50,H,K,4),s)
}
function subway(){
 let a=b(-584,380,9410,165,B)+l('M-391 389H8022',V,11)+b(-630,-235,2911,800,H,K,11)+slats(-470,-66,2364,599)+loop(8,j=>b(70+j*236,132,198,356,url('Night'),K,9))
 a+=b(367,172,1066,336,B,K,9)+stair(463,218,1.31)+stair(1511,209,1.17,-1)+b(623,286,561,251,url('Ink'))
 a+=at(944,199,b(-404,-67,808,134,B,K,10)+b(-392,-54,785,109,none,'#aa715a',6)+b(-372,-41,112,82,'#da966c')+txt(-316,27,'N',75,H)+txt(32,15,'NIGHT  LINE',72,'#e8a476','middle',6)+txt(44,42,'9 8 . 6     /     E N T R Y',16,'#bc887b')+at(294,1,arrow('#ad795a'),.72))
 a+=loop(5,j=>at(425+j*247,334,b(-49,0,107,199,url('Nickel'),K,7,1,8)+b(-34,31,71,52,B,K,4)+at(7,57,arrow(j==2?'#eabc89':'#856981'),.35,90)+l('M37 99L115 147 125 97 M109 147L47 179',K,15)+b(-44,5,97,13,j===2?A:'#895365')))
 a+=ticket(1564,165,1)+ticket(1753,165,2)+plate(1776,92,'PASS','T R A N S I T',ice,-6)+pillar(2118)+plate(2138,288,'R2','E A S T',A,9)
 // A short, finite consist: rear coupler, two distinct trailer liveries, lead car, nose and buffer stops.
 a+=b(2232,450,4232,87,B)+cable(1840,103,4820,57,136,4)+l('M1622 181H6210',H,5)
 a+=at(2377,211,p('M0 0L-131 17 -240 182 -241 283 -3 306Z',url('Night'),K,9)+p('M-39 36L-126 57 -186 161 -28 167Z',B,K,6)+b(-181,201,131,11,'#d68469'))
 for(let n=0;n<4;n++){
 let x=2360+n*914
 a+=carriage(x,211)+at(x,210,b(6,187,883,34,['#90556a','#986950','#744e77','#955761'][n],K,0,.66)+txt(411,227,'0'+(4-n),46,'#a46f73')+b(144,-22,447,22,H,K,5)+loop(5,j=>b(161+j*82,-20,61,13,V)))
 }
 a+=at(6012,211,p('M-35 0H81Q170 8 182 103L218 244 212 301H-22Z',url('Steel'),K,9)+p('M14 37H99L157 157H12Z',url('Honey'),K,8)+l('M-20 192H193',A,12)+b(147,211,47,24,'#f5b57d',K,6)+glow(173,220,134,73,'Amber',.45))
 a+=b(2212,316,4040,211,url('Ink'))+loop(13,j=>at(2292+j*301,421,b(0,0,272,118,url('Steel'),K,8)+b(0,11,269,12,'#735161')+b(9,39,247,57,url('dots'),K,0,.65)))
 a+=fence(6212,333,2161,208)+b(-640,-134,6644,207,H,K,9)+beam(-660,6,6261,74)+beam(-670,74,6683,39)+loop(13,i=>lightbar(-216+i*471,116,0,gold,294))
 a+=pillar(228)+pillar(2990)+pillar(4904)+pillar(5850)+posters(2909,308,1.1,6)+posters(4900,281,1.26,-7)
 a+=glow(972,285,550,256,'Amber',.18)+l('M4059 10V230M4088 10V226',K,10)+clockface(4076,227,1.47)+plate(3583,196,'23  /  59','LAST    TRAIN','#c68b73',-3)
 a+=truss(6136,27,728,79)+pole(6651,52,1.18)+cable(6591,82,8271,-88,138,5)+cable(6522,-17,8153,-128,188,4)
 a+=at(7118,248,l('M-261 -81V288 M271 -118V293',K,21)+b(-327,-123,686,226,url('Steel'),K,13,1,11)+b(-319,-113,667,208,none,'#b77a5e',5)+b(-303,-97,214,174,'#e4a16c',K,4)+txt(-197,47,'02',154,H)+txt(112,2,'PLATFORM',73,'#dda17b')+txt(112,52,'R A D I O     H I L L',30,'#af8290')+lightbar(-247,-142,-2,A,501))
 a+=at(7894,62,stair(-149,198,1.25)+l('M0 0V475',K,14)+traffic(0,105)+plate(68,64,'END','O F     L I N E',ice,0))+b(6302,441,2378,91,url('Ink'))+at(6624,299,seal(false,'#b1847d'),1.06)
 a+=ticker(936,285,.94)+ticker(7174,393,1.03);return grp('NightLine',a)
}
function water(x,y,s){
 let tank=b(-171,-66,343,233,url('Nickel'),K,10)+p('M-204 -57L-15 -179H31L206 -57Z',url('Night'),K,10)+l('M-76 -58L-9 -169 M69 -59L23 -172',K,4)+b(-204,-64,411,29,V,K,9)+loop(5,i=>b(-169,-16+i*40,338,8,B))+b(-157,-40,10,189,'#825e91')+l('M-144 162L-165 376 M139 148L168 386 M-131 159L148 315 M131 153L-144 316',K,18)+l('M188 -92V298 M225 -81V313',K,7)+loop(16,j=>b(187,-67+24*j,44,6,K))+at(-5,57,seal(false,'#b281a4'),1.42)+l('M-194 80H-235V328H-401',K,31)+l('M-196 80H-236V328H-395','#665378',14)
 return at(x,y,tank,s)
}
function pennant(x,y,s=1){
 return at(x,y,l('M-1 -8V423',B,8)+b(-7,-13,12,17,K),s)+cue('Roof',x+111.5*s,y+33*s,s)
}
function highRoof(){
 let a=fence(-620,417,9330,117)+b(-630,482,9588,58,H,K,6)+b(-630,478,9540,6,'#775c81')+b(-605,509,9342,18,B)
 a+=b(-321,291,845,251,H,K,10)+slats(-120,312,575,179)+water(987,223,1.18)+b(1288,360,416,177,V,K,7)+hvac(1334,373,1.41)+pennant(592,129,1.05)+pole(1861,71,1.18)+cable(1143,131,1864,67,102,6)
 a+=l('M1843 254H2039V447H3099M1840 306H1993V494H3075',K,39)+l('M1843 254H2039V447H3099M1840 306H1993V494H3075','#65597f',21)
 a+=at(2610,292,b(-310,0,632,229,B,K,10)+loop(9,i=>b(-301+i*68,22,36,192,V))+truss(-307,-96,627,94)+plate(0,49,'COOLING','UNIT    07','#84799e'))
 a+=cable(1872,162,3149,-11,166,6)+cable(1872,193,3140,-24,221,4)+pole(3172,-31,1.16)+b(3494,415,1120,99,url('Steel'),K,8)+dish(3846,390,1.12,-1)+dish(4354,376,1.49,1)+dish(4589,398,.76,1)+pennant(3469,117,.98)
 a+=b(4740,233,517,307,H,K,7)+slats(4755,243,486,269)+beam(4719,183,570,56)+at(4972,326,seal(false,'#8f75b1'),1.4)+lightbar(5062,207,0,ice,139)
 a+=l('M5077 210V59M5045 90H5121M5051 116H5114M6509 351V-159',K,8)+e(5077,54,5,5,P)+glow(5077,52,36,36,'Rose',.57)+truss(5275,330,967,159)+b(5330,489,928,42,K)+pennant(5524,219,.75)+cable(5077,112,6503,-120,329,5)+cable(5077,132,6508,-41,339,3)+at(6070,279,plate(-215,0,'98.6','S I G N A L',lilac,4),.81)
 // transmission head & guy ropes are bolted to the same wall layer.
 a+=l('M7142 -74L6594 502 M7188 -27L7727 503',H,8)+l('M7173 -34L7010 445 M7269 -20L7352 530',K,6)+mast(7157,-140,2.44)+glow(7168,174,323,239,'Rose',.24)+truss(6761,404,816,100)+b(6774,392,799,17,H,K,3)+b(6853,397,621,4,lilac)+pennant(6534,203,1.15)
 a+=b(7664,112,722,403,H,K,9)+shutter(7712,183,369,344)+lightbar(7789,155,0,A,232)+plate(7889,82,'STUDIO','L I F T    0 4','#b07693',0)+at(7814,365,arrow(lilac),.93,-82)+b(6698,456,1730,85,url('Ink'))
 a+=pipe(2399,450,.83)+ticker(7157,450,.98);return grp('Roofline',a)
}
function stationHQ(){
 let on=stage===5,c=on?gold:'#bb6386'
 let a=b(-590,-224,1987,762,url('Night'))+b(2397,-190,1039,725,B)+b(-602,-201,3425,318,H,K,12)+slats(-618,41,1014,480)+loop(10,i=>at(461+i*211,42,b(0,0,42,491,H,K,9)+b(5,6,7,448,'#5b486a')))+b(260,391,2507,153,url('Steel'),K,8)+beam(-618,83,3568,54)+loop(4,j=>lightbar(2+j*695,54,0,on?gold:ice,435))
 a+=at(389,289,b(-213,-151,426,394,B,K,8)+loop(5,i=>at(-178,-123+i*64,b(0,0,361,48,V,K,5)+loop(15,j=>b(10+j*22,13,11,17,j%3?B:c))))+b(-140,-80,279,156,B,K,8)+txt(0,33,'04',113,c))
 a+=b(662,125,619,271,B,K,7)+loop(6,i=>at(773+(i%3)*199,198+Math.floor(i/3)*126,monitor(0,0,on),.73))+at(982,442,plate(0,0,'CONTROL','M A S T E R    B U S',c),.72)
 a+=l('M1357 132V514M1979 128V514M2303 81V541',K,14)+b(1369,153,979,254,ice,K,0,.048)+p('M1411 152H1603L1421 397H1358V288Z M1652 153H1740L1556 384H1461Z',ice,K,0,.11)
 a+=plate(2085,219,'STUDIO','A    •    9 8 . 6',c,-4)+at(2171,333,arrow(c),1.1)+at(2401,352,seal(on,c),1.3)+b(174,354,2213,169,url('Ink'))+b(589,326,783,68,H,K,6)+loop(24,j=>b(694+j*21+(j>11?46:0),335,12,45,V))+cue(on?'OnAir':'Radio',960,348)
 a+=at(radio,0,studio())+cue(on?'OnAir':'Radio',radio+960,348)+at(2583,139,b(-46,-315,122,694,url('Nickel'),K,10)+l('M-38 17V362',c,5)+loop(4,j=>b(-40,j*106-7,110,23,H,K,5)))+slats(4681,-145,1092,683)
 return grp('DirectorAndBooth',a)
}

function pipe(x,y,s){
 return at(x,y,b(-72,-23,144,50,H,K,7)+b(-81,-34,162,18,V,K,7)+loop(8,j=>b(-68+j*18,-6,10,28,B)),s)+cue('Steam',x,y-113*s,s)
}
function ticker(x,y,s){
 return at(x,y,b(-234,-22,468,47,B,K,7)+loop(17,j=>e(-208+j*26,0,5,5,'#67485e')),s)+cue('Beacon',x,y,s)
}
function trim(i,end){
 let a=''
 if(i===0)for(let x of [713,2812,5299,7996])a+=at(x,1000,b(-163,0,320,66,H,K,9)+loop(9,k=>p('M'+(-112+k*31)+' 3l-25 55h-19l24 -55Z','#584256')))
 if(i===1)for(let x of [397,2530,4470,6532,8100])a+=at(x,992,spray(0,50,266,56,198,'#493661',5)+p('M-186 51L43 7 -23 37 180 1 4 84Z','#342b51')+can(-240,91,.71,'#392954',19)+can(-171,92,.58,'#4d365a',-8))
 if(i===2)a+=b(-652,971,end+670,108,H,K,7)+loop(16,j=>at(j*625-230,977,b(0,0,593,81,B,K,6)+txt(154,62,'L 02',53,'#4a3651')+loop(5,k=>p('M'+(283+k*62)+' 9l33 27 -31 34h-26l28 -33 -28 -28Z','#4b364c'))))
 if(i===3)a+=loop(8,j=>at(j*1341-200,976,l('M-30 17Q304 148 528 3Q923 246 1334 17',K,21)+l('M-42 8Q304 143 522 -4Q912 211 1332 10','#443459',3)+b(466,-28,112,106,B,K,6)+b(489,-14,58,9,V)))
 if(i>=4)a+=b(-630,981,end+703,91,K)+loop(10,j=>at(j*668-456,979,b(0,0,611,91,B,K,9)+loop(17,k=>at(k*34+23,43,e(0,0,12,12,H,V,3)+b(-9,-7,16,2,i===4?'#744362':'#ab7059')))+cable(116,41,247,41,75,12)+cable(339,41,496,41,55,6)))
 return a
}
async function extra(){
 stage=0
 const items=[{key:'Steam',w:240,h:192,seconds:3.2,cells:24,cols:6},{key:'Beacon',w:468,h:62,seconds:2.4,cells:24,cols:4}]
 for(let meta of items){
 let {key,w,h,cells,cols}=meta
 let x=(w+4)*cols,y=(h+4)*Math.ceil(cells/cols),buf=''
 for(let n=0;n<cells;n++){
 let pix=''
 if(key==='Steam')for(let j=0;j<3;j++){
 let t=(n/cells+j/3)%1,alpha=Math.sin(Math.PI*t)*.34,ch=50*Math.sin(4*t+j*2.09)
 pix+=at(-31+j*24+t*45,83-t*129,p('M-49 3Q-20 -2 -41 -12Q-6 -12 -20 -24L-33 -29Q8 -31 15 -25Q3 -10 48 -14L33 -6 52 3Q16 -1 8 6L26 13Q-9 8 -34 13Z','#9586c8')+p('M-25 0L14 -5 -6 -2 16 4Z','#c2bce3'),.33+.86*t,-16+ch*.29,alpha)
 }else for(let j=0;j<17;j++){
 let f=.09+.87*Math.max(0,Math.cos(2*Math.PI*(n/cells-j*.046)))**4
 pix+=at(-208+j*26,0,e(0,0,5,5,gold)+glow(0,0,28,29,'Amber',.63),1,0,f)
 }
 buf+=grp('F'+n,at(n%cols*(w+4)+2+w/2,Math.floor(n/cols)*(h+4)+2+h/2,pix))
 }
 let xml=svg([0,0,x,y],buf)
 fs.writeFileSync(path.join(plates,key+'.svg'),xml)
 await sharp(Buffer.from(xml)).png().toFile(path.join(renders,key+'.png'))
 }
 fs.writeFileSync(path.join(src,'details.json'),JSON.stringify(items,null,2))
}


// Keep origin exact. Only pad the unseen outer edges to a 4x4 BC7 block.
async function writePlate(xml,file,f){
 const out=path.join(renders,file+'.png')
 let img=sharp(xml?Buffer.from(xml):fs.readFileSync(out)),m=await img.metadata()
 let right=(4-m.width%4)%4,bottom=(4-m.height%4)%4
 f.box[2]=(m.width+right)*108/f.ppu
 f.box[3]=(m.height+bottom)*108/f.ppu
 await img.extend({right,bottom,extendWith:'copy'}).png({compressionLevel:6}).toFile(out)
}
async function pack(){
 let runs=[]
 for(let key of names){
 let d=JSON.parse(fs.readFileSync(path.join(src,key+'.json')))
 if(process.env.BB_PAD)for(let f of d.frames)await writePlate(null,key+'_'+f.name,f)
 fs.writeFileSync(path.join(src,key+'.json'),JSON.stringify(d,null,2));runs.push(d)
 }
 let details=JSON.parse(fs.readFileSync(path.join(src,'details.json')))
 fs.writeFileSync(path.join(src,'routes.json'),JSON.stringify({runs,details},null,2))
}
// One sequential run keeps routes.json in sync with every exported layer and cue.
async function main(){
 const args=process.argv.slice(2)
 if(!args.length && !process.env.BB_PACK)throw Error('Run node line.cjs 0 1 2 3 4 5 for a complete export.')
 if(args.some(k=>!/^[0-5]$/.test(k)))throw Error('Expected route numbers from 0 to 5.')
 for(const k of args)await exportRoute(+k)
 await extra()
 await pack()
}
if(require.main===module)main().catch(err=>{console.error(err);process.exitCode=1})

