const fs=require('fs'),p=require('path'),{Resvg}=require('@resvg/resvg-js')
const out=p.join(process.env.STAGE,'Assets/DawnRail/Art/UI/Sprites')
fs.mkdirSync(out,{recursive:true})
fs.copyFileSync('Dawn.png',p.join(out,'Dawn.png'))
const ink='#152441',dark='#0c1731',blue='#254675',cyan='#89f6ff',iv='#fff4d9',red='#c93632',gold='#ffd479',pink='#ff499d',white='#ffffff'
const path=(d,f=iv,s='none',w=0,extra='')=>'<path d="'+d+'" fill="'+f+'" stroke="'+s+'" stroke-width="'+w+'" '+extra+'/>'
const L=(d,s=iv,w=3)=>path(d,'none',s,w)
const C=(x,y,r,f=iv,s='none',w=0)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+f+'" stroke="'+s+'" stroke-width="'+w+'"/>'
const R=(x,y,w,h,f,r=0,s='none',sw=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+f+'" rx="'+r+'" stroke="'+s+'" stroke-width="'+sw+'"/>'
const times=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
const G=(obj,t='',o=1)=>'<g transform="'+t+'" opacity="'+o+'">'+obj+'</g>'
const rot=(o,i,x=50,y=50)=>G(o,'rotate('+i+' '+x+' '+y+')')
const repeat=(n,a,x=50,y=50)=>times(n,i=>rot(a,i*360/n,x,y))
const grad=(id,colors,dir='x2="0%" y2="100%"')=>'<linearGradient id="'+id+'" '+dir+'>'+colors.map((v,i)=>'<stop offset="'+i/(colors.length-1)+'" stop-color="'+v[0]+'" stop-opacity="'+(v[1]??1)+'"/>').join('')+'</linearGradient>'
const url=n=>'url(#'+n+')'
const defs=grad('enamel',[['#2f5180'],['#1e365f'],['#152644']])+grad('vermilion',[['#ed563b'],['#d63430'],['#b4272c']])+grad('metal',[['#fff3ae'],['#ffca64'],['#c9823c']])+grad('paper',[['#fff7e6'],['#ffefcf']])+grad('midnight',[[dark,.92],[dark,.70],[dark,0]],'x2="100%" y2="0%"')
function save(n,w,h,body,k=1){
const svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+w+' '+h+'" width="'+w*k+'" height="'+h*k+'" stroke-linejoin="round" stroke-linecap="round"><defs>'+defs+'</defs>'+body+'</svg>'
fs.writeFileSync(p.join('Vectors',n+'.svg'),svg)
fs.writeFileSync(p.join(out,n+'.png'),new Resvg(svg).render().asPng())
}
const icon=(n,d)=>save(n,100,100,d,2)
const sparkle=(x,y,s,c=gold)=>G(path('M0 -10 Q1 -1 8 0 Q1 1 0 10 Q-1 1 -8 0 Q-1 -1 0 -10',c),'translate('+x+' '+y+') scale('+s+')')
const sun=(x,y,r,f=gold)=>G(C(0,0,19,f)+repeat(12,path('M-2 -23L0 -33L2 -23Z',f),0,0),'translate('+x+' '+y+') scale('+r/33+')')
const punch=(f=gold)=>path('M7 21H93V39A11 11 0 0 0 93 61V79H7V61A11 11 0 0 0 7 39Z',f)+times(5,i=>R(65,24+i*11,4,6,red))+G(sun(38,51,22,red))
icon('Ticket',G(punch(),'rotate(-16 50 50)'))
icon('Rivet',path('M50 4L89 27V73L50 96L11 73V27Z',url('metal'))+C(50,50,30,ink,gold,3)+C(50,50,24,'none','#bc8746',2)+sparkle(50,50,2.2))
icon('Sun',sun(50,50,46))
icon('Ring',C(50,50,46,white))
icon('Train',R(18,9,64,66,iv,16)+R(24,23,52,24,ink,6)+L('M50 24V46',iv,4)+C(33,60,6,red)+C(67,60,6,red)+L('M32 73L17 93M68 73L83 93M25 86H75',iv,6)+R(37,13,26,5,red,2))
icon('Locked',L('M28 46V31A22 22 0 0 1 72 31V46',white,9)+R(15,40,70,50,white,8)+C(50,60,8,ink)+path('M46 60H54L57 79H43Z',ink))
icon('Check',L('M12 51L39 78L88 23',white,12))
icon('Arrow',path('M6 42H61L44 18L93 50L44 82L61 58H6Z',white))
icon('Back',L('M43 19L10 50L43 81M11 50H90',white,8))
icon('Gear',repeat(8,R(43,4,14,23,iv,2))+C(50,50,30,'none',iv,14))
icon('Exit',L('M49 12H17V88H49M38 50H90L68 28M90 50L68 72',iv,8))
icon('Book',R(16,9,68,82,iv,5)+R(19,12,10,76,red)+sun(56,48,22,red)+R(39,74,34,4,red))
icon('Map',L('M19 83V51L44 27H79',iv,7)+C(19,81,10,iv)+C(79,27,14,iv)+C(79,27,7,red)+C(39,34,7,gold))
icon('Growth',L('M50 87V35M50 62L20 38M50 62L80 38',iv,6)+C(20,31,11,gold)+C(80,31,11,gold)+path('M50 4L65 23L50 42L35 23Z',gold)+C(50,84,10,iv))
icon('Practice',C(50,50,35,'none',iv,6)+C(50,50,21,'none',iv,5)+C(50,50,8,gold)+repeat(4,R(47,3,6,20,iv)))
icon('BossRush',path('M8 21L34 47L50 8L66 47L92 21L80 75H20Z',iv)+path('M50 43L61 57L50 70L39 57Z',red)+R(20,81,60,7,gold))
icon('Heal',path('M36 15H64V34L79 49V81L69 91H31L21 81V49L36 34Z',cyan)+R(30,7,40,9,white,3)+path('M45 45H55V56H66V66H55V77H45V66H34V56H45Z',blue))
const arc=path('M76 10C26 12 3 59 24 77C38 89 60 79 69 61C55 73 34 71 34 57C34 38 50 23 76 10Z',cyan)+path('M81 19C54 32 42 46 43 56C56 41 75 38 76 50C77 69 49 87 24 91C76 94 107 45 81 19Z',iv)+sparkle(27,29,1.3,white)+sparkle(78,73,1,cyan)
icon('Arc',arc)
const wheel=C(50,50,39,'none',gold,9)+C(50,50,29,'none',iv,2)+repeat(12,path('M47 12H53L50 28Z',gold))+L('M50 30V50L68 60',iv,5)+C(50,50,6,'#fc7739')+repeat(4,path('M50 2L57 10L50 18L43 10Z','#ff813a'))
icon('Wheel',wheel)
icon('Return',path('M4 43Q27 35 46 46L82 14L72 40L97 37L80 52L91 61L67 59L52 88L49 64L20 80L32 59Z',iv)+path('M5 87Q70 86 93 65Q72 95 5 87M5 31Q36 2 66 18Q33 16 5 31',cyan)+sparkle(26,23,1.45,cyan))
icon('Lift',path('M28 95L49 40L29 49L74 5L76 58L64 46Z',iv)+path('M16 55Q-1 40 51 26Q14 42 32 45ZM77 41Q119 47 35 76Q6 85 14 65Q33 73 72 55Q88 49 77 41',cyan)+sparkle(81,74,1.2))
icon('Break',G(wheel,'translate(25,13) scale(.72)')+path('M3 20L64 29L4 37L40 42L74 50L6 60L43 63L64 72L4 78L19 68L2 69L28 50Z',iv)+sparkle(82,26,1.2))
icon('Fall',G(wheel,'translate(21,0) scale(.58)')+path('M38 43H62V58H76L50 83L24 58H38Z',iv)+path('M2 53L36 82L12 79L30 94H70L88 79L64 82L98 53L82 87L50 98L18 87Z',gold))
icon('Ultimate',sun(50,55,41)+path('M5 28L50 57L95 28L83 51L60 59L91 57L70 70H55L50 94L45 70H30L9 57L40 59L17 51Z',iv,ink,2)+sparkle(50,31,2.6,white))
icon('Wind',path('M6 27H62C62 0 98 6 95 22C94 33 84 39 65 39ZM2 46H80L47 57H20ZM8 63H55C84 64 81 93 62 93C52 93 47 87 48 79Q67 90 64 75Z',iv)+sparkle(87,55,1.3))
icon('Bell',path('M12 74Q25 65 25 41C25 6 75 6 75 41Q75 65 88 74Z',iv)+R(15,77,70,5,gold,2)+C(50,87,7,gold)+C(50,13,7,gold)+sparkle(50,47,2,red)+L('M11 43Q10 21 24 13M89 43Q90 21 76 13',gold,4))
icon('Escort',path('M50 7L87 19V48Q87 77 50 94Q13 77 13 48V19Z','none',iv,7)+path('M24 35L50 52L76 35L64 59L50 70L36 59Z',iv)+sparkle(50,34,1.6))
icon('Parry',path('M50 3L95 50L50 97L5 50Z',ink,gold,6)+path('M50 17L80 50L50 83L20 50Z',gold)+sparkle(50,50,2.4,ink))
icon('Dodge',path('M22 3L50 31L78 3L97 22L69 50L97 78L78 97L50 69L22 97L3 78L31 50L3 22Z',ink,pink,4)+L('M23 23L77 77M77 23L23 77',pink,13))
icon('LockOn',repeat(4,path('M34 15L50 31L66 15L50 19Z',white,ink,1.5))+C(50,50,7,white,ink,2))
icon('Pointer',path('M5 78L50 22L95 78L50 59Z',iv,ink,5))
icon('Ready',repeat(4,path('M50 3L57 23L50 34L43 23Z',gold))+C(50,50,18,iv)+sparkle(50,50,1.5,red))
icon('Badge',C(50,50,48,ink,gold,2)+C(50,50,42,'none','#587db2',1)+L('M3 50A47 47 0 0 1 97 50',iv,3)+path('M36 92H64L50 99Z',gold))
icon('Stamp',C(50,50,46,'none',red,3)+C(50,50,42,'none',red,1.5)+repeat(38,R(49,10,2,5,red))+C(50,50,32,'none',red,1.5)+path('M21 53L42 63L81 29L43 75Z',red))
icon('Seal',C(50,50,46,'none',red,3)+C(50,50,42,'none',red,1)+repeat(24,C(50,12,1.3,red))+sun(50,50,30,red))
icon('Focus',repeat(4,L('M4 27V4H27',white,5)))


// Core paper and rail fixtures. Nine-sliced by the importer.
function plate(name,col,edge,inner,emboss=false){
let A=R(0,0,96,96,col,11)+R(2,2,92,92,'none',edge,9,2) // overridden below
A=R(0,0,96,96,col,11)+R(1,1,94,94,'none',11,edge,2)+R(7,7,82,82,'none',6,inner,1.5)
if(emboss) A+=repeat(4,C(14,14,3,edge)+C(13,13,1.5,iv),48,48)
save(name,96,96,A)
}
plate('Enamel',ink,'#0c1a34','#ae8a54',true)
plate('Plate',ink,'#3d6392','#385683')
plate('Paper','#ffefd0','#dec89b','#ba9664')
plate('Selected','none',red,'#ed8c4b')
plate('GoldFocus','none',gold,iv)
plate('Tile','#fff6df','#dbbe8e','#f2ddbb')
plate('Key',iv,'#795b49','#eac286')
plate('Slot',dark,'#476088','#253b5a')
save('Veil',640,16,R(0,0,640,16,url('midnight')))
save('Solid',8,8,R(0,0,8,8,white))
save('Slant',100,30,path('M10 0H100L90 30H0Z',white))
save('Rail',296,30,times(14,i=>R(7+21*i,0,6,30,white))+R(0,4,296,5,white)+R(0,21,296,5,white))
save('Ticks',240,18,times(10,i=>R(i*24,0,1.5,i%5?7:15,ink)))
save('RedTicket',392,88,path('M6 1H386Q391 1 391 6V33A11 11 0 0 0 391 55V82Q391 87 386 87H6Q1 87 1 82V55A11 11 0 0 0 1 33V6Q1 1 6 1',url('vermilion'),'#801c26',2)+L('M13 31V8H378V31M13 57V80H378V57','#ffc476',1.5)+times(11,i=>C(314,4+8*i,1.6,'#8d1e28'))+G(times(9,i=>path('M'+(20+i*14)+' 75l9 -9h7l-9 9z',iv)),'',.15),2)
save('Stub',500,236,path('M9 2H491Q498 2 498 9V102A16 16 0 0 0 498 134V227Q498 234 491 234H9Q2 234 2 227V134A16 16 0 0 0 2 102V9Q2 2 9 2',url('paper'),'#bb3e35',4)+R(13,13,474,210,'none',4,'#bb3e35',2)+R(13,13,474,46,red)+times(21,i=>C(350,9+11*i,2,'#ac7756'))+times(26,i=>R(30+i*6,184,i%3+1,24,ink))+L('M30 165H333','#c9a36a',2),2)
save('Arch',720,260,L('M12 235Q293 -159 694 181Q481 9 252 70Q130 98 12 235',gold,2)+path('M21 220Q336 -171 715 198Q325 -130 21 220Z',gold)+sparkle(574,98,2)+sparkle(103,141,1.6)+sparkle(134,111,.6)+G(sun(354,94,81),'',.92),2)
save('Wing',420,60,times(3,i=>R(2+32*i,12+13*i,340-45*i,4,gold))+path('M349 9L417 12L344 18Z',gold)+sparkle(354,14,1.5),2)
save('Pips',1024,14,times(32,i=>R(i*32,0,16,14,'#a9744f',6)),1)
save('Horizon',780,64,L('M4 38H318L345 14H435L462 38H776M25 48H307M473 48H755',gold,2)+G(sun(390,44,41),'',1)+R(339,44,103,20,ink)+L('M339 44H441M370 51H410',gold,3)+sparkle(285,39,1)+sparkle(495,39,1),2)
save('Keyline',510,90,path('M15 3H507L485 85H3Z',url('enamel'),'#9e8359',2)+path('M16 7H38L12 78H7Z',red)+L('M54 12H479M39 76H461','#57799c',1),2)
// Hand-lettered 逆 晓 列 车 with shared perspective strokes.
const lineart=(a,w=9)=>path(a,'none',iv,w,'stroke-linejoin="miter" stroke-linecap="square"')
const letter1=lineart('M6 10L21 22M4 44H20V86L6 99M20 86Q30 98 57 98H113M42 6L53 22M92 5L82 22M33 28H103M42 45V67H94V45M68 31V55Q68 76 50 84',10)+path('M28 95L133 98L112 106L51 104Z')
const letter2=lineart('M8 15H30V84H8ZM9 49H29M42 25L100 14M57 6Q67 46 97 48L103 37M92 31Q72 47 43 51M43 62H104M61 64Q61 90 40 99M82 65V91Q82 98 94 98H104V87',9)
const letter3=lineart('M9 11H66M35 13Q29 42 10 60M30 36H60Q53 79 11 100M22 55L43 69M77 21V72M100 7V96H84',10)
const letter4=lineart('M10 20H104M49 6L20 52H98M62 35V103M6 77H107',11)+path('M84 71H142L110 82H84Z')
save('Masthead',532,144,G([letter1,letter2,letter3,letter4].map((a,i)=>G(a,'translate('+(119*i)+' 0)')).join(''),'translate(32 16) skewX(-12) rotate(-1 240 54)')+path('M7 133L485 119L444 132Z',red)+path('M459 132L498 120L527 119L490 132Z',gold),2)


function landscape(i){
let palette=[['#142553','#5e77ac','#e5966a'],['#304880','#75bae2','#ffd4a0'],['#a54b5c','#ff9768','#ffdd93']][i]
let g=grad('sky',palette.map(c=>[c])),bg=R(0,0,400,204,url('sky'))+times(41,j=>C(21+j*61%361,8+j*37%118,j%3*.4+.5,iv))
const cloud=(x,y,z,f)=>G(path('M0 0Q10 -8 20 -5Q20 -17 40 -15Q53 -51 81 -21Q91 -25 102 -13Q120 -19 133 -5L175 0Z',f),'translate('+x+' '+y+') scale('+z+')')
const tower=(x,y,h,z=1)=>G(R(-12,-h,24,h,ink)+path('M-18 '+(-h)+'L0 '+(-h-13)+'L18 '+(-h)+'Z',ink)+times(Math.floor(h/13),j=>R(-7,-h+4+j*13,4,6,gold)+R(3,-h+4+j*13,4,6,'#efa467')),'translate('+x+' '+y+') scale('+z+')')
const bridge=(x,y,z,c)=>G(R(0,0,440,9,c)+times(8,j=>G(path('M0 7H55V83H50V37C50 10 5 10 5 37V83H0Z',c)+L('M0 0V-10M0 -8H55',c,2),'translate('+(j*55)+' 0)')),'translate('+x+' '+y+') scale('+z+')')
bg+=i==0? C(266,59,30,iv)+C(276,51,29,'#435886')+sparkle(248,46,1.1):C(i==1?148:201,86,51,'#fff2c8')+C(i==1?148:201,86,63,'none',gold,1.5)
bg+=G(times(5,j=>cloud(j*89-60,86+17*(j%3),.9,iv)),'',.45)+G(times(4,j=>cloud(j*119-96,135+12*(j%2),1.4,iv)),'',.82)
let fg=''
if(i===0)fg+=G(times(15,j=>tower(j*30,158,50+j*11%75,.72)),'',.55)+R(0,153,400,51,blue)+times(40,j=>R(j*47%395,158+j*13%44,2+j%13,1.7,gold))+bridge(-10,138,1,ink)+tower(134,145,94,1.08)+path('M109 50L134 16L159 50Z',red)+L('M134 18V7',gold,2)+sparkle(134,12,1.3)+R(116,60,36,9,red)+times(4,j=>R(118+j*9,61,6,6,gold))+tower(311,146,67)+path('M179 133Q242 33 305 133H295Q242 58 189 133Z',red)+L('M179 133Q242 33 305 133',gold,2)+times(5,j=>L('M'+(201+20*j)+' '+(93+9*Math.abs(j-2))+'V139',red,3))+L('M22 80Q88 142 154 80',ink,2)+times(8,j=>R(25+17*j,84+Math.sin(j*.43)*29,8,13,'#ff7546',4,gold,1))
if(i===1)fg+=G(bridge(4,135,1,blue),'',.68)+G(path('M0 0L35 64L60 34L72 27L91 0Z',blue)+path('M0 0L35 64L41 0Z',ink)+tower(47,0,52,.6)+tower(25,0,45,.42),'translate(90 100) scale(.83)')+cloud(18,148,.78,iv)+cloud(94,176,1.3,iv)+G(L('M0 5L-11 105M0 5L11 105M-6 60L8 86L-10 92',ink,4)+R(-16,79,32,9,red)+repeat(4,path('M0 -6L-15 -68L2 -62Z',iv,blue,1),0,0)+C(0,0,8,red),'translate(269 74) rotate(11)')+G(path('M0 0L55 7L80 -8L63 11L80 29L55 14L0 26Z',red)+L('M0 0V65',ink,4)+R(9,2,7,21,iv),'translate(177 91) rotate(-4) scale(.8)')+times(4,j=>R(j*36+134,149-(j%2)*11,36,33,j%2?blue:red,2,ink,2)+L('M'+(j*36+134)+' 155l36 20',gold,1.6))
if(i===2)fg+=G(C(200,100,83,'none',red,8)+C(200,100,73,'none',ink,3)+repeat(24,R(198,24,4,11,ink),200,100)+C(200,100,54,'none',gold,3)+L('M169 69L200 100V46',ink,5)+C(200,100,7,red),'',.86)+times(2,j=>G(path('M47 187L60 96L70 104L87 37L101 66L110 149L140 175H162L149 118L161 100L171 176L142 204H60Z',ink)+L('M87 45L99 100L93 143M163 118L168 168',gold,3),j?'translate(400 0) scale(-1 1)':''))+sun(200,155,36,iv)+path('M0 204L200 151L400 204Z',red)+path('M43 204L200 151L357 204Z',ink)+times(7,j=>L('M200 151L'+(61+46*j)+' 204',gold,2))
fg+=cloud(-60,194,.91,ink)+cloud(291,192,1.1,ink)+R(0,188,400,22,ink)+L('M0 186H400',gold,2)
save(['Harbour','SeaCloud','Corona'][i],400,204,'<defs>'+g+'<clipPath id="mask"><path d="M5 198V98 Q5 42 95 23Q200 -8 305 23Q395 42 395 98V198Z"/></clipPath></defs><g clip-path="url(#mask)">'+bg+fg+'</g>'+L('M5 198V98 Q5 42 95 23Q200 -8 305 23Q395 42 395 98V198Z',ink,4)+L('M12 183V98 Q12 49 96 30Q200 -1 304 30Q388 49 388 98V183',gold,2)+sparkle(200,11,1.3),2)
}
for(let i=0;i<3;i++)landscape(i)
let marks=[
path('M8 61L90 61L73 82H28ZM45 9V55H15ZM52 24L82 55H52Z',red)+L('M10 91H90',red,4),
path('M29 37H71L82 78H18Z',red)+R(24,17,52,12,red)+L('M37 18V14Q50 -2 63 14V18M19 88H81',red,7)+sparkle(50,57,1.6,iv),
path('M6 50Q50 -28 94 50Q83 40 68 50Q50 39 33 50Q18 41 6 50',red)+L('M50 8V78Q40 99 28 79',red,6),
R(9,21,82,60,red,3)+L('M10 25L50 58L90 25M10 80L40 50M60 50L90 80',iv,5),
C(50,54,37,'none',red,7)+L('M50 30V54L66 62M40 6H60M50 6V13',red,7)+C(50,54,6,red),
R(19,10,62,80,red,4)+R(32,5,36,12,iv,3,red,4)+L('M34 49L46 63L68 35M32 77H67',iv,6)]
marks.forEach((a,i)=>icon('Postmark'+(i+1),C(50,50,47,'none',red,3)+repeat(32,C(50,8,1,red))+G(a,'translate(15 15) scale(.7) rotate(-9 50 50)')))


for(let side of [false,true]){
 let defs='<radialGradient id="soft" cx="0" cy="'+(side?'.5':'0')+'" r="1" gradientTransform="'+(side?'translate(0 .25) scale(1 .5)':'scale(1 1)')+'"><stop offset="0" stop-color="#081430" stop-opacity=".98"/><stop offset=".55" stop-color="#0a1632" stop-opacity=".76"/><stop offset=".81" stop-color="#0b1733" stop-opacity=".35"/><stop offset="1" stop-color="#0b1733" stop-opacity="0"/></radialGradient>'
 save(side?'SoftSide':'SoftCorner',512,256,'<defs>'+defs+'</defs>'+R(0,0,512,256,url('soft')))
}
