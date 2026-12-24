// Native-size cel registration and offline packing. No runtime dependencies.
const {PNG}=require('pngjs'),sharp=require('sharp'),fs=require('fs'),path=require('path');
process.chdir(__dirname)
const out=process.argv[2]||'./export'
fs.mkdirSync(out,{recursive:true})
const pose={},scale=2.4;
// coordinates in original material: x of centerline, sole height, size multiplier;
// tsuba, original blade cutline end, new blade angle in screen degrees, projection
Object.assign(pose,{
 JA0:[284,595,1],JA1:[897,594,1],JA2:[190,1234,1.02],JA3:[869,1234,.99],
 JC0:[285,598,1],JC1:[912,599,1],JC2:[216,1228,1],JC3:[929,1260,.96],
 JI0:[300,602,.976],JI1:[912,602,.958],JI2:[266,1234,.94],JI3:[966,1234,.99],
 JR0:[325,597,.96],JR1:[964,597,1],JR2:[320,1204,1.06],JR3:[950,1244,.975],
 JJ0:[255,653,.95],JJ1:[910,575,.96],JJ2:[294,1235,.96],JJ3:[944,1230,.97],
 JW0:[286,612,.97],JW1:[969,618,.97],JW2:[335,1237,.96],JW3:[988,1233,.97],
 XA0:[203,614,.984,324,245,541,57,-37],
 XA1:[923,613,.99,882,117,575,103,184],
 XA2:[281,1251,1,543,860,820,839,-2],
 XA3:[891,1252,.99,1009,928,1246,988,12,.95],
 XC0:[214,610,.99,389,199,611,12,-39],
 XC1:[910,609,1,891,202,1243,186,-2,.72],
 XC2:[159,1167,1.025,453,1065,693,1165,13],
 XC3:[916,1190,.975,975,818,1254,846,7],
 XI0:[241,598,1.01,361,285,611,21,-42],
 XI1:[863,599,1.015,945,165,1200,9,-30],
 XI2:[219,1228,1,339,945,658,1146,31],
 XI3:[943,1227,1,1002,848,1207,644,-43],
 XR0:[298,623,1,368,262,359,6,-88],
 XR1:[892,623,1.03,942,385,1221,496,22],
 XR2:[330,1219,1,285,1209,631,1199,-2],
 XR3:[896,1235,1.01,875,987,1181,1223,36],
 XJ0:[271,636,.947,261,63,605,24,-10],
 XJ1:[891,555,.975,887,87,1226,76,-8],
 XJ2:[264,1266,.999,421,1000,612,1235,46],
 XJ3:[808,1191,1,935,1122,1241,1107,-2],
 XW0:[208,605,1,337,262,593,40,-38],
 XW1:[868,605,1,981,266,1237,45,-38],
 XW2:[302,1225,1,407,904,697,693,-34],
 XW3:[920,1228,1,975,885,1239,681,-35]
})
const drawing={
 // Outer boundaries around grouped poses. Sweep cells extend through neighboring whitespace.
 JA:[610,670,615],JI:[600,646,611],JC:[601,602,621],JJ:[615,634,675],JR:[640,670,603],JW:[602,684,626],
 XA:[560,660,635],XC:[613,616,635],XI:[627,661,620],XJ:[623,618,653],XR:[599,661,628],XW:[600,645,618]
}
function belongs(id,x,y){
 let [a,b,h]=drawing[id.substring(0,2)],n=+id[2]
 if(id.startsWith('XA')&&y<936)b=825
 if(id.startsWith('XC')&&y>1121)b=707
 if(id.startsWith('XW')&&y<876)b=711
 if(id.startsWith('JC')&&y<1135)b=581
 if(id.startsWith('JJ')&&x<186)h=689
 if(id.startsWith('JI')&&x>630)h=610
 if(id.startsWith('XI')&&y>1032)b=666
 return (y<h?0:2)+(x>=(y<h?a:b)?1:0)===n
}
function celSize(who){return who==='X'?[1248,864,496,784]:[992,704,436,666]}
function knife(id,x,y,tx,ty,ex,ey){
 let a=Math.atan2(ey-ty,ex-tx),c=Math.cos(a),s=Math.sin(a),u=c*(x-tx)+s*(y-ty),v=c*(y-ty)-s*(x-tx)
 let t=u/Math.hypot(ey-ty,ex-tx)
 if(id==='XJ0')return x>266&&y<Math.min(67-(x-260)*.14,70)
 if(id==='XJ1')return x>892&&y<97-(x-890)*.058
 if(id==='XR2')return x>289&&y>1191
 if(id==='XR3')return u>7&&v>-22&&v<42
 if(id==='XC1')return x>=896&&y>182&&y<215
 if(id==='XR1')return u>6&&v>-24&&v<17+32*t
 if(id==='XC2')return u>6&&Math.abs(v)<43
 return u>5&&Math.abs(v)<(t<.12?16:47)
}
const steel=fs.readFileSync('太刀.svg','utf8')
let hit=[]
async function register(id,src){
 let [ox,oy,z,tx,ty,ex,ey,angle,proj=1]=pose[id]
 let [width,height,cx,cy]=celSize(id[0]),im=new PNG({width,height})
 let w=src.width,h=src.height,data=src.data
 // Keep the large connected silhouettes. Dismiss isolated matte specks.
 let a=new Uint8Array(w*h),q=new Int32Array(w*h)
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
  let j=y*w+x
  if(data[4*j+3]>60&&belongs(id,x,y)&&(!tx||!knife(id,x,y,tx,ty,ex,ey)))a[j]=1
 }
 let chunks=[]
 for(let j=0;j<a.length;j++)if(a[j]===1){
  let r=0,l=1;q[0]=j;a[j]=2
  while(r<l){let u=q[r++];for(let v of [u-1,u+1,u-w,u+w])if(a[v]===1){a[v]=2;q[l++]=v}}
  if(l<420){for(let i=0;i<l;i++)a[q[i]]=0}else chunks.push(l)
 }
 let layer=Buffer.alloc(w*h*4)
 for(let j=0;j<a.length;j++)if(a[j]){
  let i=j*4;layer.writeUInt32LE(data.readUInt32LE(i),i);layer[i+3]=Math.min(255,Math.round((data[i+3]-60)*1.5))
 }
 let col=await sharp(layer,{raw:{width:w,height:h,channels:4}}).resize(Math.round(w*z),Math.round(h*z)).raw().toBuffer({resolveWithObject:true})
 let bx=cx-Math.round(ox*z),by=cy-Math.round(oy*z)
 let cut=0
 for(let y=0;y<col.info.height;y++)for(let x=0;x<col.info.width;x++){
  let j=(y*col.info.width+x)*4
  if(!col.data[j+3])continue
  if(x+bx<2||x+bx>=width-2||y+by<2||y+by>=height-2){cut++;continue}
  im.data.writeUInt32LE(col.data.readUInt32LE(j),4*((y+by)*width+x+bx))
 }
 if(cut)console.warn(id,'edge cut',cut)
 let pic=sharp(im.data,{raw:{width,height,channels:4}})
 if(tx){
  let u=(tx-ox)*z,v=(ty-oy)*z
  let sx=162*scale*proj/390,rad=angle*Math.PI/180
  let dx=390*sx*Math.cos(rad),dy=390*sx*Math.sin(rad)
  let t=steel.replace('width="430" height="90" viewBox="-20 -40 430 90"','width="'+width+'" height="'+height+'"').replace('id="blade"','id="blade" transform="translate('+(cx+u)+' '+(cy+v)+') rotate('+angle+') scale('+sx+' '+(id==='XR2'?.28:1)+')"')
  if(cx+u+dx>=width-4||cx+u+dx<4||cy+v+dy<=4||cy+v+dy>=height-4)console.warn('blade out',id)
  hit.push([id,u/scale,-v/scale,dx/scale,-dy/scale,(u+dx)/scale,-(v+dy)/scale].map(i=>typeof i==='number'?i.toFixed(2):i))
  pic=pic.composite([{input:Buffer.from(t),left:0,top:0}])
 }
 await pic.png().toFile(path.join(out,'RailCel'+id+'.png'))
}
async function main(){
 for(let name in drawing){
  let sheet=PNG.sync.read(fs.readFileSync('原画/'+name+'.png'))
  for(let i=0;i<4;i++)await register(name+i,sheet)
 }
 fs.writeFileSync('刀位.csv','cel,guardX,guardY,dX,dY,tipX,tipY\n'+hit.map(v=>v.join(',')).join('\n'))
}
if(require.main===module)main()
module.exports={pose,celSize}

