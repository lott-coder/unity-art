// BACKBEAT / 逐日海岸. Offline stage artwork, 108 source pixels per unit.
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
const route=[
['Sunpier','朝阳栈桥','列车到站','车票长廊','日出信号'],
['Market','盐风市集','彩棚窄巷','盐铺路口','风帆集会'],
['Ridge','风机山道','山腰弯道','风塔坡','云台路口'],
['Sail','彩帆船坞','浮桥木箱','帆影吊台','出海口'],
['Surf','浪池乐园','漂流入口','浪尖跳台','滑道终点'],
['Depot','云轨车库','检修库','悬吊轨道','列车头'],
['Bloom','日镜花田','镜田小径','追光花阵','天顶镜'],
['Parade','追日大道','金穗花车','鼓队环岛','日轮前庭'],
['Corona','日冕剧场','日食舞台'],['CoronaLive','全城复明','太阳归来']]
const colors=[
// sky, noon, haze, background, shaded face, chosen accents, surface, street color
['#5e77b2','#fba993','#ffe7a7','#80759a','#3c4469','#ffb45e','#64bfc3','#465071','#353e60'],
['#3c9fc9','#93e5ec','#ffe2a6','#7195b2','#4f4264','#ffb553','#e28079','#584961','#403555'],
['#2385c4','#74d5ec','#e4f1ca','#4895ab','#334b6b','#63cbb7','#ffc768','#405570','#2d3855'],
['#2368b2','#61ccdf','#e3f4d6','#508ab1','#235681','#f68f6d','#ffcd63','#385974','#2a395c'],
['#346ed6','#5bd9ea','#ffedb8','#4e89be','#58478a','#70d5de','#ff9779','#465481','#36365d'],
['#376cb3','#8bcfed','#ffdaa9','#7293bc','#3c4964','#efa65a','#82c9d0','#464f68','#2c3855'],
['#2c82bc','#90dfda','#fff0ae','#6698a3','#355d64','#f5b84f','#88c599','#506263','#303b53'],
['#9c587d','#ffad62','#ffea98','#ad7275','#633c60','#ffc154','#c87791','#614960','#432f50'],
['#2f3765','#a55b76','#ffba6b','#77516e','#443251','#db9c68','#9773a7','#443951','#30223f'],
['#9c557e','#ffab63','#fff4ab','#b06966','#834663','#ffda79','#f49788','#674559','#3b2d49']]
let idx,C,D,F,M,Y,W,live
function use(i){ idx=i;[,,,Y,M,C,D,F,W]=colors[i]; live=[] }
const {cos,sin,PI}=Math,T=2*PI,ring=(x,y,r,c=K,w=5,o=1)=>e(x,y,r,r,none,c,w,o),circle=(x,y,r,c,s=K,w=0,o=1)=>e(x,y,r,r,c,s,w,o),
seg=(x,y,u,v,c=K,w=4,o=1)=>l('M'+x+' '+y+'L'+u+' '+v,c,w,o),
trans=(x,y,s,a,t=1)=>g('translate('+x+' '+y+') scale('+s+' '+t+')',a),
pathline=(xy,c=K,w=4,o=1)=>l('M'+xy.join(' '),c,w,o),
glow=(x,y,r,s,o=.7)=>e(x,y,r,s,url('warm'),K,0,o),sprite=(key,x,y,s=1)=>{live.push({key:'SC_'+key,x,y,s});return ''},
sign=(x,y,w,h,label,col=C,r=0,sz=.69)=>at(x,y,b(-w/2,-h/2,w,h,K,K,6,1,6)+b(9-w/2,9-h/2,w-18,h-18,none,col,2.5,1,3)+g('skewX(-9)',txt(0,h*.24,label,sz*h,col)),1,r)
function defs(){
 return grad('sky',colors[idx].slice(0,3))+grad('water',[D,Y,M])+grad('deep',[Y,M,W])+grad('wall',['#cfdcb8',Y,M])+grad('mist',[[Y,0],[Y,.54]])+grad('fade',[[K,0],[B,.13],[K,.58]])+grad('tile',[W,F,F,W])+grad('chrome',[white,C,M,W,C],'linear',false)+grad('warm',[[white,.94],[gold,.56],[gold,.21],[gold,0]],'radial')+grad('disc',['#524366',B,'#14152d','#563f64'])+grad('glass',['#fff2cc','#8ee0ea','#3d81b0','#52557d'])+dot('dots',K,13,2.05)+dot('sunprint',white,8,1.54)+dot('grain',K,12,1.52)+dot('stipple',K,15,3)+
 '<pattern id="mesh" width="32" height="42" patternUnits="userSpaceOnUse">'+l('M0 0L32 42 M32 0L0 42',B,2.4)+'</pattern>'
}
function xml(box,a,s=1){return '<svg xmlns="http://www.w3.org/2000/svg" width="'+Math.round(box[2]*s)+'" height="'+Math.round(box[3]*s)+'" viewBox="'+box.join(' ')+'" preserveAspectRatio="none"><defs>'+defs()+'</defs>'+a+'</svg>'}
function record(x,y,r,col=C){
 return at(x,y,circle(0,0,100,url('disc'),K,8)+loop(10,i=>ring(0,0,43+i*5.55,K,1.7,.63))+p('M-94 -17L-78 -54 -58 -77 92 14 82 47 63 72Z',ice,K,0,.17)+p('M-56 -78L-40 -86 80 43 75 55Z',ice,K,0,.19)+circle(0,0,41,col,K,5)+circle(0,0,10,K)+l('M-24 -15Q-13 -32 14 -24',white,6,.83),r/100)
}
function study(){
 let pieces=''
 for(let j=0;j<3;j++){
 use([0,3,8][j])
 for(let n=0;n<2;n++){
 let x=n?1360:900
 let a=b(0,0,1920,1080,url('sky'))+circle(x,254,176,j===2?K:white,gold,14)
 a+=loop(14,i=>b(140*i,360-80*cos(i*8),146,203,Y))+b(0,425,1920,108,M)
 if(!j)a+=b(n?0:60,n?212:92,1070,290,ice,K,13,1,92)+b(n?50:120,n?252:134,914,95,M)+b(0,473,1920,45,K)
 if(j===1)a+=loop(4,i=>at(i*445+220,479,p('M20 -386L240 -30H20ZM0 -321L-173 -32H0Z',[white,P,ice,gold][i],K,7),n?[.94,.69,1.25,.52][i]:1))
 if(j===2)a+=loop(2,i=>trans(i*1920,0,i?-1:1,p('M0 0H535L470 212 284 460 0 494Z',M,K,19)))
 a+=b(0,505,1920,500,n?url('tile'):Y)+b(0,930,1920,150,H)+b(100,550,1720,370,none,white,5,.38)
 a+=b(510,688,787,119,'#bc2343',white,7)+loop(2,i=>at(540+600*i,758,p('M-32 0L-53 -134 -131 -111 -131 -172 -49 -227 -40 -305 30 -314 49 -218 108 -176 127 -142 92 -106 36 -155 98 -10Z',i?'#ff7965':'#dbfc50',K,18)))+b(0,0,1518,127,K,K,0,.74)
 pieces+=at(n*489,j*279,a,.25)
 }}
 fs.writeFileSync(path.join(out,'改前/明度与剪影.svg'),xml([0,0,969,828],pieces))
 return sharp(Buffer.from(xml([0,0,969,828],pieces))).png().toFile(path.join(out,'改前/明度与剪影.png'))
}
if(process.argv[2]==='study')study()
function cloud(x,y,s,tint){
 let body=p('M-325 10L-210 -4Q-190 -39 -143 -36Q-112 -81 -65 -44Q-51 -80 -29 -77C7 -196 131 -164 139 -68Q179 -75 203 -28L309 -13 225 -8 360 8Z',tint)+p('M-203 -2L-114 -11 -83 -32Q-31 -25 -21 -45Q31 -42 48 -92Q118 -109 131 -47L127 -19 179 -25 207 -8 54 1Z',Y,K,0,.23)+p('M-77 23L-28 16 220 21 114 26Z',tint)
 return at(x,y,body,s,0,.74)
}
function town(x,base,n,s,distant){
 let face=distant?Y:M,lit=distant?white:colors[idx][2]
 return at(x,base,loop(n,j=>{
 let u=j*84-55,h=R(49,156)+(j%6==0?99:0),w=R(78,125),top=-h
 return b(u,top,w,h,face)+b(u+4,top,27,h,lit,K,0,.31)+b(u-3,top,w+5,5,white,K,0,.43)+b(u+8,top-14,33,14,face)+seg(u+22,top,u+22,top-R(10,42),face,3)+loop(~~(h/23),i=>b(u+38,top+11+i*22,w-48,8,pick([Y,white,face,K]),K,0,.37))+loop(3,i=>b(u+10,top+10+i*18,9,10,face))
 }),s,0,distant?.58:.76)
}
function turbine(x,y,s,back=false){
 let tw=p('M-9 0L-23 377H24L8 0Z',white,M,5)+p('M0 0L6 377H24L8 0Z',Y)+l('M-20 335H21M-20 317H21',A,9)
 return b(x-12*s,y+180*s,24*s,540-y-180*s,white,M,4)+at(x,y,tw+(back?at(0,0,rotor(),1,R(0,119)):circle(0,0,22,W,K,4)),s)+(back?'':sprite('Rotor',x,y,s*1.61))
}
function rotor(){
 return loop(3,j=>at(0,0,p('M-10 -8L-19 -85 -5 -207 2 -232 9 -227 18 -76 9 -12Z','#f7efd6','#233955',6)+p('M-14 -79L-3 -29 -1 -207Z','#81adc3')+l('M-4 -198L10 -199M-7 -180L11 -181',A,9),1,j*120))+circle(0,0,25,white,K,5)+circle(0,0,13,teal,K,4)+circle(-3,-4,4,ice)
}
function sky(){
 let dawn=idx===0, high=[2,5,6].includes(idx),water=[0,1,3,4].includes(idx)
 let a=b(-600,-300,6000,900,url('sky'))+b(-600,-300,6000,560,url('dots'),K,0,.09)
 let x=[1380,1840,3570,3500,2670,2380,3540,3600][idx],y=dawn?266:idx===7?246:28
 a+=at(x,y,loop(26,j=>at(0,0,p('M-2 -80L-80 -1310 67 -1170 0 -40Z',white),1,j*360/26,.085)))+glow(x,y,840,551)+circle(x,y,dawn?127:idx===7?195:109,'#fff6c8')+ring(x,y,dawn?136:idx===7?205:118,white,3,.44)
 a+=loop(24,j=>cloud(j*257-508,R(-52,301),R(32,105)*.01,idx===7?'#ffdc89':white))
 a+=loop(42,j=>{let v=R(-550,4980),u=R(20,304);return seg(v,u,v+R(38,390),u-6,white,R(1,6),.47)})
 const hills=(base,ht,col)=>p('M-600 530'+loop(59,j=>'L'+(j*105-595)+' '+(base-sin(j*.31+idx)*ht-R(-16,16)-cos(j*.83)*ht*.3))+'V570H-600Z',col)
 a+=g('',hills(320,47,Y),.38)
 if(high){
 a+=loop(4,j=>town(j*1653-396,409,15,.74,true))+hills(380,74,Y)
 a+=loop(12,j=>turbine(j*525-517,274+sin(j)*83,R(23,54)/100,true))+g('',hills(429,45,M),.83)
 }else{
 a+=town(-536,395,23,.82,true)+town(1807,387,49,.75,true)
 a+=town(-401,411,17,.77,false)+town(2251,410,48,.54,false)
 if(water){
 a+=b(-600,390,6000,183,idx===0?'#7e859f':idx===3?'#2f8eb2':'#5a93b4')+b(-600,392,6000,134,url('mist'))+b(-600,391,6000,4,white,K,0,.83)
 a+=loop(640,k=>{let u=R(-562,5250),v=R(394,536);return b(u,v,R(4,113),R(2,7),Math.abs(u-x)<160?gold:pick([white,Y,M,ice]),K,0,R(19,62)/100)})
 if(dawn)a+=loop(33,j=>b(x+R(-107,71),396+j*3,R(22,100),4,white,K,0,.79))
 }else a+=town(-534,528,56,1.33,false)
 }
 a+=loop(25,j=>at(j*242-540,134+99*cos(j*.86),l('M-23 -6Q-9 -10 0 5Q8 -9 23 -9',M,4),R(24,81)*.01,j%5*6-11))
 return a+b(-560,371,5990,192,url('fade'),K,0,.34)
}
function wire(x,y,u,v,sag=90,w=5,c=K){return l('M'+x+' '+y+' Q'+(x+u)/2+' '+((y+v)*.5+sag*2)+' '+u+' '+v,c,w)}
function flags(x,y,u,v,sag=92,size=1){
 let n=~~((u-x)/82/size)
 return wire(x,y,u,v,sag,4)+loop(n,j=>{let t=(j+.5)/n;return at(x+t*(u-x),y+t*(v-y)+4*sag*t*(1-t),p('M-31 0H31L-4 79Z',[C,white,D,teal,P][j%5],K,4)+p('M-18 13H8L-9 48Z',white,K,0,.36),size,Math.atan2(v-y+4*sag-8*sag*t,u-x)*180/PI)})
}
function leaf(x,y,s,flip=1){
 return trans(x,y,flip*s,p('M0 0Q-43 -128 8 -293Q-10 -124 24 0Z',M,K,6)+loop(8,i=>seg(-16,-i*26-25,8,-i*26-29,K,3))+loop(7,j=>at(0,-288,p('M-6 7C12 -55 133 -137 209 -42L162 -56 151 -70 150 -57 124 -54 101 -72 111 -50 76 -42 52 -47 43 -32Z',j%2?'#367d86':'#246476',K,5)+p('M9 -6Q78 -90 184 -61Q107 -119 9 -6Z',ice,K,0,.41),.68+.12*(j%3),j*49-112)),s)
}
function spkr(x,y,r){
 return at(x,y,circle(0,0,99,M,K,10)+circle(0,0,85,url('disc'),C,5)+loop(4,i=>ring(0,0,74-i*8,K,4))+circle(0,0,39,B,K,7)+l('M-23 -8Q-14 -32 9 -26',Y,6),r/100)
}
function rail(x,y,w,col=M){
 return b(x,y+3,w,108,url('mesh'),K,4,.7)+b(x,y-6,w,14,col,K,4)+b(x,y-6,w,3,C)+loop(Math.ceil(w/213),i=>b(x+i*213,y-12,17,123,col,K,5)+b(x-2+i*213,y-15,20,11,C,K,4))
}
function pole(x,y,h=550){
 return at(x,y,b(-11,-h,22,h,B,K,6)+b(-9,-h,5,h,D)+b(-25,-71,50,71,M,K,7)+loop(3,j=>b(-15,-h+j*36,30,11,Y,K,4))+b(-21,-h-22,42,22,M,K,6))
}
function lamp(x,y,s,flip=1){
 return trans(x,y,flip*s,p('M-10 0V-288L61 -355H128V-340H70L10 -281V0Z',M,K,6)+b(74,-363,101,35,H,K,7,1,9)+b(88,-339,73,8,white)+b(-21,-64,42,67,M,K,5)+b(-11,-283,6,202,D),s)
}
function dock(x,y,w){
 return b(x,y,w,158,H,K,7)+b(x,y,w,14,Y,K,3)+loop(~~(w/228),i=>at(x+110+i*228,y,b(-23,-49,46,49,M,K,7)+b(-41,-57,82,19,H,K,7,1,5)+b(-36,-54,70,5,C)+b(-18,27,36,14,Y,K,4)))
}
function tag(x,y,s,label,col=D){
 return at(x,y,loop(27,j=>circle(R(-174,170),R(-38,38),R(2,8),col))+p('M-161 -24L-176 23 -124 15 -145 43 92 19 138 30 152 11 131 8 173 -41 105 -33 106 -53 -48 -29Z',K)+g('skewX(-18)',txt(5,22,label,58,M)+txt(0,15,label,58,col))+l('M-105 35Q-28 16 112 20L74 29',white,5)+loop(3,j=>b(-112+j*17,28-j*3,5,R(12,36),col,K,0,1,3)),s,-7)
}
function badge(i,c){
 let d=''
 switch(i){
 case 0:d=loop(5,k=>at(0,0,l('M-106 39Q-49 10 0 34T105 27',c,9),1,0,k===0?1:0))+l('M-116 62Q-55 31 0 55T116 47M-91 4A93 93 0 0 1 91 4',c,10)+loop(9,j=>at(0,0,l('M0 -117V-94',c,12),1,j*20-80));break
 case 1:d=p('M-125 -57H125L78 8H-77ZM-95 22H-64V76H72V22H100V105H-95Z',c)+loop(4,j=>seg(-79+j*43,-66,-62+j*43,-118,c,12));break
 case 2:d=loop(3,k=>at(0,0,p('M-18 -16L-28 -66 -2 -143 13 -144 24 -31Z',c),1,k*120+26))+circle(0,0,14,c);break
 case 3:d=p('M-8 -122L-110 31H-8ZM13 -98Q83 -58 103 31H13ZM-132 46H122L88 93H-89Z',c);break
 case 4:d=p('M-133 70Q-2 -176 117 -39C55 -47 19 60 124 40Q95 99 -4 72C-63 51 -67 101 -133 70Z',c)+l('M-116 97Q-50 83 0 98T113 81',c,10);break
 case 5:d=p('M-120 -115H120V-97H19V-68H-23V-97H-120ZM-120 22H120L89 77H-92Z',c)+l('M-100 17L-69 -46H74L95 17M-105 98H105',c,13);break
 case 6:d=loop(12,k=>at(0,0,e(0,-90,17,37,c),1,k*30))+ring(0,0,37,c,17);break
 case 7:d=loop(7,k=>b(-82+25*k,-[24,68,43,114,43,68,24][k],14,[48,136,86,228,86,136,48][k],c))+l('M-108 -84L-162 -32 -107 38 M109 -84L165 -32 109 38',c,15);break
 default:d=ring(0,0,72,c,17)+loop(12,k=>at(0,0,p('M-13 -91L0 -135 13 -91Z',c),1,30*k))
 }
 return d
}
function floor(){
 let short=idx>=8,end=short?1920:8832,n=short?1:3,edge=end-85,base=idx===8?gold:C,side=[359,244,405,298,388,481,362,307,334][idx]
 let a=b(-608,499,end+1220,540,K)+b(-598,509,end+1200,445,url('tile'))+b(-596,510,end+1200,437,url('grain'),K,0,.045)
 // Different tile construction and sun shadows. All marks are locked to world space.
 a+=loop(Math.ceil((end+700)/side),j=>{
 let x=j*side-292,dx=(j%6-2.5)*23
 return seg(x,550,x+dx,918,K,4,.29)+seg(x+5,550,x+dx+5,918,white,2,.108)+loop(3,i=>b(x+27+i*26,562,10,4,K,K,0,.28))
 })
 if(idx===0||idx===3)a+=loop(11,j=>seg(-590,561+34*j,end+515,561+34*j,K,2.8,.205)+seg(-590,564+34*j,end+515,564+34*j,white,2,.066))
 if([1,4,5].includes(idx))a+=loop(3,j=>seg(-590,635+99*j,end+515,635+99*j,K,3,.19))
 if([2,7].includes(idx))a+=loop(27,j=>at(j*346+13,792,p('M0 -57L89 1 0 57H66L151 1 66 -57Z',white),.8,0,.051))
 a+=loop(137,j=>at(R(-85,end),R(558,888),p('M0 0L141 -15 92 -5 52 -3Z',j%3?K:white),R(36,169)/100,R(-6,5),.072))
 a+=loop(10,j=>at(j*927-375,550,p('M0 0H273L-131 372H-337ZM327 0H358L-21 372H-56Z',idx===8?K:gold),1,0,idx===8?.071:.049))
 a+=b(-596,512,end+1200,34,B)+b(-596,938,end+1200,22,B)+loop(2,i=>b(85,i?915:546,edge-85,6,C,K,0,.54)+b(84,i?925:535,edge-84,6,K,K,0,.6))
 for(let i=0;i<n;i++){
 let x=960+i*3456
 a+=trans(x,737,1.27,g('',ring(0,0,277,base,3)+ring(0,0,223,base,7)+ring(0,0,213,base,2)+loop(48,j=>at(0,0,b(-4,-260,8,j%4?8:23,base),1,j*7.5))+badge(idx,base),.186),.535)
 for(let j of [-1,1])a+=at(x+j*849,736,loop(2,k=>b(-27,k?168:-187,54,18,C,K,0,.66)+circle(0,k?150:-153,4,D)),1,0,.76)
 a+=loop(2,k=>at(x+(k?608:-608),528,b(-129,-16,258,31,H,K,3)+txt(0,9,'SC  /  '+(Math.min(8,idx)+15)+'    '+String(i+1).padStart(2,'0'),22,white,'middle',3)))
 }
 a+=loop(2,j=>at(j?edge:85,735,b(-4,-190,8,380,C,K,0,.66)+loop(17,k=>b(13,k*23-187,29,11,D,K,0,.45)),1,j?0:180))
 a+=loop(short?5:21,j=>at(96+j*432,940,txt(26,6,String(j*4).padStart(2,'0'),18,white)+b(72,-6,24,4,C)+loop(13,k=>b(119+k*21,-6,3,k%4?5:12,Y))))
 return a
}
function rim(){
 let end=idx>=8?2560:10160
 let a=b(-601,953,end+658,432,K)+b(-589,956,end+640,205,H)+b(-589,959,end+640,8,M)+b(-589,996,end+640,7,B)
 a+=loop(Math.floor(end/403)+2,j=>at(j*403-190,979,b(0,0,380,95,B,K,7)+b(0,0,377,7,M)+loop(14,k=>b(22+k*22,27,10,47,K))+b(342,22,16,45,Y)+b(348,25,10,38,K)+circle(17,15,4,C)))
 a+=loop(15,j=>at(j*717+31,964,wire(0,41,719,41,110,13)+wire(0,36,719,36,87,6,M)+b(-62,-7,113,162,M,K,8)+b(-59,0,103,9,Y)+b(-39,32,63,61,K,H,5)+loop(4,i=>b(-30+i*13,39,7,28+17*sin(i+j),j%2?Y:C))))
 if([0,3,4].includes(idx))a+=loop(8,j=>at(j*1314+213,1085,ring(0,0,101,K,49)+ring(0,0,101,M,34)+loop(4,k=>at(0,0,b(-22,-119,44,37,C,K,5),1,k*90)),1,22))
 if([2,6,1].includes(idx))a+=loop(10,i=>at(223+i*998,1079,loop(13,k=>at(0,0,p('M0 11Q-34 -33 -8 -127L11 -55 29 -12Z',k%3?B:M,K,4),.87+cos(i+k)*.125,k*12-78))))
 if([5,7].includes(idx))a+=loop(10,i=>at(i*1120+192,1020,b(-153,-58,309,106,K)+loop(8,j=>at(-114+j*31,-31,p('M0 0H19L-18 67H-36Z',j%3?Y:C)))))
 return a
}
function train(x,y,s,air=false){
 let body=p('M-1061 -256H-76Q-6 -256 46 -207L180 -74Q217 -29 131 -4L41 14H-1061Z',air?Y:'#e4daba',K,11)
 body+=p('M-1061 -218H5L145 -87Q159 -62 116 -62H-1061Z',M,K,5)+b(-1061,-55,1208,33,C)+b(-1061,-8,1102,22,H,K,6)+p('M-108 -207H23L130 -94H-92Z',B,K,7)+p('M-96 -202H20L43 -177 -74 -101Z',ice,K,0,.45)+l('M23 -206L133 -96',white,7)
 body+=loop(6,i=>{let u=-1035+148*i;return i===1||i===5?b(u,-231,116,232,Y,K,6,1,16)+loop(2,j=>b(u+8+j*53,-208,48,102,B,K,3,1,8))+seg(u+58,-225,u+58,-8,K,4):b(u,-191,113,93,B,K,5,1,14)+p('M'+(u+4)+' -188h96l-76 80h-20Z',Y)+b(u+4,-186,104,6,ice)})
 body+=(air?b(-1001,12,991,18,M,K,6):loop(2,i=>at(-822+i*651,12,b(-76,-10,154,55,H,K,6)+loop(2,j=>circle(j*100-52,37,27,M,K,7)+circle(j*100-52,37,10,K)))))+b(-915,-280,507,21,M,K,7)+b(-297,-268,146,15,K)+e(116,-37,34,11,white,K,4)+record(-66,-22,45,C)+txt(-549,-22,air?'SKYLINE     20':'SEA   EXPRESS',31,K)
 if(air)body+=b(-773,-397,76,141,B,K,9)+b(-296,-397,76,141,B,K,9)+l('M-753 -349L-308 -271M-285 -356L-678 -269',M,16)
 return at(x,y,body,s)
}
function pier(){
 let a=rail(-529,443,9104)
 for(let j=0;j<4;j++)a+=wire(-533,-148+j*23,2147,-112+j*22,142,5)
 a+=pole(242,506,592)+wire(268,22,2083,-18,87)+pole(1906,511,625)+dock(-600,415,1894)
 a+=b(-521,469,1953,54,B,K,7)+sign(282,86,337,82,'PIER   08',gold,-4)+tag(634,476,.85,'RISE',C)+sprite('Vapor',2223,138,.86)
 a+=loop(5,j=>lamp(1502+565*j,509,.59+j*.072,j%2?-1:1))
 a+=flags(1963,36,3342,-81,119,.95)+leaf(2192,511,1.45)+b(2359,231,711,277,M,K,7)+p('M2222 249L2379 120H3073L3190 249Z',D,K,9)+loop(10,j=>b(2374+j*65,283,41,133,H,K,4))+sign(2725,183,398,86,'COAST  FM',white)+tag(2759,447,1.04,'98.6')
 a+=dock(3010,472,3549)+loop(5,j=>sprite('Water',3514+655*j,432,.74))
 // Sun facing boardwalk. Finely trussed canopy out over the water.
 a+=loop(2,i=>at(3485+1205*i,503,b(-37,-487,74,487,M,K,9)+b(-24,-479,10,455,Y)+b(-56,-129,111,134,H,K,8)+loop(3,k=>b(-41,-112+k*33,81,10,C))+b(-67,-506,134,41,M,K,6)))
 a+=p('M3426 18Q4090 -309 4760 21V82Q4090 -147 3426 82Z',M,K,10)+l('M3424 18Q4090 -304 4765 18',gold,8)+flags(3503,75,4668,61,119,1.12)+sign(4086,233,551,132,'TICKETS',white,-4)+record(3803,233,83,C)
 a+=loop(4,j=>at(3615+j*282,502,b(-53,-153,107,155,M,K,7,1,19)+p('M-64 -159H68L41 -102H-39Z',D,K,6)+b(-32,-148,71,17,H)+seg(-8,-81,198,-93,C,12)+b(-47,-62,34,56,H)+txt(1,-17,'0'+(j+1),30,white)))
 a+=b(4872,382,515,141,W,K,9)+loop(4,i=>at(4942+116*i,397,b(-43,-201,82,234,[C,D,P,ice][i],K,7,1,40)+b(-29,-122,58,61,B)+record(0,-91,29),1,i*5-17))
 a+=leaf(5524,524,1.37,-1)+leaf(5837,524,1.16)+dock(5848,459,2780)
 a+=loop(2,k=>lamp(6173+k*1942,506,1.1,k?-1:1))
 a+=flags(6135,50,6976,12,122)+flags(7396,12,8220,17,104)
 a+=at(7159,490,b(-451,-125,894,155,M,K,8)+loop(6,i=>b(i*137-414,-99,102,97,H,K,4))+p('M-182 -17L-121 -312H128L182 -17Z',white,K,10)+p('M-150 -161L144 -222 158 -148 -166 -91Z',A,K,6)+b(-139,-436,278,128,D,K,8)+loop(3,j=>b(-124+84*j,-426,73,113,B,K,6))+p('M-228 -418L0 -530 228 -418Z',D,K,10)+b(-233,-309,466,36,M,K,7)+record(0,-133,102,gold)+circle(0,-371,31,white)+glow(0,-370,128,94))
 a+=tag(7512,423,1.04,'DAWN',D)+sprite('Shine',7159,121,.9)+sprite('Gull',1400,157,.9)+sprite('Gull',4259,290,.76)+sprite('Gull',6482,204,.85)
 return a
}
function awning(x,y,w,h,c,lab,kind){
 let a=b(0,0,w,h,M,K,8)+b(20,12,w-40,h-10,H,K,4)+b(-12,h-76,w+27,73,Y,K,7)
 let n=Math.round(w/70),s=w/n
 a+=loop(~~(w/115),j=>b(42+j*107,62,81,104,pick([W,Y,H]),K,4)+b(50+j*107,71,66,22,C)+loop(3,k=>circle(61+j*107+22*k,128,8,white)))
 for(let i=0;i<2;i++)a+=loop(~~(w/58)-1,j=>at(41+j*58,h-85-i*23,kind?e(0,0,35,14,ice,K,3)+circle(20,0,4,K)+p('M-33 0L-51 -17V17Z',Y,K,2):circle(0,0,21,pick([C,D,ice,gold]),K,3)+l('M0 -16L13 -27',teal,6),1,-8))
 a+=loop(n,j=>at(j*s,0,p('M0 -109H'+s+'L'+(s+12)+' 8V26q-'+(s+12)/2+' 53 -'+(s+12)+' 0Z',j%2?white:c,K,5)+seg(0,6,s,6,K,5)))
 if(lab)a+=sign(w/2,-97,Math.min(w*.78,519),84,lab,white,-4)
 return at(x,y,a)
}
function market(){
 let a=town(-542,497,94,1.28,false)
 a+=loop(14,j=>{let x=j*675-532,h=R(410,746);if(j===6||j===7)return '';return at(x,502,b(0,-h,655,h,[Y,'#c88476','#8a7890','#5f8b97'][j%4],K,7)+loop(4,k=>b(k*159+35,-h+42,112,193,M,K,6)+loop(9,i=>b(k*159+44,i*18-h+60,93,8,H)))+b(-9,-h+221,675,45,B,K,6)+b(-15,-h-33,685,34,M,K,7))})
 for(let j=0;j<13;j++){
 let x=j*746-540,h=R(90,201);if(j===6||j===7)continue
 a+=at(x,0,p('M-14 -238H786L667 '+h+'Q271 '+(h-157)+' 0 '+(h+68)+'Z',[C,D,teal,white][j%4],K,6)+p('M-10 -180L593 '+(h-46)+'L666 '+h+'Z',W,K,0,.34)+l('M11 -109L631 '+(h-19),white,5,.48))
 }
 a+=loop(7,j=>pole(j*1360-179,513,642)+wire(j*1360-179,44,j*1360+1181,43,123))
 let stalls=['FRUIT','SALT  FM','', 'JUICE','','', '','', '','FRESH','', '','SALT','']
 a+=loop(14,j=>{let x=j*652-446,y=R(298,367);return j===11?b(x,312,649,205,M,K,7):awning(x,y,626,516-y,pick([teal,D,C]),stalls[j],j===6||j===7)})
 a+=loop(7,j=>flags(j*1388-297,16,j*1388+1091,42,67,.7))+leaf(4798,458,1.04,-1)+leaf(3245,411,.94,1)
 a+=tag(694,466,.86,'POP',gold)+record(356,273,89,D)+tag(3623,464,.8,'FUNK',gold)
 a+=at(5410,261,p('M-205 0Q-60 -142 155 -48L263 -133 235 2 269 111 158 57Q-59 132 -205 0Z',ice,K,11)+p('M-179 14Q11 26 161 -11L118 60Q-47 118 -179 14Z',white)+circle(-120,-11,16,K)+l('M-70 -48Q-27 -7 -74 53M-163 27H-109',K,7)+p('M-32 -71L82 -128 100 -50Z',ice,K,6),.96,-12)
 a+=at(4074,260,p('M-234 75L-104 -101 9 32 81 -51 182 79Z',white,K,7)+p('M-104 -101L9 32 -123 42Z',ice)+sign(0,11,366,101,'SALT  /  09',white,-8))+loop(5,j=>at(3754+155*j,479,p('M-49 0Q-91 -45 -27 -80L-48 -108H48L26 -80Q91 -32 49 0Z',white,K,7)+txt(0,-24,'SALT',33,M)))
 a+=loop(2,j=>trans(7192+(j?513:-513),457,j?-1:1,p('M0 -370Q-340 -208 -354 -33L-32 0Z',j?D:teal,K,9)+l('M-42 -11L-95 -281M-278 -147L-19 -120',white,8)+seg(0,20,0,-411,K,8)))
 a+=at(7191,516,p('M-503 0V-312L-197 -385V-564H195V-386L489 -302V0H258C258 -364 -258 -364 -258 0Z',C,K,12)+p('M-480 -302L0 -416 477 -303 476 -262 0 -367 -480 -263Z',M,K,7)+circle(0,-295,141,white,K,12)+loop(12,j=>at(0,-295,b(-4,-119,8,21,K),1,j*30))+l('M-7 -371L0 -295 73 -264',K,14)+circle(0,-295,14,D,K,5)+loop(2,k=>at(k?376:-376,-91,b(-93,-126,181,225,M,K,7)+record(0,-27,69,white))))
 a+=sign(7204,398,365,74,'EAST   GATE',C,2)
 for(let x of [97,1462,1880,3139,4580,5241,5890,6635,7819])a+=sprite('Ribbon',x,R(104,154),.84)
 return a
}
function ridge(){
 let a=loop(6,j=>turbine(j*1617-283,268+sin(j)*69,.59,true))
 for(let j=0;j<3;j++){
 let x=3132*j-540
 a+=at(x,0,p('M0 432L3230 192V550H0Z',M,K,7)+p('M0 441L3230 202V253L0 515Z',Y,K,5)+l('M0 476L3210 241',C,5,.56)+loop(21,k=>b(k*151,393-k*11.3,13,52,H,K,4))+l('M0 389L3225 149',K,8))
 }
 a+=loop(6,i=>{let x=[226,1277,2355,4050,5129,6388][i],s=[.7,.8,.85,1.18,.88,.79][i];return turbine(x,[229,205,243,268,167,202][i],s)+b(x-116,466,231,66,M,K,8)})
 a+=at(4149,0,p('M-870 516Q-56 393 378 261T1389 247L1395 357Q782 238 374 361T-383 548Z',B,K,9)+l('M-809 516Q-56 401 380 270T1389 256',C,10)+loop(3,i=>b(750+i*215,277+i*9,43,243,M,K,7)))
 a+=pole(3575,493,230)+sign(3565,280,233,122,'3.2  KM',white,-4)
 a+=at(7227,510,b(-248,-273,507,303,Y,K,8)+p('M-361 -259L-420 -409H419L349 -259Z',ice,K,11)+loop(7,j=>b(-341+j*100,-384,85,101,H,K,6))+b(-453,-455,911,65,M,K,9)+sign(0,-242,483,91,'WIND   FM',white)+tag(43,-87,1.14,'HIGH',gold)+loop(2,j=>b(j*638-341,-262,42,262,H,K,8)))
 a+=loop(2,j=>at(2602+3132*j,494,p('M-297 8L-171 -147 -63 -191 17 -322 109 -321 268 -77 378 17Z',M,K,8)+p('M-62 -184L19 -318H88L-99 -102Z',Y)+b(-37,-338,161,360,H,K,11)+b(-99,-402,281,110,M,K,7)+loop(5,k=>at(-56+k*48,-391,p('M0 0H26L-14 89H-40Z',k%2?D:B)))+tag(7,-119,.54,'UP',C)))
 a+=rail(-530,432,9200)+loop(13,j=>at(j*716-100,504,p('M-144 0L-88 -104 -33 -72 41 -177 109 -111 198 -68 240 0Z',M,K,7)+p('M-73 -101L-40 -43 43 -178 -33 -71Z',C),R(47,96)*.01))
 a+=loop(3,i=>at(503+i*193,366-i*32,b(-9,-7,18,101,B,K,5)+b(-72,-86,139,102,gold,K,7)+l('M-24 -78L29 -37 -24 3',K,24)))
 a+=sign(1344,397,345,88,'HILL  09',gold,-9)+sprite('Gull',1578,151,.79)+sprite('Gull',4516,91,.74)+sprite('Ribbon',6963,197,.76)
 return a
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
use(i)
 let n=route[i][0],frames=config(),run={n,end:i>=8?0:64,frames,live}
 let file=path.join(src,n+'.json'),old=fs.existsSync(file)?JSON.parse(fs.readFileSync(file)):null
 if(mode==='rim'||mode==='sky')run.live=old.live
 for(let j=0;j<4;j++){
 let f=frames[j]; if(i>=8){f.ppu=108;f.box[2]=3024}
 if((mode==='sky'&&j!==0)||(mode==='rim'&&j!==3)||(mode==='wall'&&j!==1)){frames[j]=old.frames[j];continue}
 seq=8369+Math.min(i,8)*1219+j*771
 let a=j===0?(i>=8?theatreSky():sky()):j===1?[pier,market,ridge,()=>sail(),()=>surf(),()=>depot(),()=>bloom(),()=>parade(),()=>theatre(),()=>theatre()][i]()+b(-560,246,9316,282,url('fade'),K,0,.68):j===2?floor():rim()
 if(mode==='first'&&i===0&&j===0){f.box[2]=5798.4;continue} await writeLayer(i,f,a)
 }
 fs.writeFileSync(file,JSON.stringify(run,null,2)); console.log('baked',n,run.live.length)
}
async function proof(ids,step=32){
 let layout='',w=1920*(64/step+1)
 for(let [k,i] of ids.entries()){
 use(i);let n=route[i][0],run=JSON.parse(fs.readFileSync(path.join(src,n+'.json')))
 for(let c=0;c<=run.end;c+=step){
 let layers=''
 for(let f of run.frames){
 let pic=fs.readFileSync(path.join(plates,n+'_'+f.name+'.svg'),'utf8').split('</defs>')[1].split('</svg>')[0]
 layers+=at(-(1-f.follow)*108*c,0,pic)
 if(f.name==='Streetwall'){
 for(let item of run.live){
 let q=item.key.slice(3),x=item.x-.9*108*c
 if(x< -500||x>2420)continue
 if(q==='Rotor')layers+=at(x,item.y,rotor(),item.s/1.61,23)
 else if(typeof motion==='function')layers+=at(x,item.y,motion(q,.32),item.s)
 }
 }
 }
 layout+='<svg x="'+(1920*c/step)+'" y="'+(k*1080)+'" width="1920" height="1080">'+xml([0,0,1920,1080],layers).replaceAll('id="','id="v'+i+'n'+c).replaceAll('url(#','url(#v'+i+'n'+c)+'</svg>'
 }
 }
 let input='<svg xmlns="http://www.w3.org/2000/svg" width="'+w/4+'" height="'+(ids.length*270)+'" viewBox="0 0 '+w+' '+ids.length*1080+'">'+layout+'</svg>'
 await sharp(Buffer.from(input),{unlimited:true}).png().toFile(path.join(out,'试排'+ids[0]+'.png'))
}
async function main(){
 let [mode,...ids]=process.argv.slice(2);ids=ids.map(Number)
 if(mode==='proof')return proof(ids)
 if(mode==='loops')return loops()
 if(mode==='pack')return pack()
 if(mode==='study')return
 if(mode==='final')return finale()
 for(let i of ids)await build(i,mode)
}
process.nextTick(()=>main().catch(e=>{console.error(e.message);process.exitCode=1}))

