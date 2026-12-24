const sharp=require('sharp'),path=require('path'),{pose,celSize}=require('./Exposure.cjs')
const source=process.argv[2]
async function inspect(who){
 const [w,h,cx,cy]=celSize(who),k=who==='X'?.31:.356,X=Math.round(k*w),Y=Math.round(k*h)
 let layers=[]
 for(let id of Object.keys(pose).filter(k=>k[0]===who)){
  let f=path.join(source,'RailCel'+id+'.png'),n=layers.length
  layers.push({input:await sharp(f).resize(X,Y).png().toBuffer(),left:n%4*X,top:Math.floor(n/4)*Y})
 }
 let lines=Array.from({length:6},(_,i)=>'<path d="M0 '+(i*Y+cy*k)+' h'+X*4+'" stroke="#d2c6be" />').join('')
 layers.unshift({input:Buffer.from('<svg width="'+X*4+'" height="'+Y*6+'" xmlns="http://www.w3.org/2000/svg">'+lines+'</svg>')})
 await sharp({create:{width:X*4,height:Y*6,channels:3,background:'#777789'}}).composite(layers).png().toFile('../预览/'+who+'图版.png')
}
inspect('J');inspect('X')
