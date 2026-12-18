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
 let x=-120,str=''; while(x<2020){let w=R(minW,maxW),y=R(top-maxH,top+maxH),c=pick(fill),d=R(12,w/2+9)
 str+=b(x,y,w+1,650-y,c)+b(x+w*.72,y,w*.28,650-y,K,K,0,.24)+b(x+8,y-d*.3,w*.6,d*.3+2,c)+b(x+w*.3,y-d*.46,w*.21,d*.5,c)
 if(rand()<.54)str+=l('M'+(x+d)+' '+y+'v-'+R(30,90)+'m-8 13h18',c,2)
 if(rand()<.22)str+=b(x+6,y+10,w*.51,3,pick([P,ice,lilac]),K,0,.47)
 for(let i=0;i<w-14;i+=density)for(let j=0;j<Math.min(520-y,170);j+=density*1.4){
 if(rand()<chance)str+=b(x+i+6,y+j+20,density*.45,R(2,density*.83),pick([lilac,ice,A,'#f493bd']),K,0,rand()*.41+.12)}
 if(w>65&&rand()<.49)str+=b(x+w*.74,y+20,w*.15,106,url('dots'),K,0,.52)
 x+=w-1}
 return str
}
function horizon(mode){
 let [x,y,r]=[[1142,193,58],[1140,230,61],[1033,167,38],[815,184,112],[340,250,77],[340,250,77]][mode]
 let str=b(-110,-92,2140,760,url('Sky'))+b(-105,-80,2130,550,url('dots'),K,0,.21)+loop(112,()=>e(R(0,1970),R(-30,320),R(1,2),1.4,ice,K,0,R(2,6)*.1))+loop(12,()=>cross(R(80,1890),R(18,259),lilac,R(25,59)*.01))
 if(mode<4)str+=glow(x,y,r*3.4,r*3.25,'Rose',.58)+e(x,y,r,r,url('Moon'))+e(x,y,r*.94,r*.94,url('paper'),none,0,.55)+loop(10,i=>b(x-r,y+(i+1)*.087*r,r*2,i*.48,'#653867',K,0,.55))
 str+=loop(21,()=>at(R(-20,1900),R(75,317),p('M-215 4L-29 -5 34 -6 23 -2 122 -1 28 3 38 6 -103 10 -79 3Z',pick([V,'#d17999','#d59791'])),R(2,10)*.1,-4,.37))
 let t=[312,277,306,377,302,302][mode]
 str+=buildings(t,62,25,75,['#594172','#634d83','#77517e'],.19,9)+b(-76,180,2100,305,url('Mist'))+buildings(t+49,84,58,112,['#302957','#46305a','#473765'],.32,11)
 if(mode<4)str+=mast(...[[926,54,1.03],[1468,30,.98],[1262,83,.63],[1290,-52,1.62]][mode])
 str+=buildings(t+129,67,68,158,['#1f1b3b','#231d3c','#2e2546'],.25,12)+b(-90,300,2100,300,url('Ink'))
 if(mode===5)str+=loop(21,j=>loop(4,i=>b(742+j*14,294+i*8,7,5,(i+j)%4===1?gold:'#de83af',K,0,(i+j)%3?.88:.19)))+glow(835,303,132,79,'Amber',.39);return grp('Skyline',str)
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
function street(alt){
 let a=roofBlocks(530,-41,.75)+roofBlocks(1230,157,.64)+roofBlocks(1481,-76,1.14)+roofBlocks(1770,-54,1.11)+b(-80,-60,2090,604,url('Ink'))+pole(777,227,.61)+pole(1162,204,.61)+cable(768,222,1165,202,42,2)+cable(765,221,1167,191,68,2)+fence(540,410,960)+b(469,476,813,74,B,K,4)
 a+=b(1372,234,698,305,'#312647',K,6)+shutter(1573,242,449,298)+beam(1355,190,687,73)+loop(6,i=>b(1386+i*25,278,13,196,H))+vent(1784,362,1.06)+posters(1449,344,.9,10)+posters(1390,393,.83,-7)+stair(1501,35,.98)
 a+=pole(636,35,1.12)+cable(623,29,1441,-59,122,8)+cable(625,39,1450,-58,144,3)+cable(625,59,1665,-37,80,4)+cable(-100,-70,635,65,92,9)+cable(-77,-69,630,95,105,3)+shoes(1067,110,.69)
 a+=storefront(alt)+l('M1304 548V168Q1304 139 1332 139H1672',K,20)+l('M1297 488V170Q1297 131 1335 131H1600','#644873',5)+traffic(1333,140)
 a+=at(1558,139,b(-148,-44,336,87,B,K,10)+b(-140,-36,321,71,none,'#976689',4)+txt(-28,22,'98.6 FM',63,'#cb91a7')+at(118,0,arrow('#c58193'),.65,-21),1,-7)+at(1619,233,l('M-165 0H209',K,28)+lightbar(-145,0,0,ice,270),1,0)+at(652,304,arrow('#997291'),.78,13)+b(590,401,102,119,B,K,5)+b(582,401,120,19,V,K,4)+loop(5,i=>b(612+13*i,435,5,63,H))+l('M778 532H1178',V,5)
 a+=glow(425,189,402,194,'Rose',.11)+glow(1499,243,350,171,'Cold',.12)+p('M63 320H380L506 517H-58Z',url('Pool'),K,0,.67)+p('M1431 248H1681L1850 520H1328Z',url('Pool'))+scrape(113,328,90,107,61,V)+scrape(1718,359,137,150,41,K);return grp('Corner',a)
}
function deck(mode){
 const rad=mode>=4,cap=[P,lilac,A,ice,'#cd6b94',A][mode],cx=960,xmin=85,xmax=1835,top=550,bt=919,begin=522,end=941
 let a=b(-94,begin,2120,684,url('Deck'))+b(-94,begin,2120,420,cap,K,0,.035)
 // scored slabs and receding plane
 let cols=[316,392,220,455,279,279][mode]
 for(let d=-7;d<7;d++){
 let x=cx+cols*d
 a+=l('M'+x+' 524L'+(x+cols*d*.53)+' 951',K,3,.38)+l('M'+(x+3)+' 524L'+(x+cols*d*.53+4)+' 950','#9589af',1,.18)
 }
 let rows=[[605,792],[652,858],[581,634,702,798,914],[607,757,899],[617,827],[617,827]][mode]
 for(let y of rows)a+=l('M-75 '+y+'H2030',K,4,.34)+l('M-75 '+(y+3)+'H2030',ice,2,.13)
 if(mode===0){
 a+=at(0,0,loop(7,i=>p('M'+(120+i*66)+' 567h42l-'+(98-i*9)+' 132h-52z','#67617f',K,0,.54))+loop(7,i=>p('M'+(1311+i*69)+' 774h43l'+(28+i*9)+' 131h-55z','#827487',K,0,.45)))+l('M-66 716H1930 M-66 741H1930','#695272',4,.56)+loop(8,i=>b(-45+i*269,723,110,11,'#736688',K,0,.53))
 }else if(mode===1){
 a+=at(904,738,loop(3,i=>e(0,0,390+i*31,126+i*11,none,cap,4,.2))+g('scale(1 .34)',at(0,0,seal(false,'#777197'),7,-14,.42)),1,0,.64)+spray(528,765,146,42,220,'#76668f',6)+spray(1236,831,99,32,82,'#786990',6)
 }else if(mode===2){
 a+=b(-67,545,2112,38,'#87636b',K,0,.84)+loop(153,i=>b(-47+i*14,550,7,24,'#43334b',K,0,.87,2))+loop(10,i=>b(0+i*205,545,7,37,B))+loop(3,i=>at(329+i*621,813,l('M-108 24V0H-30M109 24V0H31',ice,5)+txt(0,49,'02',60,ice),1,0,.31))
 }else if(mode===3){
 a+=e(960,722,487,154,none,'#756a9a',13,.39)+e(960,722,452,143,none,'#77679c',4,.66)+g('translate(960 723) scale(1 .45)',txt(0,125,'H',317,'#514f77'))+l('M250 578H460 M1460 578H1670M244 870H465 M1450 870H1665','#a18ab1',8,.47)
 }else{
 a+=e(960,713,599,191,B,K,7,.5)+g('translate(960 713) scale(1 .318)',record(0,0,591,cap),.56)+g('translate(960 713) scale(1 .318)',at(0,0,seal(mode===5,'#937092'),3.9),.44)+loop(2,i=>at(285+1344*i,748,loop(10,j=>b(-82,10*j,164,6,K,K,0,.5))+b(-90,-12,181,126,none,K,4,.48)))
 }
 // broad reflections, split into inked puddles
 let spots=[[279,615,1324,1572],[249,757,1622],[390,945,1570],[821,1493],[402,961,1518],[402,961,1518]][mode]
 for(let x of spots){
 let c=x>1300&&mode<2?ice:cap
 a+=glow(x,563,226,353,mode==2?'Amber':mode==3?'Cold':'Lav',.2)
 if(mode<2||mode===3)a+=loop(35,()=>{let u=R(x-99,x+90),v=R(552,888);return p('M'+u+' '+v+'l'+R(5,129)+' -2 -28 '+R(3,7)+' -90 0z',c,K,0,R(4,19)*.01)})
 }
 if(!rad)a+=loop(28,()=>{let x=R(-15,1900),y=R(585,954);return at(x,y,p('M0 0l64 -5 -19 5 59 -1 -18 3 34 4 -42 3 13 -4 -51 -2 -13 4 -77 -2Z',K,K,0,.39)+scrape(15,3,90,7,8,K),R(4,19)/10,0,.68)})
 a+=loop(29,()=>scrape(R(0,1900),R(577,942),72,9,13,pick([K,K,V,'#848198'])))+b(-71,527,2086,445,url('dots'),K,0,.12)
 a+=b(-80,517,2090,22,B,K,6)+b(-80,539,2090,9,H)+loop(17,i=>b(-32+i*124,518,118,5,mode===2?A:'#655781',K,0,.81))+b(-70,548,2077,4,cap,K,0,.64)+b(-80,918,2120,6,cap,K,0,.58)
 for(let i of [0,1])a+=g('translate('+(i*1920)+' 0) scale('+(1-i*2)+' 1)',b(-78,541,162,401,K,K,0,.61)+b(79,548,7,373,cap,K,0,.64)+loop(13,j=>p('M19 '+(j*29+553)+'l45 -9 0 13 -45 10Z',cap,K,0,.44))+loop(3,j=>b(91,553+j*168,19,9,cap,K,0,.65))+b(88,899,53,11,cap,K,0,.64))
 a+=b(-71,end-16,2120,259,url('Ink'))+b(-74,begin,2090,53,url('Ink'),K,0,.42)
 return grp('Pavement',a)
}
function rim(mode){
 let a=beam(-85,948,2110,195)+b(-80,969,2100,182,K)+b(-80,995,2130,95,H)+b(-90,956,2105,7,V)+loop(19,i=>at(i*119-90,954,b(0,0,6,23,K)+b(7,3,36,4,'#6f658c')+b(2,27,8,80,B)))
 if(mode<2)a+=loop(2,i=>at(1102*i+340,991,b(-143,0,286,67,V,K,7)+loop(15,j=>b(-136+18*j,7,12,55,K))))
 if(mode===2)a+=b(-65,988,2100,106,B)+loop(6,i=>at(i*421-71,1000,b(0,0,154,68,H,K,6)+txt(72,54,'R2',57,V)))+l('M-75 1047H2000',K,12)
 if(mode>=3)a+=loop(5,i=>at(369*i,1007,loop(13,j=>b(j*28,0,19,68,K)),1))
 a+=b(-83,962,2100,178,url('Ink'))+loop(2,i=>g('translate('+(i*1920)+' 0) scale('+(1-i*2)+' 1)',p('M-74 878L22 914 49 977 190 1004 213 1069 361 1113 367 1168H-75Z',K)+l('M-27 911L12 931 25 974M20 988L177 1013',V,6)+cable(20,929,729,1122,62,13)+cable(2,937,745,1110,43,5)))
 return grp('Lip',a)
}
function art(i,alt=false){
 stage=i;seq=34011+(i>4?4:i)
 let base=horizon(i);
 seq=12344;let mid=[()=>street(alt),alley,platform,roof,studio,studio][i]();
 seq=515;let walk=deck(i),front=rim(i);
 return [base,mid,walk,front]
}
async function proof(i){
 let a=art(i)
 await draw([0,0,1920,1080],a.join(''),.75).png().toFile(path.join(out,i+'.png'))
 if(i===0)await draw([0,0,1920,1080],art(i,true).join(''),.375).png().toFile(path.join(out,'0a.png'))
}
if(require.main===module&&process.argv[2]==='proof') (async()=>{for(let n of process.argv.slice(3))await proof(+n)})()





// A pair of tape reels is the staring face on the alley wall.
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
function alley(){
 let a=roofBlocks(-119,-127)+roofBlocks(1640,-38)+b(-106,38,1405,495,'#39274c',K,8)+b(-101,88,1388,415,url('Steel'))
 for(let j=0;j<16;j++)a+=at(j%2?-137:-63,55+j*31,l('M0 0H1422',B,4,.72)+loop(13,i=>b(i*123,0,4,33,B,K,0,.64)+(rand()<.23?b(i*123+4,4,115,24,'#6e526c',K,0,.28):'')))
 a+=tag()+beam(-121,15,1448,45)+b(-103,360,1394,182,url('Ink'))+fence(1305,348,423,195)+stair(1314,239,.87)+stair(1668,-13,.88,-1)+beam(1263,253,426,25)+b(1286,-70,29,601,H,K,7)+b(1644,-68,47,608,V,K,8)
 a+=b(1680,-91,375,650,H,K,9)+loop(2,i=>vent(1714,167*i+5,1.56))+shutter(1754,352,317,194)+l('M157 -25V366Q157 401 183 401H203Q227 401 227 442V535',K,38)+l('M157 -25V366Q157 401 183 401H203Q227 401 227 442V535','#564366',24)+l('M165 -25V361Q165 393 184 393H210','#996d99',5)+at(120,206,seal(false,'#b77a9d'),.91,9)
 a+=b(-116,354,237,169,B,K,7)+vent(-56,379,1.19)+posters(270,368,1,-11)+posters(329,404,.89,6)+at(1301,299,arrow('#b381b6'),.85,-34)+cable(-82,-28,1351,26,85,8)+cable(-83,29,1331,8,114,3)+cable(1022,-72,1785,110,121,6)+cable(1229,-40,1930,59,154,5)+shoes(1399,105,.86)+lightbar(286,75,-4,ice,246)+lightbar(864,62,3,ice,282)
 a+=at(1675,224,b(-69,-149,131,302,B,K,10)+b(-58,-138,109,282,none,'#a77da5',5)+txt(0,-57,'02',77,'#c79bc5')+at(0,24,seal(false,lilac),.83)+txt(0,117,'R F',38,lilac),.93,5)
 return grp('CassetteKing',a)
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
function platform(){
 let a=b(-92,270,2112,270,H)+loop(3,i=>carriage(-321+i*911,209))+b(-87,285,2090,250,url('Ink'))+cable(0,194,1726,155,99,4)+l('M-80 235H1999 M-80 206H2000',K,6)+b(-77,-74,2104,150,H,K,8)+loop(16,i=>p('M'+(-147+152*i)+' -74h88L'+(-169+152*i)+' 101h-22Z',B,K,6))+beam(-98,9,2119,68)+beam(-98,76,2110,37)+loop(4,i=>lightbar(25+i*480,120,0,gold,265))+pillar(139)+pillar(1572)+posters(1547,387,.84,-5)+at(139,235,seal(false,'#d58769'),.87)
 a+=at(828,206,l('M-204 -153V0M192 -129V0',K,11)+b(-259,-63,539,128,B,K,10)+b(-249,-54,516,107,none,'#95666d',4)+b(-238,-43,105,85,'#d68b65')+txt(-185,29,'02',75,H)+txt(-105,8,'NIGHT LINE',62,'#eca172','start',2)+txt(-101,39,'9 8 . 6    /    R A D I O    H I L L',17,'#ab7d81','start')+at(217,0,arrow('#d8a075'),.55),.94)
 a+=at(1563,211,e(0,0,84,84,H,K,9)+e(0,0,69,69,'#d2a480',B,6)+loop(12,i=>at(0,0,b(-3,-63,6,11,B),1,30*i))+l('M-48 -16L0 0 9 -37',K,7)+e(0,0,7,7,K),.9)
 a+=b(-73,475,2090,46,B,K,6)+loop(8,i=>at(i*281-38,404,b(0,0,229,105,url('Steel'),K,7)+b(0,16,232,11,'#755369')+b(8,34,211,62,url('dots'),K,0,.58)+b(4,3,218,3,'#967581')))+b(-68,494,2100,25,B)+b(-78,445,2111,74,url('Ink'))
 return grp('LastTrain',a)
}
function dish(x,y,s,m=1){
 let a=b(-13,-35,28,176,H,K,9)+b(-57,76,113,30,V,K,7)+p('M-180 -165Q-185 80 19 3L-26 -103Z',url('Steel'),K,9)+p('M-181 -164Q-105 -53 19 3Q-18 -155 -181 -164Z',url('Night'),K,10)+l('M-180 -164Q-105 -53 19 3','#a589b3',5)+l('M-142 -146L-2 -195 -27 -70 M-88 -110L-4 -195',K,6)+b(-15,-207,32,23,V,K,6)+e(-80,-102,17,10,K)+l('M-6 -206H11',P,5)+glow(-2,-197,41,40,'Rose',.68)
 return g('translate('+x+' '+y+') scale('+s*m+' '+s+')',a)
}
function roof(){
 let a=cable(-104,3,599,439,84,4)+l('M-68 401H2082 M-54 451H2033',K,9)+loop(16,i=>b(-50+138*i,394,8,126,K))+b(-102,485,2125,67,H,K,7)+b(-106,482,2125,5,'#755b87')+b(-84,510,2165,20,B)
 a+=l('M1240 272L1056 484 M1287 1L1854 495',H,5)+dish(451,332,1.1)+dish(1614,380,.75,-1)+b(-103,355,472,174,H,K,8)+loop(2,i=>vent(i*221-93,369,1.34))+b(1672,298,367,223,H,K,8)+b(1683,308,338,48,url('Steel'))+vent(1712,368,1.33)
 a+=at(176,190,b(-155,-38,287,46,H,K,7)+b(-126,5,234,135,url('Nickel'),K,9)+l('M-115 103V203 M100 107V214 M-103 120L83 191 M101 119L-83 194',K,12)+p('M-154 -36L-4 -131 153 -36Z',V,K,8)+loop(4,i=>b(-125,10+i*38,235,5,K))+at(-7,76,seal(false,'#957596'),.94)+l('M140 -53V205M175 -50V187',K,5)+loop(11,i=>b(139,-50+21*i,36,4,K)),.88)
 a+=pole(1854,18,.94)+cable(1296,70,1859,44,94,5)+cable(1289,59,1850,39,69,3)+cable(1868,29,1982,-22,76,7)+l('M479 477V152',H,8)+b(474,136,12,19,K)
 return grp('Relay',a)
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
const zones=[[1392,40,352,180],[1696,-8,208,176],[1436,104,240,216],[460,88,265,192],[664,304,592,88],[664,304,592,88]]
const loops=[3.125,2,6,2.5,3.75,2.5],count=[15,16,24,20,18,24],speed=[1,1,1,1,.75,.75]
function motion(j,t){
 let tau=2*Math.PI,d=t*tau,r=Math.sin(d),c=Math.cos(d)
 if(j===0){
 return at(1558,139,loop(9,i=>{let k=Math.pow(Math.max(0,Math.cos(d-.24*i)),5)
 return e(-109+i*30,-26,3,3,'#b984ae')+at(-109+i*30,-26,glow(0,0,31,31,'Amber')+e(0,0,4,4,'#ffdead'),1,0,.84*k)})+
 at(118,0,glow(0,0,135,76,'Amber',.07+.19*Math.pow(Math.max(0,Math.cos(d-2.1)),6))+l('M-91 -1H32M12 -14L37 0 10 15',gold,3,.82*Math.pow(Math.max(0,Math.cos(d-2.1)),5)),.65,-21),1,-7)
 }
 if(j===1){
 let fan=e(51,52,35,35,H)+loop(5,i=>at(51,52,p('M1 -1C-51 -20 -12 -51 0 -24Q5 -15 1 -1Z','#674b78'),1,72*i+360*t))+e(51,52,12,12,B)+loop(7,i=>b(16,30+i*7,70,2,K))+e(51,52,37,37,none,K,5);
 return at(1714,5,fan,1.56)
 }
 if(j===2)return at(1563,211,at(0,0,l('M0 11V-58','#904459',3)+e(0,-51,4,4,'#914459'),1,t*360)+e(0,0,6,6,B),.9)
 if(j===3){
 // hem follows the wave at a small delay
 let points=Array.from({length:18},(_,i)=>[i*12,Math.round(Math.sin(d-i/3)*i*.78+Math.sin(2*d-i/2.7)*i*.39+Math.pow(i/17,2)*11)])
 let line=(y,start,end,rev=false,f=0)=>{let q=points.slice(start,end).map(([x,z],i)=>x+','+Math.round(z+y+(i+start)*f));return (rev?q.reverse():q).join(' ')}
 return at(481,151,p('M'+line(0,0,18)+' '+line(14,15,16)+' '+line(17,13,14)+' '+line(20,15,17)+' '+line(36,0,17,true,.7)+'Z','#ab638e',K,5)+p('M'+line(3,0,17)+' '+line(10,0,16,true)+'Z','#e19a9f')+p('M'+line(29,0,16)+' '+line(35,0,16,true,.72)+'Z',V)+at(41,18+Math.round(2*r),seal(false,'#db90ad'),.35)+l('M73 '+(22+Math.round(5*r))+'l27 -2 11 4 7 -5',K,4)+b(-5,-4,7,49,V,K,2))
 }
 let on=j===5
 return loop(24,i=>{
 let x=693+i*21+(i>11?46:0),h=on?2+Math.floor(5.8*Math.abs(Math.cos(i*1.84+d)*.44+Math.sin(d*3+i*.59)*.35+Math.sin(4*d+i*1.66)*.21)):1
 let z=on?.96:.19+.79*Math.pow(Math.max(0,Math.cos(d-i*tau/24)),13)
 return at(x,370,glow(5,-9,40,29,on?'Amber':'Rose',.24)+loop(h,k=>b(0,-5*k,11,3.8,on?(k>4?'#f5969c':gold):'#d177ac')),1,0,z)
 })
}
function wing(){
 return b(-446,-249,392,1592,K)+b(-422,-236,379,1571,url('Night'),K,0,.5)+b(-388,-210,309,1500,url('big'),K,0,.56)+loop(5,i=>b(-334+63*i,-248,26,1595,B,K,8))+p('M-151 -246H24L-26 232 -20 710 2 1010 14 1318H-169Z',B,K,13)+b(-117,-240,14,1580,V,K,0,.44)+loop(6,i=>at(-60,6+i*222,b(-66,0,98,58,H,K,7)+e(4,27,8,8,B,K,4)))+l('M-310 -240L-58 421 -329 1021 -96 1325',K,29)+l('M-298 -225L-75 421 -343 1021',V,7)
}
function build(i){
 let a=art(i),initial=a[0]
 a[0]=b(-72,-273,2064,826,skies[i][0])+initial
 a[1]+=b(-77,312,2073,206,url('Ink'),K,0,i===3?.53:.71)+b(-92,-247,2110,180,K,K,0,.85)+beam(-80,-150,2090,69)+b(-83,-90,2104,11,K)+cable(-90,-140,1952,-137,151,5)+cable(-75,-180,1946,-151,182,3)
 a[3]=b(-70,1100,2072,264,K)+a[3]+l('M-77 1064Q359 1264 1699 1133L1991 1105',K,19)+b(-72,1080,2079,152,url('Ink'))
 return a
}
let layout=[[-64,-252,2048,792],[-64,-252,2048,792],[-64,512,2048,464],[-64,860,2048,472],[-444,-252,480,1584]]
function info(j){
 let n=names[j],cols=j>=4?4:5,w=Math.round(zones[j][2]*speed[j]),h=Math.round(zones[j][3]*speed[j])
 return {n,anim:keys[j],seconds:loops[j],cols,w,h,cells:count[j],layers:[...layout,zones[j]].map(([x,y,w,h],i)=>({name:i===4?'Wings':i===5?n+'_'+keys[j]:n+['_Sky','_Streetwall','_Ground','_Rim'][i],px:x+w/2,py:y+h/2,ppu:i===5?108*speed[j]:108,sort:[-200,-190,-170,-160,-150,-180][i]}))}
}
async function bake(j){
 let md=info(j),a=build(j);
 if(j===0)a.push(wing())
 let station=path.join(plates,md.n+'.svg')
 fs.writeFileSync(station,svg([-64,-252,2048,1584],a.slice(0,4).join('')+grp(md.anim,motion(j,0))))
 if(!j)fs.writeFileSync(path.join(plates,'Wings.svg'),svg(layout[4],a[4]))
 let pics=[],sheets=[],viewer=''
 for(let i=0;i<a.length;i++){
 let f=layout[i],res=await draw(f,a[i]).png().toBuffer()
 fs.writeFileSync(path.join(renders,md.layers[i].name+'.png'),res)
 if(i<4)pics.push({input:res,left:f[0]+64,top:f[1]+252})
 }
 for(let i=0;i<md.cells;i++){
 let p=motion(j,i/md.cells),frame=zones[j],r=await draw(frame,p,speed[j]).png().toBuffer()
 let x=(i%md.cols)*(md.w+4)+2,y=Math.floor(i/md.cols)*(md.h+4)+2
 sheets.push({input:r,left:x,top:y})
 viewer+=grp('Frame'+i,at(x/speed[j]-frame[0],y/speed[j]-frame[1],p))
 if(!i)pics.splice(2,0,{input:await draw(frame,p).png().toBuffer(),left:frame[0]+64,top:frame[1]+252})
 }
 let width=(md.w+4)*md.cols,height=(md.h+4)*Math.ceil(md.cells/md.cols)
 let surf=(width,height)=>sharp({create:{width,height,channels:4,background:'#00000000'}})
 await surf(width,height).composite(sheets).png().toFile(path.join(renders,md.layers[5].name+'.png'))
 fs.writeFileSync(path.join(plates,md.n+'_'+md.anim+'.svg'),svg([0,0,width/speed[j],height/speed[j]],viewer,speed[j]))
 let flat=await surf(2048,1584).composite(pics).png().toBuffer()
 await sharp(flat).extract({left:64,top:252,width:1920,height:1080}).png().toFile(path.join(out,md.n+'.png'))
 console.log(md.n,md.cells,md.seconds)
}
if(require.main===module&&process.argv[2]==='bake') (async()=>{fs.writeFileSync(path.join(src,'layers.json'),JSON.stringify({stages:names.map((_,i)=>info(i))},null,2));for(let n of process.argv.slice(3))await bake(+n)})()

