// BACKBEAT / 母带进阶 · TideHall and StormDeck · offline original art, 108 pixels per unit.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp')
const src=__dirname,out=path.join(src,'../预览'),plates=path.join(src,'分层'),renders=path.join(src,'烘焙')
for(const dir of [out,plates,renders])fs.mkdirSync(dir,{recursive:true})
let seq=100;
const rand=()=>((seq=Math.imul(1664525,seq)+1013904223>>>0)/4294967296),R=(a,b)=>Math.round(a+rand()*(b-a)),pick=a=>a[R(0,a.length-1)],loop=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
const K='#131634',B='#212644',H='#283652',V='#656b8d',A='#f69a66',P='#f08b9b',ice='#81d9df',gold='#ffce70',white='#fff1cd',teal='#299baf',none='none'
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
const {cos,sin,PI}=Math,T=2*PI,ring=(x,y,r,c=K,w=5,o=1)=>e(x,y,r,r,none,c,w,o),circle=(x,y,r,c,s=K,w=0,o=1)=>e(x,y,r,r,c,s,w,o),
seg=(x,y,u,v,c=K,w=4,o=1)=>l('M'+x+' '+y+'L'+u+' '+v,c,w,o),
trans=(x,y,s,a,t=1)=>g('translate('+x+' '+y+') scale('+s+' '+t+')',a),
mirror=(a)=>a+trans(1920,0,-1,a)
const mint='#a6f3d8',coral='#f18775',sea='#339db4',lil='#9ea4e5',brass='#f5b456'
function defs(){
 return dot('grain',K,11,1.65)+dot('sun',white,12,2.25)+dot('shade',K,15,3.25)+
 grad('bay',['#2780bc','#61d6e2','#fdf3cf'])+grad('salt',['#78d6cf','#348bab','#24577d'])+
 grad('pearl',[white,mint,'#3992ac','#295679'])+grad('case',['#4c798f','#225471','#193a5b'])+
 grad('rain',['#85f2e1','#50c9d3','#4b90b8','#bbeedc'])+grad('sky',['#41456c','#767fb6','#e5be99','#ffd992'])+
 grad('dusk',['#759de1','#b8ddec','#ffe4aa','#ffc179'])+grad('fog',['#37365d','#5e6794','#9493b9'])+
 grad('brass',['#fff0aa','#efa551','#8e5a60','#573655'])+grad('chrome',['#425174',lil,'#56587a','#212141'],'linear',false)+
 grad('disc',['#49476f',K,'#262744','#33355c'])+grad('iron',['#7c7c98','#444968','#242943'])+
 grad('plank',['#21364e','#365368','#3c596d','#365469','#202e49'])+grad('steel',['#282944','#454665','#504c68','#404260','#292947'])+
 grad('glow',[[white,.85],[gold,.32],[A,0]],'radial')+grad('flux',[[white,.8],[lil,.38],[ice,0]],'radial')
}
function xml(box,body){return '<svg xmlns="http://www.w3.org/2000/svg" width="'+box[2]+'" height="'+box[3]+'" viewBox="'+box.join(' ')+'"><defs>'+defs()+'</defs>'+body+'</svg>'}
function disc(x,y,s,lab){
 return at(x,y,circle(0,0,100,url('disc'),K,8)+loop(8,i=>ring(0,0,46+i*6,K,2.4,.78))+p('M-95 -12L-74 -61 -53 -77 94 12 71 66Z',lil,K,0,.27)+p('M-96 -4L76 53 65 68Z',ice,K,0,.27)+ring(0,0,87,lab,2,.7)+circle(0,0,41,lab,K,5)+circle(0,0,8,K)+l('M-28 1Q-19 -36 15 -24',white,5),s)
}
function whale(c,s=K,w=5){
 return p('M-120 -59Q-54 -71 -6 -18Q46 -78 137 -61Q95 -41 80 -13Q69 8 31 14L16 55 -12 57 -28 10Q-85 2 -87 -25Z',c,s,w)+p('M-97 -48Q-42 -38 -22 -6Q-50 -22 -74 -24ZM15 -5Q55 -48 103 -50Q72 -30 62 -16Z',s,s,0,.46)
}
const bolt=(c,s=K,w=6)=>p('M-15 -107H71L-5 -13 54 -20 -72 114 -25 21 -81 37Z',c,s,w)
function gull(x,y,s,col=K){return at(x,y,p('M-55 -14Q-31 -19 -4 -2Q19 -24 60 -25Q17 -12 -5 11Q-28 -6 -55 -14',col),s,-8)}
function cloud(x,y,s,c,t){
 return at(x,y,p('M-298 0L-209 -24Q-193 -55 -139 -41C-120 -104 -63 -77 -54 -82C-4 -183 109 -155 124 -67Q195 -82 216 -26L302 -11 348 1H-78L-152 12Z',c)+p('M-196 -13Q-126 -12 -103 -29Q-67 -17 -54 -42Q-12 -26 16 -54Q105 -31 106 -96Q134 -63 120 -39Q180 -42 203 -12L267 -7 53 -3Z',t,K,0,.48)+p('M-73 24L60 11 242 24Z',c),s)
}
function bay(){
 let a=b(-560,-260,3040,809,url('bay'))+b(-560,-260,3040,430,url('sun'),K,0,.18)
 a+=e(1140,185,355,312,url('glow'))+loop(11,j=>cloud(-463+j*281,R(78,292),R(42,154)/100,white,'#a3dcdc'))
 a+=loop(3,j=>loop(15,i=>{let x=-562+i*214,base=335+j*9,h=R(13,63)+(i===5?116:0)
 return at(x,base,p('M-199 31L-59 -29 -19 -22 19 -48 72 -27 188 19Z',j?'#5695ae':'#94c4c6')+loop(5,n=>b(n*27-52,-h+R(-13,21),R(12,26),h+28,j?'#7cb7bf':'#a7cac6')),.85)}))
 a+=b(-560,344,3040,211,url('salt'))+loop(210,j=>b(R(-600,2430),R(344,481),R(5,113),R(1,4),j%3?mint:'#20658f',K,0,.46))
 for(let [x,s,c] of [[788,1.12,coral],[886,.61,mint],[1147,1.05,gold],[1070,.55,coral],[962,.36,white]]){
 a+=at(x,379,p('M-58 -8L78 -18 32 3H-35Z','#2e6486')+seg(0,-140,0,0,'#2e6486',3)+p('M-6 -128L-70 -19 -6 -25Z',c,'#416989',3)+p('M5 -112Q49 -96 55 -27L6 -31Z',white,'#416989',2)+l('M-47 -58L-6 -61M-35 -75L-4 -77',white,6),s)
 }
 return a+gull(871,115,.72,H)+gull(820,92,.43,H)+gull(1074,145,.48,H)
}
function canopy(){
 // water feeds are cut into the lip of the spiral amphitheatre
 let bank=p('M-580 444V-303H-38Q187 -181 505 87C606 187 706 256 745 291L678 329Q450 98 -142 82L-220 441Z',url('case'),K,12)
 bank+=p('M-321 -276L-85 -222Q211 -140 628 211L440 126 143 53Z',url('grain'))+
 p('M-292 69C-101 -4 291 -64 670 256Q225 41 -257 138Z',url('pearl'),K,9)
 bank+=l('M-343 97Q123 -74 601 207',white,10)+l('M-278 143Q218 9 636 240',K,15)+l('M-278 143Q218 9 636 240',mint,4)
 bank+=loop(11,i=>{let x=-240+i*79,y=54+.00055*(x-121)**2
 return at(x,y,b(-23,-20,46,36,K,K,3,1,9)+b(-15,-13,30,13,i%2?gold:white),1,(x-121)*.056)})
 bank+=p('M-568 501V76L-132 82Q-1 318 528 409L672 497Z',url('case'),K,13)
 bank+=p('M-243 433Q-140 235 -134 99Q58 301 378 396Z',url('shade'))
 return mirror(bank)+mirror(p('M789 386C731 288 678 86 311 -47Q452 -83 541 -1C758 156 723 273 789 386Z',url('pearl'),K,9)+p('M731 316Q621 183 491 -142Q656 -51 657 37Z',url('pearl'),H,7)+l('M522 -11Q642 79 731 191',gold,6))
}
function rib(){
 return p('M-19 12Q-150 -121 -175 -379Q-99 -362 -62 -273C-16 -166 -30 -83 23 -9Z',url('pearl'),K,9)+
 p('M-149 -340L-37 -65Q-91 -165 -114 -197Z',sea)+l('M-158 -355Q-139 -237 -69 -111',white,9)+p('M-79 -276Q-51 -207 -49 -148L-90 -232Z',url('grain'))+
 p('M-177 -388L-115 -353 -142 -316 -168 -322Z',gold,K,7)+circle(-144,-348,9,H)
}
function whalebass(){
 return mirror(p('M950 432L824 408Q768 325 575 278Q744 267 840 318L802 231Z',url('case'),K,10)+l('M776 329L667 298 830 371',gold,8))+
 at(960,322,disc(0,0,1.31,coral)+ring(0,0,136,mint,5)+ring(0,0,142,K,5)+loop(28,i=>at(0,0,b(-4,-125,8,i%4?6:14,i%4?ice:gold),1,i*360/28))+
 at(-3,7,whale(white,K,10),.76,-8)+p('M-26 -27Q-41 -79 -59 -73Q-32 -88 -26 -27M9 -32Q26 -115 58 -81Q28 -80 9 -32M-11 -49Q-24 -95 -4 -99Z',mint),1)
}
function person(i,small=false){
 let c=pick([K,B,H,'#26395c']),d=pick([gold,coral,ice,mint]),r=R(-16,14)
 return at(0,0,p('M-29 82L-23 20 -10 13V0H11V13L25 22 39 83Z',c,K,4)+circle(0,0,18,c,K,4)+l('M-18 29L-39 5 -47 -29 M19 28L39 6 49 -29',c,12)+circle(47,-29,7,c)+circle(-47,-29,7,c)+
 (i%3===1?p('M-19 1Q-18 -23 13 -15L30 -3Z',d,K,3):p('M-16 -12L-19 -22 0 -18 17 -25 15 -8Z',c))+
 (i%4==0&&!small?at(1,-50,b(-53,-26,107,51,d,K,6,1,4)+at(0,1,whale(B,K,4),.32),1,r*.34):l('M-47 -29L-56 -57',d,6))+l('M-20 20L-4 22 11 19',d,3),1,r*.48)
}
function stands(){
 let side=p('M-567 223C-271 193 -51 214 635 418L790 521H-569Z',url('case'),K,10)
 side+=l('M-541 191Q-26 175 645 411',K,17)+l('M-542 190Q-26 174 645 410',gold,6)
 for(let j=0;j<2;j++){
 side+=loop(37,i=>{let x=i*31-519;return at(x,242+j*66+R(-10,10)+.19*x+.00017*x*x,person(i,true),.44+.115*j)})
 side+=l('M-557 '+(280+j*64)+'Q-42 '+(192+j*98)+' 630 '+(429+j*53),B,20)
 }
 side+=at(48,262,b(-78,-152,159,339,B,K,11,1,18)+disc(0,-64,.68,gold)+disc(0,89,.72,ice),1,-14)
 return mirror(side)
}
function skybase(){
 let a=b(-560,-260,3040,810,url('dusk'))+circle(1067,206,117,white)+e(1067,206,543,437,url('glow'))
 a+=loop(12,i=>cloud(-510+i*286,R(131,243),R(48,132)/100,white,'#eccda6'))
 a+=loop(9,j=>{let x=j*386-500;return at(x,R(301,320),b(-33,0,73,202,'#847689')+b(-26,-77,42,185,'#977f83')+b(-6,-105,5,28,'#80697f')+loop(4,i=>b(2,-65+13*i,15,5,gold)),.9)})
 a+=loop(12,i=>cloud(-551+i*292,R(343,402),R(54,101)/100,'#ffdfb0','#d8a593'))
 return a+b(-558,363,3040,194,'#c7988c')+b(-561,378,3040,144,url('grain'),K,0,.13)
}
function squall(){
 let a=b(-560,-260,3040,568,url('sky'))+b(-560,-255,3040,383,url('shade'),K,0,.12)
 a+=loop(16,i=>cloud(-530+i*199,R(136,219),R(56,94)/100,'#d4bdba','#897e9f'))
 a+=loop(2,j=>loop(10,i=>at(-535+i*300,R(-89,56)+j*42,cloud(0,0,1,j?'#495079':'#333659',j?'#767caa':'#555f8d'),R(56,134)/100,178)))
 a+=loop(9,j=>{let x=j*388-509;return at(x,R(236,370),cloud(0,0,1,'#e6d3c3','#b791a3'),1)})
 return a+loop(65,j=>at(R(-505,2390),R(23,279),p('M0 0L248 -7 330 -1Z',white),R(26,112)/100,-7,.17))
}
function fargrid(){
 let a=loop(11,i=>{let x=i*320-521,y=R(211,305),s=R(25,49)/100
 return at(x,y,p('M-18 501L-6 0H6L18 501Z','#6f6b8b')+loop(3,j=>at(0,0,p('M-3 12L-21 -66 12 -238 11 -93 6 -4Z','#f4d8c7','#6e6d89',5),1,j*120+x*.07))+circle(0,0,14,'#726d89'),s)})
 a+=b(-570,390,3050,134,'#8288a7')+loop(13,i=>cloud(-570+i*261,R(384,445),R(56,114)/100,'#c4c2d2','#8086aa'))
 a+=mirror(p('M-450 278L803 408 883 512H-450Z',url('iron'),K,8)+p('M-496 230L729 378 815 409 -369 288Z',H,K,8)+l('M-557 223L734 380',gold,4)+loop(12,j=>at(j*101-489,300+j*12,b(-41,-28,47,142,H,K,5)+p('M-40 -28H7L-4 74Z',V),1,-18)))
 return a+mirror(p('M598 498L605 138H626L641 502Z',H,K,5)+b(588,131,60,29,brass,K,6)+b(607,82,16,50,H,K,4)+loop(4,i=>b(594,98+i*8,41,4,B))+l('M618 174Q789 356 957 411',B,4))
}
function blade(){
 return p('M-14 27L-73 -245 -28 -487 53 -536 83 -430 58 -257 22 11Z',url('iron'),K,11)+p('M-25 -476L47 -519 73 -431 52 -355 -44 -348Z',url('brass'),K,5)+
 p('M-45 -337L45 -324 2 -36Z',url('grain'))+loop(6,i=>at(-47+i*5,-311+i*31,p('M0 0L82 3 68 16 3 10Z',K)))+l('M-54 -246L-19 -461 32 -499',white,6)+p('M24 -465L-16 -400 14 -410 0 -371 48 -439 16 -429Z',K)
}
function coil(){
 let a=p('M-192 314L-79 -183 51 -183 156 322Z',url('iron'),K,12)+p('M-179 262L-78 -157 -29 -151 -41 224Z',url('shade'))
 a+=b(-45,-346,90,254,url('chrome'),K,9)+loop(5,j=>at(0,-148-j*41,b(-96+j*8,-18,192-j*16,30,H,K,8,1,10)+b(-87+j*8,-12,175-j*16,6,j%2?lil:gold)))
 a+=b(-88,-356,176,31,url('brass'),K,9,1,11)+p('M-40 -369L-28 -433 0 -450 15 -372Z',url('chrome'),K,7)
 a+=loop(5,j=>at(-148+j*19,125-j*7,p('M-50 0L-34 -96 11 -114 22 0Z',url('brass'),K,8),1,-23))
 return a+circle(0,0,141,url('iron'),K,12)+disc(0,0,1.22,brass)+ring(0,0,136,brass,7)+loop(16,i=>at(0,0,b(-7,-145,14,17,K)+b(-4,-141,8,6,white),1,i*22.5))+at(0,0,bolt(gold,K,10),.76)
}
function wires(){
 return mirror(l('M-511 21Q-53 323 308 39M-481 29Q-96 367 317 70',K,13)+l('M-329 138Q-29 353 4 272 M413 365Q514 420 620 206',H,8))
}
function motors(){
 let a=mirror(p('M-556 192L-154 212 72 305 384 378 672 425 752 506H-556Z',url('iron'),K,10)+
 loop(9,j=>at(j*129-501,252+j*23,b(-68,-11,129,126,H,K,7)+b(-55,0,92,15,K)+b(-54,-3,28,7,brass)+loop(6,i=>b(-52+14*i,33,7,64,K)),1,9))+
 at(523,401,p('M-127 45L-100 -73H66L129 47Z',url('iron'),K,8)+loop(9,i=>b(-75+i*15,-45,8,57,K))+b(-76,-65,83,9,gold),1,6))
 a+=at(960,430,p('M-306 65L-201 -18 -124 -22 -87 -65H87L124 -22 201 -18 306 65Z',url('iron'),K,9)+b(-92,-25,184,66,K)+loop(14,j=>b(-81+j*12,-13,8,38,j%3?V:gold)))
 return a
}
function tag(x,y,isStorm){
 let d=isStorm?'M-79 -15L-73 16 -37 -17 -60 15 -28 -11 -18 -9 -36 11 -8 6 10 -18 -4 12 23 7 M21 -15L75 -18 42 -10 28 16 47 11':'M-89 -15L-60 -17 -77 13 -50 10 -32 -14 -24 7 -6 -13 -11 13 7 3 25 -16 29 8 58 -15 40 14 75 4'
 let c=isStorm?brass:mint
 return at(x,y,g('skewX(-14)',l(d,K,13)+l(d,c,6)+p('M-87 23L86 13 13 22 47 23 -75 32 -42 26Z',c)+loop(8,i=>circle(i%2?91+8*sin(i*9):-98+10*cos(i*6),14*sin(i*2),1.25+i%3,c))),.98,-6,.86)
}
function fascia(storm){
 let c=storm?brass:mint
 let a=b(-559,455,3050,69,B,K,8)+loop(22,i=>at(i*151-516,485,b(-68,-22,136,48,H,K,6)+loop(7,j=>b(-55+j*16,-12,8,27,K))+b(-55,-19,33,4,c)))
 a+=mirror(p('M-565 431L77 429 366 441 602 435 748 458 773 495H-566Z',url(storm?'iron':'case'),K,8)+l('M-391 437L72 435 366 449 600 444 722 461',c,6)+loop(11,i=>at(i*109-516,477,b(-44,-9,85,14,K)+b(-40,-5,32,5,c,K,0,.47))))
 a+=at(960,473,p('M-307 34L-232 -39H232L307 34Z',K,K,9)+b(-214,-32,428,60,B,c,3,1,7)+g('skewX(-13)',txt(0,17,storm?'VOLT   /   25':'LYRA   /   24',49,c,'middle',4))+loop(2,j=>at(j?173:-173,1,storm?bolt(c):whale(c),storm?.19:.22)))
 return a
}
function floor(storm){
 let c=storm?'#efbd86':'#7acacb',d=storm?lil:mint
 let a=b(-560,499,3040,510,K)+b(-560,510,3040,442,url(storm?'steel':'plank'))+b(-560,548,3040,368,url('grain'),K,0,.067)
 a+=loop(12,i=>{let x=(i-5.5)*(storm?312:278);return at(960,0,l('M'+x+' 549L'+x*1.125+' 919',K,5,.32)+l('M'+(x+4)+' 549L'+(x*1.125+5)+' 919',white,2,.13)+loop(3,j=>b(x+24+j*16,561,9,4,H)))})
 if(storm)a+=loop(2,j=>b(-563,654+j*148,3040,3,K,K,0,.26))+mirror(loop(6,j=>at(214+j*57,734,p('M-42 -37H-9L39 0 -9 37H-42L5 0Z',lil),1,0,.075)))
 else a+=loop(9,i=>b(-562,585+i*37,3040,2,K,K,0,.23)+b(-562,587+i*37,3040,2,ice,K,0,.054))
 a+=loop(59,i=>at(R(-445,2220),R(573,887),p('M-5 0L123 -10 100 -5 221 -8 33 2Z',i%3?white:K),R(35,172)/100,R(-5,1),.061))
 a+=loop(5,i=>at(493*i-73,549,p('M0 0H185L-199 366H-412ZM209 0H242L-143 366H-175Z',storm?K:gold),1,0,storm?.087:.052))
 let logo=ring(0,0,269,c,4)+ring(0,0,235,c,7)+ring(0,0,223,c,2)+loop(48,i=>at(0,0,b(-4,-260,8,i%4?8:18,c),1,i*7.5))+(storm?at(0,0,bolt(c,c,0),1.58):at(0,0,whale(c,c,0),1.42)+l('M-148 78Q-83 115 -18 89T135 82M-96 123Q-65 148 -19 132T90 123',c,11))
 a+=trans(960,735,1.235,g('',logo,.16),.54)
 a+=b(-562,510,3040,36,B)+b(-562,925,3040,26,B)
 a+=loop(2,i=>b(85,i?915:546,1750,6,c,K,0,.67)+b(85,i?923:538,1750,5,K,K,0,.7))
 a+=mirror(b(81,547,8,373,c,K,0,.69)+loop(17,i=>b(43,550+i*22,27,9,d,K,0,.4))+b(85,550,58,14,c,K,0,.7)+b(85,902,58,14,c,K,0,.7))
 a+=loop(2,i=>at(i?1548:372,528,b(-132,-14,264,28,H,K,3)+txt(1,8,'SC   /   '+(storm?25:24)+'     01',21,white,'middle',3)))+
 loop(5,i=>at(115+i*432,938,txt(0,7,String(i*4).padStart(2,'0'),17,white)+b(24,-4,22,5,c)+(i<4?loop(15,j=>b(70+j*23,-5,3,j%4?5:12,d,K,0,.55)):'')))
 return a
}
function trim(storm){
 let a=b(-560,949,3040,411,K)+b(-560,956,3040,165,url(storm?'iron':'case'))+b(-558,962,3040,6,storm?gold:ice,K,0,.55)
 a+=loop(9,i=>at(i*390-590,1031,b(-179,-49,361,99,B,K,8)+loop(13,j=>b(-143+j*23,-32,11,62,K))+b(-143,-45,93,6,H)))
 if(storm)a+=mirror(at(180,1065,b(-150,-83,300,234,K)+loop(8,i=>at(i*34-137,-69,p('M0 0H24L63 94H41Z',i%3?V:brass)))+b(-170,12,347,18,H),1,-4)+l('M274 987Q617 1191 964 1001',K,15)+l('M274 1002Q623 1147 964 1008',V,7))
 else a+=mirror(l('M-20 1088Q276 905 701 1041T1111 1058',K,19)+l('M-20 1088Q276 905 701 1041T1111 1058','#ae847a',10)+at(197,1094,ring(0,0,102,K,56)+ring(0,0,102,coral,40)+loop(4,i=>at(0,0,b(-19,-121,38,38,white,K,4),1,i*90)),1,24))
 return a+at(960,1019,b(-151,-46,302,123,H,K,9,1,13)+loop(17,j=>{let h=15+17*cos(j*1.4)**2;return b(-132+j*16,-h,8,2*h,storm?lil:ice,K,0,.68)}))
}
const platesMeta=[],details=[],jobs=[]
function paintFile(id,box,art){
 const buf=xml(box,art)
 fs.writeFileSync(path.join(plates,id+'.svg'),buf)
 jobs.push(async()=>sharp(Buffer.from(buf)).png().toFile(path.join(renders,id+'.png')))
}
function plate(id,box,art){platesMeta.push({id,box});paintFile('MD_'+id,box,art)}
function loopFile(id,w,h,cols,cells,seconds,draw){
 let key='MD_'+id
 details.push({key,w,h,cols,cells,seconds})
 const box=[0,0,cols*(w+4),Math.ceil(cells/cols)*(h+4)]
 paintFile(key,box,loop(cells,i=>at(2+w/2+i%cols*(w+4),2+h/2+Math.floor(i/cols)*(h+4),draw(i/cells))))
}
function animations(){
 // water lines move within a fixed lip and a fixed foam line
 loopFile('Cascade',204,300,5,20,1.25,t=>{
 let a=p('M-87 -137Q-85 -16 -95 115L85 132Q74 -25 89 -137Z',url('rain'),sea,3)
 a+=loop(19,i=>{
 let x=-76+i*8.3,k=(t*([1,2,2][i%3])+i*.347)%1,y=-134+k*233
 return l('M'+x+' -135l'+(4*sin(i))+' 248',i%2?white:sea,i%3?3:6,.31)+at(x,y,p('M0 -2L2 10 -2 35 -3 4Z',white),1,0,sin(PI*k)*.91)})
 return a+loop(9,i=>{let y=113+6*sin(7*i+T*t);return e(-76+i*18,y,19,16+5*cos(i+T*t),i%3?mint:white)+circle(-69+i*19,y-24-6*cos(i+T*t),4,white)})
 })
 loopFile('Fans',378,184,5,20,1.5,t=>{
 let a=''
 for(let j=0;j<7;j++){
 seq=1242+233*j
 a+=at(-129+j*43,4+sin(T*t-j*.77)*8,person(j),.68,3*sin(T*t+j))}
 return a
 })
 loopFile('Glitter',292,80,4,16,2,t=>loop(16,i=>{
 let z=.5+.5*cos(T*t+i*4)
 return at(-122+(i*39)%244,24*sin(i*3),p('M-23 1L-3 -2 0 -11 3 -2 23 1 2 2 -1 11 -3 2Z',white),.79*z+.14,0,.85*z+.06)}))
 loopFile('Flux',392,136,5,20,2.5,t=>{
 let w=.5+.5*sin(t*T),a=e(0,0,192,64,url('flux'),K,0,.24+.58*w)
 let q='M-182 19L-143 5 -122 10 -68 -26 -85 2 -19 -13 -36 9 41 -8 29 11 109 -28 88 1 137 -8 130 5 186 -22'
 return a+at(0,sin(T*t)*5,l(q,lil,14,.42)+l(q,white,4)+l('M41 -8L23 -20 81 -40M-65 -4L-15 29 -39 21 -14 42',white,3),.98,0,.25+.73*w)
 })
 loopFile('Slip',336,116,4,16,1.5,t=>loop(8,i=>{
 let f=(t+i*.241)%1
 return at(108-211*f,35*sin(i*8)+11*f,p('M-55 0Q-21 -4 56 0L12 3Z',white),.22+.77*sin(PI*f),-8,.81*sin(PI*f)+.035)}))
 loopFile('Rotor',228,228,5,20,1.5,t=>at(0,0,loop(3,i=>at(0,0,p('M-7 8L-19 -29 -10 -67 8 -101 5 -36 7 1Z',white,H,4)+p('M-12 -68L9 -103 7 -70Z',brass,H,2),1,i*120))+circle(0,0,13,brass,H,5),1,120*t))
 loopFile('Streamer',248,92,4,16,1,t=>{
 let s=12*sin(t*T),q=14*cos(t*T)
 function band(i){return 'M-107 '+(i-10)+' C-60 '+(s+i-9)+' 24 '+(q+i-9)+' 106 '+(i+s-6)}
 return l(band(0),K,27)+l(band(0),brass,19)+l(band(0),white,4)+l(band(19),H,6)+l(band(19),lil,3)
 })
}
function artwork(){
 const sky=[-552,-252,3024,792],floorBox=[-552,504,3024,492],lower=[-552,864,3024,468]
 seq=7011
 plate('Lagoon',sky,bay());plate('Arches',sky,canopy());plate('FanRib',[-192,-400,232,436],rib())
 plate('Bass',[552,160,816,304],whalebass())
 plate('Seats',sky,stands())
 plate('Spray',[-188,-232,372,248],loop(13,i=>at(0,0,p('M-8 0Q-10 -86 -1 -201Q16 -154 4 -65L5 0Z',i%3?mint:white,sea,2)+circle(0,-213,5,white),.78+.18*sin(i*8),i*9-54)))
 plate('Pennant',[-108,-80,216,168],b(-5,0,10,88,K)+b(-95,-53,190,101,H,K,7,1,12)+b(-84,-43,168,80,B,mint,4,1,8)+at(-1,2,whale(mint),.56))
 plate('Dawn',sky,skybase());plate('Anvil',sky,squall());plate('Horizon',sky,fargrid());plate('Fin',[-96,-560,200,604],blade())
 plate('Coil',[-228,-464,424,816],coil());plate('Lines',sky,wires());plate('Bank',sky,motors())
 plate('Copper',[-200,-178,400,356],e(0,0,198,173,url('glow'))+ring(0,0,137,white,6)+loop(16,i=>at(0,0,b(-5,-144,10,19,white),1,i*22.5)))
 plate('BrassSky',sky,loop(15,i=>at(R(-416,2399),R(85,312),gull(0,0,.76,H),R(49,107)/100,R(-12,16))))
 for(let s of [0,1]){
 let n=s?'Volt':'Lyra'
 plate(n+'Grille',[-552,384,3024,160],fascia(s))
 plate(n+'Ground',floorBox,floor(s))
 plate(n+'Rim',lower,trim(s))
 }
 animations()
}
const layers=['Sky','Streetwall','Ambient','Ground','Rim','WingL','WingR'].map(name=>({name,amount:0}))
function rig(storm,phase){
 const n=(storm?'StormDeck':'TideHall')+['','Phase','Clear'][phase],ticks=[36,42,48][phase],parts=[]
 function add(id,order,p,flip=false,lag=0,layer=1){
 let key=(f,[x=0,y=0,r=0,s=1,a=1])=>({f,x,y,r,s,a})
 let poses=Array.isArray(p[0])?p:[p],keys=[key(0,poses[phase]||p)]
 if(poses.length>1){
  let a=key(0,p[phase]),b=key(ticks,p[phase+1])
  if(lag)keys.push(key(lag,p[phase]))
  for(let [u,v] of [[.16,.08],[.48,.55],[.83,.967]]){
   let z={f:Math.round(lag+u*(ticks-lag))}
   for(let k of ['x','y','r','s','a'])z[k]=a[k]+(b[k]-a[k])*v
   keys.push(z)
  }
  keys.push(b)
 }
 parts.push({id,name:id+'_'+parts.length,sort:order,layer:layers[layer].name,keys,flip})
 }
 let loopAt=(id,sort,...p)=>add('MD_'+id,sort,p,false,0,2)
 if(!storm){
 add('Lagoon',-211,[0,0],false,0,0)
 for(let x of [705,1220])loopAt('Glitter',-210,x,380)
 for(let k=0;k<2;k++){
 let x=a=>k?1920-a:a,d=k?-1:1
 for(let j=0;j<3;j++){
 let u=x(126+144*j),v=129+j*34
 add('MD_Cascade',-209+j,[[u,v-87,0,.62],[u,v+36,0,1.08],[u,v+53,0,1.32],[u,v-51,0,.68]],k===1,j*3,2)
 }
 }
 add('Arches',-206,[0,0])
 for(let k=0;k<2;k++){
 let x=a=>k?1920-a:a,d=k?-1:1
 add('Spray',-199,[[x(491),386,0,.4,0],[x(491),386,0,.4,.52],[x(491),386,-14*d,1.29,.93],[x(491),386,5*d,.46,.18]],k===1,3)
 for(let j=0;j<4;j++){
 let u=x(820-j*17),y=423-j*4
 add('FanRib',-204+j,[-55+j*5,-52+j*13,-48+j*26,-58+j*11].map(r=>[u,y,r*d,1.05+.064*j]),k===1,j*3)
 }
 }
 add('Bass',-200,[[0,205],[96,13,0,.9],[0,-47],[96,-77,0,.9]],false,2)
 add('Seats',-199,[0,0])
 for(let k=0;k<2;k++){
 let x=a=>k?1920-a:a,d=k?-1:1
 for(let j=0;j<3;j++){
 let u=x(168+j*262),y=360+27*j
 add('MD_Fans',-198+j,[[u,y+64,4*d],[u,y,4*d],[u,y-12,4*d],[u,y-26,4*d]],k===1,(j+k)*4,2)
 }
 for(let j=0;j<2;j++){
 let u=x(248+j*297),y=350+j*48
 add('Pennant',-193+j,[[u,603],[u,y+55,-13*d,.72],[u,y-22,7*d,.77],[u,y-86,-7*d,.95]],k===1,(j+k)*5)
 }
 }
 }else{
 add('Dawn',-211,[0,0],false,0,0)
 add('Anvil',-210,[[0,-121,0,1,.52],[0,-21,0,1,.83],[0,44,0,1,1],[0,-189,0,1,0]],false,0,0)
 add('BrassSky',-209,[[-119,0,0,1,0],[-119,0,0,1,0],[-119,0,0,1,0],[10,-11,0,1,1]],false,6,0)
 add('Horizon',-208,[0,0])
 for(let k=0;k<2;k++){
 let x=a=>k?1920-a:a,d=k?-1:1
 loopAt('Rotor',-205,x(616),145,.69*d,.89)
 for(let j=0;j<2;j++){
 let u=x(811-203*j),y=87+j*159
 loopAt('Slip',-206,u,y,0,j?.77:1.13,.63)
 }
 let v=x(297)
 for(let j=0;j<4;j++)add('Fin',-204+j,[-74+j*15,-46+j*31,-69+j*45,-76+j*19].map(r=>[v,324,r*d,.89+j*.046]),k===1,j*3)
 add('Coil',-200,[[-23,392],[-12,307],[-22,271],[-2,350]].map(([r,y])=>[v,y,r*d,.98]),k===1,1)
 add('Copper',-199,[[v,392,0,.98,0],[v,307,0,.98,.13],[v,271,0,.98,.75],[v,350,0,.98,0]],k===1,1)
 add('MD_Flux',-198,[[x(551),63,-6*d,0],[x(551),63,-6*d,.61],[x(551),92,-6*d,1.28],[x(551),30,0,0]],k===1,6,2)
 }
 add('Lines',-201,[0,0]);add('Bank',-193,[0,0])
 loopAt('Streamer',-206,519,95,-8,.78)
 loopAt('Streamer',-206,1414,95,-8,.78)
 }
 let prefix=storm?'Volt':'Lyra'
 add(prefix+'Grille',-182,[0,0]);add(prefix+'Ground',-170,[0,0],false,0,3)
 add(prefix+'Rim',-160,[0,0],false,0,4)
 add('Wings',-150,[-204,540],false,0,5);add('Wings',-150,[2124,540],true,0,6)
 return {n,ticks,parts}
}
async function main(){
 artwork()
 const runs=Array.from({length:6},(_,j)=>rig(j>2,j%3)),kit={runs,plates:platesMeta,layers,details}
 fs.writeFileSync(path.join(src,'kit.json'),JSON.stringify(kit,null,2))
 fs.writeFileSync(path.join(src,'kit.js'),'window.Kit='+JSON.stringify(kit)+';')
 for(let job of jobs)await job()
 console.log(runs.map(r=>[r.n,r.parts.length]),platesMeta.length,details.length)
}
main().catch(e=>{console.error(e);process.exitCode=1})
