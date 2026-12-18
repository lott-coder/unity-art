// Authored vector plates in 144-unit space. Run with Node and @resvg/resvg-js.
const fs=require("fs"), path=require("path"),{Resvg}=require("@resvg/resvg-js")
const dir=process.argv[2];fs.mkdirSync(dir,{recursive:true})
const gold="url(#brass)",veil="url(#veil)",sun="url(#sun)",brown="#805d36",line="#f6dba5",ink="#151415"
let seed=711
function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join("")
function grad(n,st,y=false,rad=false){
 let tag=rad?'radialGradient':'linearGradient'
 return '<'+tag+' id="'+n+'" '+(!rad&&y?'x2="0" y2="1"':'')+'>'+st.map(([t,c,a])=>'<stop offset="'+t+'" stop-color="'+c+'" stop-opacity="'+(a??1)+'"/>').join('')+'</'+tag+'>'
}
let defs=grad("brass",[[0,"#8e6339"],[.17,"#e2be7c"],[.36,"#ffe6b4"],[.55,"#b18550"],[.72,"#dab375"],[.91,"#ffebc6"],[1,"#7e562f"]])+grad("veil",[[0,ink,0],[.15,"#0c0c0f",.76],[.5,"#0b0b0e",.94],[.85,"#0c0c0f",.76],[1,ink,0]])+grad("sun",[[0,"#ffebc8"],[.25,"#e89a44",.59],[.53,"#e18133",.18],[1,"#f57b29",0]],0,1)+grad('silver',[[0,'#efe4ce'],[.48,'#d5c9b0'],[.54,'#827869'],[1,'#efdebb']],true)
function p(d,c=gold,stroke='none',width=1,a=1){
 return '<path d="'+d+'" fill="'+c+'" stroke="'+stroke+'" stroke-width="'+width+'" opacity="'+a+'"/>'
}
function l(d,c=gold,w=1,a=1){return p(d,'none',c,w,a)}
function circ(x,y,r,c=gold,s='none',w=1,a=1){
 return '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'" stroke="'+s+'" stroke-width="'+w+'" opacity="'+a+'"/>'
}
function r(x,y,w,h,c,a=1){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+c+'" opacity="'+a+'"/>'}
function g(t,s){return '<g transform="'+t+'">'+s+'</g>'}
function sym(s){return s+g("translate(144,0) scale(-1 1)",s)}
function seal(n,w,h,body,scale=1){
 let svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+w+' '+h+'" width="'+w*scale+'" height="'+h*scale+'"><defs>'+defs+'</defs>'+body+'</svg>'
 let png=new Resvg(svg).render().asPng();fs.writeFileSync(path.join(dir,n+'.png'),png)
}
const dust=(x,y,w,h,N=850)=>seq(N,i=>r(x+w*rnd(),y+h*rnd(),.5+rnd()*4,.5+rnd()*1.5,i%4?'#120c0a':'#fbe4b6',rnd()*.24))
const d=(x,y,w,h,c=gold)=>p('M'+x+' '+(y-h)+'l'+w+' '+h+' -'+w+' '+h+' -'+w+' -'+h+'Z',c)
function rays(x,y,N,R,A,col=gold){return seq(N,i=>g('translate('+x+' '+y+') rotate('+(360*i/N)+')',p('M-1.25 -'+R+'L0 -'+(R+A*(i%3===0?1:i%2?.35:.6))+'L1.25 -'+R+'Z',col)))}
const eclipse=(x,y,R)=>g('translate('+x+' '+y+') scale('+R/24+')',circ(0,0,51,sun)+rays(0,0,36,27,19,line)+circ(0,0,26,'none',gold,1.2)+circ(0,0,22,ink,line,2)+p('M-19 4 Q-12 21 8 18 Q-14 26 -19 4',gold))
function icon(n,s,k=2){seal(n,144,144,s,k)}
function bell(x,y,sc=1){
 let s=
    circ(72,23,10,ink,gold,4)+circ(72,116,11,gold,ink,2)+
    p("M19 111Q40 99 41 57Q42 33 62 30L82 30Q102 33 103 57Q104 99 125 111V116Q71 126 19 116Z",ink,gold,3)+
    p("M43 48Q68 39 101 48L103 52Q71 44 42 52ZM39 91Q72 86 105 91L109 98Q72 94 35 98Z",gold)+
    sym(p("M49 50Q42 84 41 88H51L56 51Z","#c0914d",line,.75)+l("M57 89L61 52Q72 44 72 84",gold,1.6)+l("M46 80L49 54M45 85L50 54M45 110H72",gold,1.5))+
    p("M23 109Q72 101 121 109L124 114Q72 111 20 114Z",gold)+
    l("M69 32L83 52L78 65L92 89L83 93L96 113",ink,4)+l("M69 32L83 52L78 65L92 89L83 93L96 113",line,1.4)
 return g("translate("+x+" "+y+") scale("+sc+") translate(-72 -72)",s)
}
const cold="#9cbfc5",dark="#12121a",steel="#476566",pale="#e9f4ea",copper="#e0894f"
const mirror=s=>s+g('translate(640 0) scale(-1 1)',s)
const ribbon=(x,y,w,h,c)=>g('translate('+x+' '+y+') scale('+w+' '+h+')',p("M0 0 Q.4 -.08 1 0Q.5 .14 0 0",c))
const arch=mirror(l("M8 227L92 225Q88 64 320 13M0 199H72Q73 60 320 9M17 192H63Q74 57 320 6",gold,1.3)+d(69,200,6,9)+d(46,200,11,2)+p("M80 171L87 151L90 169L80 189L73 170Z",gold)+l("M67 213H256",brown,1.2))
function city(far){
 return seq(33,i=>{
 let x=48+i*17+rnd()*8,y=208-(20+Math.pow(rnd(),1.8)*79)*(1-Math.abs(320-x)/370),w=8+rnd()*15
 let c=far?"#564330":gold
 return g("translate("+x+" "+y+")",p("M0 0L"+w/2+" -"+(rnd()*22+19)+"L"+w+" 0V"+(213-y)+"H0Z",far?"#261f1a":"#17151a",c,1.1)+l("M0 3H"+w+"M3 7V"+(212-y),c,1)+r(6,12,2,5,copper)+r(6,24,2,6,far?brown:line))
 })
}
function steeple(x,y,s){
 return g("translate("+x+" "+y+") scale("+s+")",p("M-18 120V17L-24 11L-15 12L-15 0L-10 2L0 -74L10 2L15 0L15 12L24 11L18 17V120Z",dark,gold,1.7)+p("M-10 8L0 -69L1 8Z",gold)+l("M-16 18H16M-17 21H17M-10 68V34L-6 28L-3 34V68M3 68V34L6 28L10 34V68M-17 76H17M-11 116V86H11V116",gold,1.3)+d(0,-70,3,12))
}
let halo=circ(320,107,104,'none',gold,1)+rays(320,109,72,89,18,line)+circ(320,109,86,ink,gold,2)+circ(320,109,80,"#39261a",gold,1)
let atmosphere=seq(92,i=>{let y=52+rnd()*134,x=127+rnd()*366;return ribbon(x,y,(rnd()-.5)*156,8+rnd()*6,i%3?brown:line)})
let towers=mirror(steeple(182,104,.91)+steeple(142,144,.57)+steeple(225,143,.57)+p("M80 205H115L161 180L200 183L221 160L236 119L264 156L298 181L320 186V221H80Z",ink,gold,1.3)+l("M139 204H268M213 186L239 158L253 186M240 158V204M173 193V200M181 193V201M189 193V200",gold,1.8))
let echo=mirror(seq(4,i=>l("M"+(256-i*12)+" "+(103-i*9)+"Q"+(212-i*13)+" 124 "+(253-i*11)+" "+(148+i*10),gold,1.9-i*.25)))
let cityArt=circ(320,113,113,sun,"none",0,.5)+atmosphere+city(true)+arch+halo+city(false)+towers+echo+circleBell()
function circleBell(){return circ(320,104,66,ink,gold,1.7)+r(317,12,6,56,gold)+bell(320,113,1.15)+g("translate(0,6)",p("M103 207H537L529 213H111ZM159 220H481L368 222H285Z",gold)+d(320,216,14,13)+d(320,216,6,7,ink))}
let river=seq(7,i=>g("translate(0 "+(134+14*i)+")",seq(11,j=>{
 let x=38+49*j+7*rnd(),q=15+rnd()*65;
 return g("translate("+x+" "+(-9+rnd()*12)+")",p("M0 0 Q"+(q*.42)+" 3 "+(q*.74)+" -6Q"+(q*.86)+" -11 "+q+" -7Q"+(q*.84)+" -8 "+(q*.81)+" -3Q"+(q*.48)+" 9 0 0",i%2?steel:cold))
})))
let ship=mirror(p("M320 121H222L200 103L173 72L182 112L203 149L226 164L320 171Z",ink,gold,2)+p("M320 119L226 116L243 98L320 90Z",dark,gold,2)+p("M320 141Q218 152 176 79Q189 152 320 147",gold)+l("M189 122L211 152L322 164M255 111L268 102L320 97",gold,1.4)+seq(6,i=>g("translate("+(223+i*12)+" 148)",l("M0 0L6 10",gold,2)))+d(183,95,4,17))
let spray=seq(108,i=>ribbon(102+rnd()*395,162+rnd()*61,14+rnd()*41,11,i%3===0?cold:steel))
let seaArt=mirror(l("M12 137H210M25 141H208M67 146H205M89 107Q142 86 174 101M48 86Q89 82 121 84",cold,1.1,.75)+p("M11 137Q52 122 93 129Q114 114 143 115L178 136Z","#273c44",cold,1)+d(47,136,9,3,cold))+eclipse(320,66,30)+seq(31,i=>d(133+rnd()*371,14+rnd()*83,.9,2.35,i%2?line:cold))+river+ship+eclipse(320,129,16)+spray+mirror(l("M17 215H160L206 218H272M122 224H301",cold,1.6))+d(320,222,7,10,line)
seal("LastCity",640,244,cityArt,2);seal("LastSea",640,244,seaArt,2)
icon("LastBell",bell(72,73,1.12))
icon("LastHigh",p("M12 84L49 42H96L134 84L102 112H44Z",ink,cold,5)+p("M17 83L52 44H96L124 82Z",cold)+p("M44 75L63 55H81L101 75Z",ink)+d(72,66,9,14,pale)+l("M29 121H115",cold,6))
icon("LastLow",seq(3,i=>g("translate(2 "+(i*30)+")",p("M6 57Q31 69 63 41Q97 12 135 51Q104 35 85 57Q54 89 6 57",i===0?line:cold))))
icon("LastDry",l("M10 41H134M28 48V124M116 48V124",gold,8)+p("M40 118L65 68H81L105 118Z",gold)+d(72,36,17,22,ink)+d(72,36,9,12,line))
icon("LastCrash",p("M11 32L52 61L65 53L72 9L81 53L92 61L134 32L103 88L72 135L38 88Z","#b24530","#ffd2a0",4)+p("M36 61L72 84L110 61L72 120Z",ink)+d(72,81,7,29,"#ffdcc1"))
icon("LastEnemyStar",circ(72,72,47,"none","#ee7765",5)+seq(6,i=>g('rotate('+(60*i)+' 72 72)',p("M62 67L72 0L82 67Z","#ffad98")))+circ(72,72,12,ink,line,4))