function yacht(x,y,s,c,flip=false,label=''){
 let canvas=p('M-8 -474Q-156 -373 -276 -84L-26 -104Z',c,K,8)+p('M-26 -104L-8 -474 -131 -132Z',M,K,0,.45)+p('M17 -395L221 -118 16 -91Z',white,K,8)+p('M28 -353L183 -136 24 -115Z',ice,K,0,.67)+l('M-232 -180L-23 -197 M-188 -260L-22 -267 M-118 -349L-15 -348',white,6,.76)
 canvas+=seg(0,-494,0,-39,B,10)+p('M0 -497L124 -463 0 -432Z',c,K,5)+wire(-262,-69,2,-487,28,3)
 canvas+=p('M-325 -71L331 -87 243 -1H-239Z',Y,K,9)+p('M-291 -52L298 -65 267 -45 -282 -25Z',c)+b(-86,-117,212,53,white,K,5)+loop(4,k=>b(-62+k*44,-106,29,22,B))+record(-85,-220,47,white)
 return trans(x,y,flip?-s:s,canvas,s)+(label?at(x,y,txt(-7,-16,label,32,K,'middle',3),s):'')
}
function crate(x,y,w,c){
 return at(x,y,b(0,-210,221,210,c,K,9)+b(24,-186,175,162,M,K,5)+l('M25 -22L195 -182M24 -185L192 -27',K,35)+l('M25 -22L195 -182M24 -185L192 -27',c,24)+loop(4,i=>circle(13+194*(i%2),i>1?-196:-13,5,K))+b(-4,-212,230,14,white,K,5),w/221)
}
function sail(){
 let a=loop(15,i=>yacht(614*i-199,423,.18+.19*(1+sin(i*4.73)),[white,D,C,ice][i%4],i%3===1))
 a+=loop(5,i=>yacht([98,1261,3000,5733,6974][i],467,[.76,.98,.72,1.19,.85][i],[ice,C,D,white,teal][i],i%2===0))
 a+=dock(-566,463,9176)+loop(7,i=>sprite('Water',275+i*1215,449,.66))
 a+=loop(4,i=>crate(180+235*i,487,232,[C,white,Y,D][i]))+crate(311,267,215,D)+tag(566,372,1,'WAVE',ice)
 a+=sign(1609,324,370,91,'PIER    18',gold,-4)+pole(1823,508,488)+flags(1836,72,3485,3,115)+pole(3482,501,634)
 a+=loop(3,j=>at(2397+236*j,477,b(-5,-201,20,203,B,K,5)+ring(0,-124,83,K,42)+ring(0,-124,83,white,32)+loop(4,i=>at(0,-124,b(-21,-100,43,34,C,K,4),1,i*90))))
 // The suspended berth and its two slings
 a+=yacht(4133,408,.92,C,false,'SALT   03')+at(4104,0,loop(2,j=>at(j?413:-414,0,b(-23,-150,46,638,Y,K,9)+b(-11,-123,11,606,white)))+b(-552,34,1104,43,M,K,9)+loop(2,i=>at(i?181:-161,0,l('M-45 70L-89 418 21 422 67 71',K,13)+l('M-45 70L-89 418 21 422 67 71',D,6)+circle(0,56,33,H,K,5)+circle(0,56,16,C)))+b(-405,407,807,29,M,K,7))
 a+=sign(4488,163,322,85,'LIFT   02',white,2)+sprite('Ribbon',3667,97,.8)+sprite('Gull',2846,151,.7)
 a+=flags(4523,30,6010,42,83,.91)+pole(6021,498,474)+loop(3,j=>crate(5129+209*j,505,201,j%2?C:Y))
 a+=yacht(7481,486,1.05,D,false,'FM   98.6')+yacht(6544,485,.84,P,true)+yacht(8034,492,.79,ice)
 a+=loop(2,i=>at(6591+i*1136,502,b(-26,-288,52,305,M,K,6)+b(-32,-284,63,38,white,K,6)+circle(0,-326,47,K)+circle(0,-326,28,C)))+flags(6586,166,7720,163,88,.72)
 a+=sprite('Gull',6964,118,.82)+sprite('Shine',7593,260,.83)
 return a
}
function surf(){
 const tube=(d,c)=>l(d,K,133)+l(d,M,115)+l(d,c,88)+g('translate(0,-19)',l(d,white,12,.77))+g('translate(0,37)',l(d,K,7,.28))
 const float=(x,y,s,c)=>at(x,y,e(0,0,153,75,H,K,10)+e(0,-22,153,75,c,K,9)+e(0,-25,68,36,Y,K,6)+l('M-117 -83L-62 -49 M61 8L111 32 M116 -81L65 -47 M-110 31L-60 3',white,36),s,-12)
 let a=loop(12,j=>leaf(706*j-22,506,.87+.28*cos(j*2.2),j%2?-1:1))
 a+=b(-585,398,9275,137,teal,K,8)+b(-564,412,9239,87,ice)+loop(474,j=>b(R(-550,8655),R(418,497),R(15,124),R(2,6),j%2?white:teal,K,0,.43))
 a+=loop(12,j=>float(484+j*700,453,.54+.22*sin(j),[gold,P,C][j%3]))
 a+=loop(2,i=>at(388+i*1103,495,b(-33,-257,67,275,D,K,9)+loop(4,k=>b(-44,-k*65,88,14,K))))
 a+=tube('M388 389C388 -12 1492 -12 1492 389',C)+sign(938,163,615,149,'SPLASH',gold,-6)+float(553,333,1.07,D)+sprite('Splash',1090,397,.8)+sprite('Splash',1244,441,.59)
 a+=loop(7,k=>at(1914+k*688,473,b(-26,-304,50,304,M,K,8)+l('M-186 -310L8 -155 192 -310',H,18)))
 a+=tube('M1491 388Q2002 432 2358 172T3234 306',D)+tube('M1866 191C2193 29 2774 389 2207 427S2097 -127 2836 -47',C)
 a+=at(4079,424,p('M-218 42L-124 -294H61L176 42Z',M,K,10)+l('M-173 7L89 -244 -120 -234 130 8Z',ice,11)+b(-162,-326,658,43,C,K,9)+b(-184,-370,492,31,D,K,7)+b(-182,-420,245,52,none,H,6)+record(-12,-162,121,D)+sign(-2,-44,376,84,'HIGH   DIVE',white,-3))
 a+=loop(2,k=>at(k?5090:3222,456,b(-67,-166,135,195,M,K,8)+e(0,-140,93,69,ice,K,9)+e(-4,-134,67,51,teal,K,5)+sprite('Splash',k?5092:3218,396,.87)))+at(1908,379,b(-68,-241,135,268,D,K,10)+b(-96,-249,192,57,M,K,9)+record(0,-173,65,C))
 a+=at(5062,363,e(0,0,109,56,M,K,8)+e(0,0,91,41,teal,K,7)+l('M-54 -16H41',ice,8))
 a+=loop(2,i=>sprite('Splash',3717+i*741,385,.95))
 a+=tube('M5077 358Q5851 -78 6386 235C6760 458 5731 503 5863 96Q6074 -215 7103 94L8370 -129',C)
 a+=tube('M5334 -68C6032 42 6341 46 6654 235S7020 379 7181 403',D)
 a+=tube('M8472 56C7756 41 7492 168 7467 401',gold)
 a+=loop(2,j=>at(7182+j*286,402,e(0,0,77,42,ice,K,6)+e(0,0,62,27,teal,K,6)))
 a+=loop(4,j=>sprite('Splash',7145+j*123,376,.95))
 a+=loop(3,j=>sprite('Water',1346+2603*j,445,1.1))+sign(7347,177,446,102,'FINISH',white,-7)
 a+=rail(-540,460,9115)
 return a
}
function depot(){
 let a=''
 for(let x of [-542,26,2760,4905,5388,6098,7974,8384])a+=at(x,0,b(0,-269,149,792,M,K,9)+b(11,-266,14,754,D)+loop(6,k=>at(26,k*111-161,l('M0 0L105 105 M0 105L105 0',K,9)))+b(-39,317,236,186,H,K,9)+p('M-36 335H188V393H-36Z',C,K,5)+loop(6,i=>at(-23+i*34,338,p('M0 0H17L-7 47H-28Z',K))))
 a+=loop(3,j=>at(3065*j,0,b(-555,-142,3079,195,H,K,13)+loop(15,k=>at(k*201-545,-10,p('M0 0L98 -116 195 0Z',M,K,8)))+b(-554,44,3074,18,Y,K,8)))
 a+=loop(9,k=>at(995*k+97,0,b(0,67,403,21,B,K,5)+b(21,73,356,9,white)))
 a+=at(966,526,b(-746,-452,1523,452,Y,K,11)+b(-693,-387,1391,400,H,K,9)+loop(5,j=>b(-688,-379+j*38,1380,33,M,K,3))+loop(2,j=>at(j?578:-578,-145,circle(0,0,121,B,K,11)+loop(12,k=>at(0,0,p('M0 0L-42 -97 8 -102Z',M,K,4),1,30*k))+circle(0,0,31,K)))+sign(0,-309,522,117,'BAY   01',C)+tag(-42,-132,1.43,'REPAIR',ice))
 a+=loop(3,i=>crate(1633+i*264,516,249,i%2?C:M))
 a+=loop(2,i=>wire(2435,33,3671,82,124+i*22,7))+train(4554,364,.793,true)+b(2347,54,3278,64,M,K,9)+b(2362,69,3240,12,C)+loop(32,i=>b(2493+i*94,106,32,21,K))
 a+=loop(3,i=>at(3421+i*407,78,b(-63,0,125,71,H,K,7)+b(-44,18,88,34,gold,K,7)))
 a+=sprite('Shine',3996,143,1.1)+sprite('Vapor',1618,359,.66)+sprite('Vapor',3046,413,.61)
 a+=b(5416,431,1151,75,M,K,8)+loop(5,i=>b(5425+i*173,35,23,460,H,K,5))+wire(5422,67,6178,43,202,5)
 a+=at(7193,496,p('M-440 -66L-324 -382Q-281 -430 0 -432Q289 -430 334 -381L441 -67 392 4H-392Z','#c3d5d1',K,12)+p('M-346 -172L-274 -348Q-24 -427 271 -348L355 -171Z',B,K,8)+p('M-292 -185L-248 -312 134 -359 -52 -185Z',Y)+p('M-170 -184L-113 -271 90 -312 17 -184Z',ice)+l('M0 -361V-183M-318 -145H330',K,12)+p('M-382 -151H380L410 -87H-412Z',C,K,7)+sign(0,-318,208,60,'20   SKY',white,0)+loop(2,j=>at(j?293:-293,-91,b(-76,-39,153,68,H,K,6,1,27)+b(-51,-19,105,25,white,K,4,1,9)))+record(0,-100,86,C))
 a+=rail(-539,467,9226)+sprite('Vapor',6710,396,1)+sprite('Vapor',7719,411,.87)+sprite('Shine',6985,266,.74)
 return a
}
function sunflower(x,y,s,r=0){
 let a=l('M0 -6Q25 131 0 234',K,18)+l('M0 -6Q25 131 0 234',teal,9)+p('M16 135Q44 69 122 99Q94 159 16 135ZM16 167Q-21 117 -87 120Q-81 199 16 167Z',M,K,6)+l('M7 176L-54 142 M32 127L90 105',ice,5)
 a+=at(0,0,loop(13,j=>at(0,0,p('M0 -29Q-38 -67 1 -116Q40 -76 0 -29Z',j%3?gold:A,K,4)+p('M0 -66L-5 -94 10 -83Z',white),1,360*j/13))+circle(0,0,59,B,K,6)+circle(0,0,52,url('stipple'))+record(0,0,53,C),1,r)
 return at(x,y,a,s)
}
function mirror(x,y,s,a){
 return at(x,y,b(-14,-5,28,205,Y,K,6)+b(-36,135,72,68,M,K,6)+at(0,0,e(0,0,115,86,url('glass'),K,11)+e(0,0,103,75,none,white,5)+p('M-87 -46L-51 -66 50 63 28 73Z',white,K,0,.78)+p('M-40 -72L-25 -72 64 53 58 64Z',white,K,0,.65)+l('M-103 48Q28 133 120 12',M,10),1,a),s)
}
function bloom(){
 let a=g('',p('M-542 322Q1311 163 2218 356T5113 244T8501 335L9012 532H-542Z','#6dad87')+loop(4,j=>l('M-542 '+(383+j*33)+'Q1155 '+(157+j*42)+' 2144 '+(365+j*32)+'T5213 '+(273+j*31)+'T8660 '+(294+j*41),j%2?gold:M,21)),.83)
 a+=loop(387,j=>circle(j*24-501,362+47*sin(j/21)+R(-35,63),R(7,19),j%3?gold:C,Y,3))
 a+=loop(8,j=>mirror(j*298-89,267-71*sin(j*.52),.87+.24*cos(j),j%2?17:-21))
 a+=loop(6,j=>mirror(4855+j*203,315-j*17,.8,j*7-35))
 a+=loop(4,j=>sprite('Shine',j*597-120,236-70*sin(j*1.09),.64))
 a+=sign(817,337,489,83,'BLOOM',gold,-4)
 a+=at(2809,487,p('M-370 3V-268L5 -424 361 -266V6Z',url('glass'),K,9)+loop(6,k=>b(-358+k*128,-273,12,289,M,K,4))+l('M-378 -278L7 -420 367 -273Z',K,15)+b(-39,-234,122,230,H,K,6)+record(0,-291,76))
 a+=loop(55,j=>sunflower(152*j-148,R(402,474),R(26,54)/100,j*16))
 a+=loop(11,j=>sunflower(3288+j*147,338-157*sin(j*PI/10),.78+.2*sin(j*PI/10),-36+7*j))
 a+=loop(3,k=>sunflower(3753+k*316,323-k%2*46,1+k%2*.33,k*15))+sprite('Shine',4148,177,.73)
 a+=loop(4,k=>turbine(5619+k*271,173+44*sin(k*1.72),.49,true))
 a+=at(7203,278,b(-64,93,128,191,M,K,10)+loop(12,j=>at(0,0,p('M-61 -123L-69 -214 0 -259 64 -214 57 -122Z',url('glass'),K,9)+l('M-53 -209L1 -245 49 -212',white,7)+p('M-47 -207L-12 -232 26 -170 8 -139Z',ice),1,j*30))+record(0,0,163,C)+circle(0,0,96,url('glass'),K,8)+ring(0,0,80,white,6)+l('M-51 -49L45 47',white,21))
 a+=sprite('Shine',7235,259,1.34)+sprite('Shine',7038,171,.9)+sprite('Shine',7439,268,.72)
 a+=loop(11,j=>sunflower(j*794-78,414+34*cos(j),.72+.17*cos(j*2.7),j*33))
 a+=loop(29,j=>at(j*332-134,436,b(-12,-22,29,125,Y,K,6)+b(-23,-37,52,26,M,K,5)+wire(0,0,331,0,39,9)))
 return a
}
function crowd(x,y,n,s){
 return at(x,y,loop(n,j=>{let col=pick([H,M,B,B,K]),v=R(-13,31)
 let t=circle(0,0,24,col,K,3)+p('M-14 15L15 14 34 35 43 126H-42L-32 36Z',col,K,5)+p('M-26 37L-17 28 14 28 3 32 -17 36Z',Y)
 if(j%4!==1)t+=l('M-17 54L-46 8 -53 -39',K,16)+circle(-54,-44,10,K)+seg(-55,-47,-61,-79,j%4?D:C,8)
 if(j%5===1)t+=at(3,-61,b(-60,-41,120,72,B,K,5)+badge(8,C).replaceAll('135','132').replace(/^/,'<g transform="scale(.19)">')+'</g>'+l('M-37 25L-26 83M38 23L22 82',K,9),1,R(-13,13))
 if(j%3===1)t+=p('M-22 -1Q-2 -41 20 -16L44 -12 23 -6Z',C,K,3)
 return at(56*j,v,t,1,R(-6,6))}),s)
}
function feathers(x,y,s){
 return at(x,y,loop(11,j=>at(0,0,p('M-11 -62C-28 -88 -51 -209 0 -329Q76 -177 0 -64Z',j%2?C:gold,K,6)+l('M0 -63L4 -299 M0 -199L-30 -249M0 -149L26 -193M0 -130L-28 -171',M,5)+p('M12 -252L0 -303 28 -224Z',white),1,j*15-75)),s)
}
function floatBase(x,y,s){
 return at(x,y,p('M-711 -75L-562 61H539L695 -77 370 -59 289 -96H-412Z',C,K,12)+p('M-581 -63L-524 21H529L561 -63Z',M,K,10)+loop(5,j=>at(j*213-450,-38,loop(4,k=>b(k*39,0,23,36,C))))+loop(4,k=>circle(-396+k*260,67,53,B,K,10)+circle(-396+k*260,67,23,C,K,8)),s)
}
function parade(){
 let a=''
 a+=loop(14,j=>{let x=j*693-514,h=R(226,490);return at(x,475,b(0,-h,641,h,Y,M,7)+loop(5,k=>at(54+k*121,-h+39,b(0,0,72,177,M,K,6)+b(0,0,65,25,C)+b(0,81,69,9,Y)))+b(-23,-h-36,682,43,M,K,7)+loop(4,k=>b(61+k*149,-h-22,74,14,C)))})
 a+=loop(9,j=>flags(j*1073-338,-72,j*1073+735,-51,145,.94))
 a+=crowd(-550,337,234,.711)+crowd(-556,429,177,.98)
 a+=loop(8,k=>sprite('Confetti',554+k*997,241,k%2?1.07:.85))
 a+=feathers(946,369,1.18)+feathers(583,392,.81)+feathers(1344,399,.7)
 a+=loop(2,j=>at(j?1435:461,353,spkr(0,0,123)+spkr(0,-169,71)))
 a+=record(961,305,174,gold)+floatBase(960,434,1.07)+sign(966,396,342,68,'GOLD   11',white,-2)
 a+=loop(4,k=>{let x=1901+k*271;return pole(x,500,422)+at(x,36,p('M-81 0H89V222L4 174 -81 222Z',k%2?M:C,K,7)+record(0,91,69,k%2?gold:D))})
 a+=loop(5,j=>at(3501+j*284,366-(j%2)*38,loop(2,k=>at(0,-91,l('M0 0V-142',K,14)+circle(0,-146,19,white,K,5),1,k?27:-27))+b(-119,-113,237,189,D,K,7)+loop(4,i=>l('M'+(i*54-116)+' -93l29 147 29 -147',gold,9))+e(0,-95,119,48,white,K,9)+e(0,-95,99,32,none,C,7),.93,j%2?11:-6))
 a+=floatBase(4069,435,1.1)+record(4104,279,145,gold)+sign(4106,407,433,79,'DRUM   LINE',white,-3)
 a+=tag(2906,456,.78,'BEAT',C)+loop(4,k=>lamp(5102+k*297,490,1.12,k%2?1:-1))
 a+=at(7161,502,loop(2,i=>trans(0,0,i?-1:1,p('M330 4V-180L569 -478H744V18Z',M,K,12)+p('M391 13V-156L588 -452H641L448 -94 451 12Z',C,K,8)+b(562,-463,32,469,C,K,9)+spkr(657,-125,95)+spkr(657,-299,75)))+p('M-638 -290Q0 -625 638 -290L566 -210Q0 -453 -566 -210Z',M,K,10)+l('M-615 -262Q0 -568 615 -262',gold,15)+loop(20,i=>at(0,-244,p('M-10 -127L0 -212 22 -127Z',C,K,5),1,i*18))+record(0,-244,147,C)+sign(0,-107,456,91,'SOL    ARENA',white,-2))
 a+=loop(6,k=>sprite('Wave',1646+1080*k,418,.82))+rail(-551,483,9171)
 return a
}
function theatreSky(){
 let live=idx===9
 const c=live?'#fffeca':'#ffbe76'
 let a=b(-584,-270,3120,864,url('sky'))+b(-586,-270,3190,855,url('dots'),K,0,.142)
 a+=at(960,272,loop(44,j=>at(0,0,p('M-7 -106L-103 -1794 57 -1772 9 -104Z',j%2?white:K),1,j*360/44,j%2?.097:.044)))
 a+=glow(960,269,live?936:513,live?571:337,.92)+circle(960,267,171,c)+ring(960,267,181,gold,5)+ring(960,267,208,c,2,.78)
 if(!live)a+=circle(955,261,164,'#211c36',K,6)+circle(955,261,158,url('stipple'),K,0,.39)+p('M822 164A166 166 0 0 1 1114 211A172 172 0 0 0 822 164Z',white)
 a+=loop(14,i=>cloud(i*234-513,242-68*sin(i*2.04),.51+.24*sin(i),live?'#fff4c0':'#874e6a'))
 a+=town(-568,417,45,.91,true)+b(-566,415,3141,155,live?'#fcac61':'#614361')+loop(261,i=>b(R(-471,2414),R(417,514),R(14,94),3,live?white:Y,K,0,.7))
 a+=town(-482,461,13,1.12,false)+town(1422,461,13,1.12,false)
 if(live)a+=glow(960,328,781,286,.39)+loop(49,j=>b(R(746,1083),R(426,509),R(37,184),R(2,7),white,K,0,.66))
 return a
}
function theatre(){
 let open=idx===9
 let a=''
 for(let k of [-1,1]){
 let t=1*(k===1?-1:1)
 a+=trans(960,0,t,p('M-1570 -269H-791Q-638 -96 -556 9Q-344 220 -203 405L-313 475H-1520Z',M,K,15)+p('M-850 -226L-412 234 -242 386 -304 417 -754 205Z',Y,K,10)+p('M-1496 129L-834 129 -289 427H-1495Z',B,K,12)+l('M-894 -274L-750 -9Q-644 131 -287 397',open?gold:C,14)+loop(3,j=>at(-951,25+j*120,b(-88,-47,344,100,H,K,12)+loop(11,n=>b(-65+n*26,-17,15,51,open?gold:Y))))+loop(12,j=>at(-897,131,p('M0 5L377 -29 436 0 373 27Z',j%2?M:Y,K,8),1,j*9-37))+record(-869,129,157,C)+spkr(-867,128,107))
 }
 a+=crowd(-543,406,24,1.03)+crowd(1237,406,25,1.03)
 a+=loop(2,j=>at(960,267,loop(14,k=>at(0,0,p('M-9 -219L0 -244 10 -219Z',open?white:C),1,k*13+180*j))))
 a+=b(-562,444,3059,77,H,K,9)+loop(46,j=>b(-558+j*67,461,53,39,B,K,5)+b(-551+j*67,471,37,9,open?gold:M))
 a+=loop(2,i=>at(960,0,trans(0,0,i?-1:1,p('M-461 463L-241 416H-3V502H-442Z',H,K,7)+p('M-444 475L-239 435 -210 464Z',open?gold:C))))
 a+=sign(960,467,407,68,open?'SUN   IS   UP':'HELIO    /   12',open?gold:white,0)
 if(open)a+=loop(4,j=>sprite('Confetti',256+j*459,226,.94))+sprite('Shine',904,195,1)+sprite('Wave',1666,403,.78)+sprite('Wave',327,411,.78)
 else a+=sprite('Eclipse',960,267,1.56)+sprite('Dust',498,315,.84)+sprite('Dust',1410,334,.88)
 return a
}
const animations=[
 ['Rotor',308,308,36,6,4.5],['Water',336,72,18,6,2.25],['Vapor',176,124,20,5,2.5],['Shine',164,136,20,5,2.5],['Gull',352,96,24,6,4],['Ribbon',232,168,24,6,3],['Splash',218,180,20,5,1.66666667],['Confetti',324,282,32,8,4],['Wave',284,145,16,4,2],['Eclipse',302,302,32,8,4],['Dust',224,190,20,5,2.5]
].map(([key,w,h,cells,cols,seconds])=>({key:'SC_'+key,w,h,cells,cols,seconds}))
function motion(k,t){
 let f=T*t,alpha=u=>sin(PI*u)**2,z=(j,k)=>((t+j*k)%1)
 switch(k){
 case 'Rotor':return at(0,0,rotor(),1/1.61,120*t)
 case 'Water':return loop(15,j=>{let u=z(j,.273),x=-137+j*17+u*43,y=22*sin(j*7.72)+4*cos(f+j*2);return b(x,y,42*alpha(u),2+j%3,j%2?white:ice,K,0,alpha(u)*.77)})
 case 'Gull':return loop(3,j=>{let u=z(j,.317),q=5+11*sin(3*f+j);return at(275*u-141,19*cos(u*T),l('M-26 '+(-q)+'Q-11 '+(-q-6)+' 0 4Q12 '+(-q-4)+' 24 '+(-q),B,3)+l('M-24 '+(-q-3)+'Q-9 '+(-q-8)+' 1 0',white,2),.82,7*sin(u*T),alpha(u)*.8)})
 case 'Shine':return loop(3,j=>{let u=z(j,.3);return at(39*sin(j*8),21*cos(j*5),glow(0,0,42,42)+p('M-6 -4L0 -37 6 -6 35 0 6 6 0 39 -6 6 -33 0Z',white),.11+.79*alpha(u),u*70,alpha(u)**4)})
 case 'Vapor':return loop(9,j=>{let u=z(j,.23);return e(-47+j*10+22*sin(u*3),36-68*u,17+16*u,7+12*u,white,K,0,alpha(u)*.34)})
 case 'Ribbon':return loop(3,i=>{let dx=31*sin(f+i*.35),u=i*29-58;return at(u,0,p('M-12 -75H12Q1 -1 '+(dx+17)+' 66L'+dx+' 54 '+(dx-9)+' 73Q-13 7 -12 -75Z',[teal,white,A][i],K,3)+seg(-12,-62,13,-62,B,4))})
 case 'Splash':return loop(30,j=>{let u=z(j,.234),dx=98*sin(j*26.17),y=71-4*u*(1-u)*(133+17*sin(j*13));return at(dx*u,y,p('M-6 0L0 -12 6 0Q3 12 -6 0Z',j%3?white:ice),.73+u*.24,dx*1.4,.91*alpha(u))})+loop(8,j=>e(j*24-86,69,21,12+6*sin(f+7*j),white,K,0,.67))
 case 'Confetti':return loop(34,j=>{let u=z(j,.37567);return at(123*sin(j*79)+23*cos(u*T),u*249-127,p('M-6 -13L6 -6 3 9 -6 3Z',[gold,P,ice,white][j%4],K,1),.35+.5*Math.abs(cos(j+f*2)),720*u+43*j,.9*alpha(u))})
 case 'Wave':return loop(12,j=>{let h=-27+21*sin(2*f+j),x=j*21-115;return at(x,h,l('M0 64V0',B,11)+circle(0,0,8,B)+seg(0,1,0,-19,j%2?gold:white,7),1,14*sin(f+j*.4))})
 case 'Eclipse':return loop(12,j=>at(0,0,p('M-21 -116L-6 -126 18 -115 -4 -119Z',gold)+circle(0,-117,2.4,white),1,j*30+30*t,.61+.3*cos(f*(j%2+1))))+ring(0,0,112+13*t,white,1,.54*alpha(t))
 case 'Dust':return loop(16,j=>{let u=z(j,.327);return at(88*sin(j*43)+12*sin(u*6),u*154-78,p('M0 0L5 -10 2 5Z',gold),.93,u*44,alpha(u)*.79)})
 }
 throw Error(k)
}
async function loops(){
 use(3)
 for(let o of animations){
 let {key,w,h,cols,cells}=o
 let plate=loop(cells,j=>grp('Cel'+j,at(2+j%cols*(w+4)+w/2,2+Math.floor(j/cols)*(h+4)+h/2,motion(key.slice(3),j/cells))))
 let sheet=xml([0,0,(w+4)*cols,(h+4)*Math.ceil(cells/cols)],plate)
 fs.writeFileSync(path.join(plates,key+'.svg'),sheet)
 await sharp(Buffer.from(sheet)).png().toFile(path.join(renders,key+'.png'))
 }
}
function pack(){
 let runs=route.map(([n])=>JSON.parse(fs.readFileSync(path.join(src,n+'.json'))))
 let layers=Object.fromEntries(animations.map(q=>[q.key,{...q,ppu:108,file:'源件/烘焙/'+q.key+'.png'}]))
 for(let r of runs)if(r.live.some(l=>!layers[l.key]))throw Error(r.n)
 fs.writeFileSync(path.join(src,'routes.json'),JSON.stringify({runs,details:animations},null,2))
 fs.writeFileSync(path.join(src,'streets.json'),JSON.stringify(route,null,2))
 fs.writeFileSync(path.join(src,'reel.js'),'window.Reel='+JSON.stringify({runs,layers,route})+';\n')
}
async function finale(){
 use(8)
 let arc=p('M-45 -165A171 171 0 0 1 45 -165L34 -130Q0 -101 -27 -138Z',B,K,6)+l('M-40 -159Q4 -174 39 -159',gold,4)+p('M-33 -152L31 -151 9 -136 -20 -142Z',M)+circle(-16,-145,4,C)+l('M-29 -134L-2 -121 33 -129',P,3)
 let plates2=[['Iris',[-56,-180,112,72],arc]]
 use(0)
 plates2.push(['Car',[-915,-249,1104,316],train(0,0,.84)])
 plates2.push(['Cloud',[-400,-176,800,256],cloud(-8,0,.95,'#ffdfbe')+cloud(-102,27,.57,'#fff2cf')])
 use(9)
 let beam=loop(22,j=>at(0,0,p('M-7 -66L-53 -220 21 -71Z',white,K,0,.47)+p('M3 -49L33 -201 37 -99Z',gold,K,0,.37),1,j*360/22))
 plates2.push(['Crest',[-248,-248,496,496],beam+glow(0,0,227,227,.94)])
 for(let [k,box,draw] of plates2){
 let file='SC_'+k,svg=xml(box,draw)
 fs.writeFileSync(path.join(plates,file+'.svg'),svg)
 await sharp(Buffer.from(svg)).png().toFile(path.join(renders,file+'.png'))
 }
}

