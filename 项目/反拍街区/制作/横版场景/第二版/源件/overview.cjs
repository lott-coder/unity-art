const sharp=require('sharp'),path=require('path'),fs=require('fs')
const root=path.resolve('../预览/Unity'),output=path.dirname(root)
async function proof(){
let shots=[]
for(let [i,n] of ['Street','Alley','Platform','Roof','Radio'].entries())for(let [j,x] of (i<4?['00','32','64']:['00','28','28']).entries())shots.push({input:await sharp(path.join(root,(i===4&&j===2?'OnAir':n)+'-'+x+'.png')).resize(512,288).png().toBuffer(),left:j*520,top:i*296})
await sharp({create:{width:1552,height:1472,channels:3,background:'#090716'}}).composite(shots).png().toFile(output+'/长街十五景.png')
let ref=[],log=[]
for(let [i,n] of ['Roof-32','Alley-00'].entries())for(let [j,p] of ['改前','Unity'].entries()){
 let img=sharp(path.join(output,p,n+'.png'))
 let clip=i===0?{left:558,top:67,width:638,height:442}:{left:150,top:110,width:638,height:442}
 let data=await img.extract(clip).png().toBuffer()
 ref.push({input:data,left:j*647,top:i*450})
}
await sharp({create:{width:1285,height:892,channels:3,background:'#090716'}}).composite(ref).png().toFile(output+'/修订局部.png')
}
proof()
