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
const spike=sym(l('M38 73 L72 25 M30 104 L72 50 M19 121 Q38 117 42 95 L52 80 L52 119',brown,.8)+l('M35 121 L72 69 M54 116 V88 L72 98',gold,1.5))
const belfry=sym(p("M55 85L55 65L51 61L58 60L61 36L64 60L67 60L66 67L64 68L64 84ZM37 109L37 86L33 84L39 82L41 64L44 82L51 87L48 90V109Z")+p('M58 83 V71 Q61 63 62 71 V83 M40 110V92 Q42 84 44 92V110',ink))
icon("Pall",spike+eclipse(72,34,17)+belfry+sym(p("M22 107H27L31 88L34 112H39V101H52V116H57V96H67L72 66V120H22Z",ink,gold,1.6)+p("M17 112L72 119V122H34L31 118H26Z")+l("M24 126H72M36 130H72",gold,1.2))+d(72,126,5,15)+d(72,125,2,6,ink),3)
icon("Sun",eclipse(72,64,35)+sym(p('M6 57Q16 113 63 111L72 139L72 108Q22 107 6 57')+l("M19 74Q36 105 67 102",line,2))+d(72,101,4,13))
const niche=sym(l("M11 129H28V70Q26 39 72 11M33 128V70Q31 41 72 17M41 78Q32 50 72 24",gold,1.1)+l("M18 118V67L23 40L25 69V114M19 120H62",brown,1.3)+d(29,93,3,11)+d(23,48,2,14)+p("M12 129L22 125H45L72 131H12Z")+circ(36,51,1.5))
function plate(n,body){icon(n,niche+body+d(72,132,4,10)+d(72,10,2.5,9),3)}
plate("Bury",eclipse(72,49,13)+sym(p('M72 61L94 73L87 119H72Z',ink,gold,2.1)+l('M72 66L89 76L83 114H72',gold,1.5)+p('M72 108Q65 94 57 95Q50 82 39 86Q51 108 72 115')+l('M72 114L44 90',ink,1.1)+p('M72 116Q56 106 36 109Q50 118 72 119',line))+d(72,83,3.3,12)+l('M65 81H79',line,2))
plate("Inherit",eclipse(72,55,16)+sym(l('M51 62Q38 74 49 97L67 112V123M41 121L58 117',brown,1.6)+p('M43 69Q52 72 56 88L67 94Q51 73 59 74L71 86L70 114L50 99Z',gold)+l('M55 90L66 99M50 88L58 98L67 103',ink,1)+p('M55 109L68 117V124H54Z')+d(53,56,1.6,7))+p('M61 61L60 47L68 54L72 43L76 54L84 47L83 61Z',line)+d(72,71,3,9))
plate("Profane",eclipse(72,66,22)+sym(l('M36 50Q52 102 71 112M47 92L46 112L51 116M55 99V115',gold,1.5)+p('M43 77Q59 97 71 94L70 103Q52 96 43 77',gold))+p("M82 28L81 63L98 61L69 84L83 81L56 127L64 89L49 95L70 70L53 73Z","#da7350",line,1.25)+p('M77 47L77 67L85 66L61 84L69 74L61 75Z',ink))
icon("Candle",niche+eclipse(72,59,19)+p("M60 121V84L69 86L83 80V121Z")+p('M65 120V93L69 98L71 94L75 89L74 120Z','#64503b')+p('M72 77C48 70 77 44 72 32C92 54 81 68 77 71C82 58 76 57 75 51C74 62 64 64 72 77','#fff4c3'))
icon("Chain",eclipse(72,69,27)+seq(2,i=>g('rotate('+(i*180+40)+' 72 72)',l('M84 49V31A12 12 0 1 0 60 31V62L66 56M84 47L89 43M72 6V33',gold,6)+l('M81 49V30A9 9 0 1 0 63 30V53',line,1.4)+d(72,39,3,7)))+d(72,72,3,9))
icon("Flask",circ(72,89,53,sun)+p("M57 28H87V54C125 74 110 115 91 123L86 132H58L53 123C34 115 19 74 57 54Z",ink,gold,5)+p("M42 83L59 88L96 78Q112 113 72 124Q39 117 42 83","#b0442c")+p('M55 82Q45 112 73 121Q44 121 44 89ZM73 89Q95 96 99 79Q91 113 73 89','#ec8355')+r(51,36,42,8,gold)+r(59,15,26,16,gold)+d(72,66,6,11)+l("M37 78Q76 63 106 78M60 126H85",line,2))
icon("Ember",circ(72,71,68,sun)+p("M75 8Q98 50 66 79Q87 68 108 46Q111 100 73 120Q97 94 93 81L66 108Q23 79 56 43Q52 60 57 62Q78 34 75 8")+p("M57 125L29 95L69 129L113 95L83 125L71 139Z")+d(44,49,3,12)+d(100,29,3,11))
icon("Borrow",sym(p("M72 119Q19 98 21 43L72 74V88L37 68Q44 93 72 97Z")+p("M7 86Q34 120 72 123V138Z"))+d(72,42,12,40)+d(72,42,5,22,ink))
icon("Star",circ(72,72,69,sun)+circ(72,72,41,"none","#a6d4df",4)+seq(4,i=>g("rotate("+(i*90)+" 72 72)",p('M60 72L72 3L84 72Z','#b0ebff')))+d(72,72,14,22,ink)+d(72,72,7,12,"#ffffff"))
icon("Lock",circ(72,72,23,ink,"#040507",12)+circ(72,72,24,"none","#fffdf0",6)+d(72,72,9,14,"white")+seq(4,i=>g('rotate('+(90*i)+' 72 72)',p('M60 31L72 5L84 31L72 39Z','white','#0c0b0a',4))))
icon("Sword",g('rotate(41 72 72)',p('M72 -5L87 22L82 94H62L57 22Z','url(#silver)',ink,2)+p('M72 2L75 29L72 92L66 30Z','#514535')+p("M42 94L49 89H95L102 94L102 105L83 97H77V126L83 135L72 146L61 135L67 126V97H61L42 105Z",gold,ink,2)+d(72,95,8,14)+d(72,95,4,8,ink)+l("M68 108H76M68 116H76M68 124H76",ink,2)))
icon("Knife",g('rotate(38 72 72)',p("M85 8Q97 47 66 87L48 80Q81 45 85 8","url(#silver)",ink,2)+p("M87 22Q86 52 62 86L58 83Q78 53 87 22","#6a685c")+p("M32 72Q54 87 75 76L87 88L64 92L53 124L42 120L51 91L33 85Z",gold,ink,2)+circ(46,129,10,ink,gold,5)+d(59,84,5,11,ink)))
icon("Staff",g("rotate(41 72 72)",p("M68 50L71 157L76 50Z",gold,line,1)+p("M68 58Q27 21 65 -4Q46 32 72 42Q97 30 83 -4Q118 24 76 58Z",gold,ink,2)+d(72,17,7,23,'#a9ddf5')+d(72,19,16,4,'#e2f8ff')+l('M61 55H83M66 63H78M66 70H78',line,3)+d(72,115,4,10)))
icon('Empty',l('M14 127L130 17',ink,15)+l('M14 127L130 17','#f8b09a',6))

// Exchangeable button faces. Sliced edges preserve the engraved points at all widths.
const fl=(c,k=1)=>grad("toned",[[0,c,0],[.1,c,.78*k],[.5,c,k],[.9,c,.78*k],[1,c,0]])
for(let panel of [false,true]) for(let [i,n] of ['Rest','Hover','Focus','Press','Off'].entries()){
 let big=panel?268:76,m=big/2,w=512
 let fg=['#7f6f54','#edd4a0','#f7d49c','#eb8867','#86796c'][i]
 let a=[.24,.67,.98,.97,.45][i],bg=['#0e0d0c','#59422e','#75502c','#893c24','#141415'][i]
 let s=fl(bg,panel?.58:i===0?.1:i===2?.83:.67)+r(0,6,w,big-12,'url(#toned)')+dust(23,9,467,big-18,panel?375:94)
 for(let k of [0,1]){
 let q=p('M11 6L253 5L502 6L491 7L40 7Z',fg,"none",1,a)
 if(i===2||i===3)q+=l("M25 10H137M373 10H485",fg,1.1,.85)+p("M252 5L256 1L260 5L256 10Z",fg)
 if(panel)q+=l("M28 61V24L50 7M35 38V24H75M484 61V24L462 7M477 38V24H437",fg,1.7,a)
 s+=k?g("translate(0 "+big+") scale(1 -1)",q):q
 }
 let marker=i===4?l('M-5 6L1 -6M1 6L7 -6',fg,2.8):i===0?'':i===1?l('M-6 -8L4 0L-6 8',fg,2):i===2?circ(0,0,37,sun)+d(0,0,11,17,line)+d(0,0,6,12,ink)+d(2,0,3,6,line)+p("M13 -5L23 0L13 5Z",line):p("M-9 -12L7 0L-9 12L-5 0ZM7 -12L23 0L7 12L12 0Z",line)
 s+=g('translate(23 '+m+')',marker)+g('translate(489 '+m+') scale(-1 1)',marker)
 seal((panel?'Arch':'Thread')+n,w,big,s)
}
let panelbg=grad("cloth",[[0,"#201e1e"],[.3,"#141417"],[.7,"#111113"],[1,"#211d19"]],true)+r(0,0,512,360,'url(#cloth)',.986)+'<g opacity="0.105">'+dust(0,0,512,360,4900)+'</g>'
for(let x of [0,1])for(let y of [0,1]){
 panelbg+=g('translate('+(512*x)+' '+(360*y)+') scale('+(x?-1:1)+' '+(y?-1:1)+')',l('M9 180V31L30 9H256M15 180V24L24 15H256',gold,1,.68)+l('M8 84V53L53 8H108M26 74V26H74',gold,1.5,.73)+d(31,31,4,7)+d(15,80,2,6)+d(80,15,6,2))
}
seal("Cloth",512,360,panelbg)
seal("Fine",768,36,p("M0 19L350 17V18L380 18L388 18L418 18V17L768 19L418 20H350Z")+d(384,18,9,13)+d(384,18,6,9,ink)+d(384,18,3,5)+d(351,18,5,4)+d(417,18,5,4))
seal("Trace",512,20,p("M0 10L53 8H459L512 10L459 12H53Z")+dust(40,9,432,2,260))
seal("Shade",512,40,r(0,0,512,40,veil))
seal("Shadow",512,256,grad("shade",[[0,"#000",.97],[.6,"#080606",.72],[1,"#050406",0]],0,1)+r(0,0,512,256,'url(#shade)'))
seal("Black",16,16,r(0,0,16,16,"#0a090a"))
seal("Margins",512,64,grad("l",[[0,ink,.88],[.38,ink,.73],[.66,ink,.11],[1,ink,0]])+r(0,0,512,64,"url(#l)"))
seal("Well",512,32,p("M1 16L14 1H498L511 16L498 31H14Z",ink,"#070608",2)+l("M2 16L16 3H496L510 16L496 29H16Z",gold,2)+l("M19 5H493M19 27H493","#805932",1.2))
for(let [n,c,h] of [['Blood','#a82524','#ef7161'],['Breath','#378471','#aed8a5'],['Strain','#cb8341','#ffe39c'],['Time','#46828a','#c6fbfa']]) {
 seal(n,512,24,grad('liquid',[[0,'#291212'],[.19,h],[.3,c],[.6,c],[.95,h],[1,c]],true)+r(0,0,512,24,'url(#liquid)')+dust(0,2,510,20,950)+r(511,0,1,24,line))
}
seal("Cap",108,64,p("M2 32L12 5H96L106 32L96 59H12Z",ink,gold,2)+l('M12 54H96M12 9H96',brown,1.5))
seal("Fume",960,204,seq(105,i=>g('translate('+(120+720*rnd())+' '+(70+60*rnd())+') scale('+(60+85*rnd())+' '+(15+rnd()*52)+')',circ(0,0,1,'url(#foam)','none',0,.04+rnd()*.11))).replace(/^/,grad('foam',[[0,"#c2c0ba",.5],[1,"#aaa8a3",0]],0,1)))
seal("Sparks",768,384,seq(56,i=>{
 let x=10+744*rnd(),y=10+364*rnd(),s=.4+rnd()*1.1
 return g('translate('+x+' '+y+') scale('+s+') rotate(-34)',circ(0,0,6,sun)+p('M0 -3L.8 .5L0 1.9L-.8 0Z','#ffe5a0'))
}))
seal("Cinder",256,256,circ(128,128,127,sun))
seal("Wax",320,320,grad('red',[[0,'#380d0a'],[.45,'#9b2c1a'],[.8,'#63150d'],[.91,'#d56440'],[1,'#390908']],0,1)+p('M281 124Q306 175 273 200Q279 240 229 256Q210 285 169 278Q114 298 89 260Q32 246 42 185Q14 157 38 124Q37 81 90 68Q107 22 174 34Q206 20 226 52Q282 60 281 124Z','url(#red)')+circ(160,160,99,'none','#400e0c',5)+circ(160,160,105,'none','#e68558',2)+rays(160,160,36,91,9,brown)+dust(97,100,123,118,620))


