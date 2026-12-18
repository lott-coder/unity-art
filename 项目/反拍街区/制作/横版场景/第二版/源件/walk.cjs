// Sample only actual imported plates in camera coordinates.
const sharp=require('sharp'),fs=require('fs'),path=require('path'),lib=require('../../源件/layers.json').stages
for(let info of require('./details.json'))lib.push({...info,n:info.key,layers:[0,0,0,0,0,{name:info.key,ppu:108}]})
const dest=path.join(__dirname,'../预览'),shot=path.join(__dirname,'烘焙')
const one=(width,height)=>sharp({create:{width,height,channels:4,background:'#00000000'}})
function existing(file){if(file==='Steam'||file==='Beacon')return path.join(shot,file+'.png');return path.resolve(__dirname,'../../源件/烘焙',file+'.png')}
const file=(n,key)=>path.join(shot,n+'_'+key+'.png')
async function show(meta,cx,scale=.25){
 let w=Math.round(1920*scale),h=Math.round(1080*scale),width=w+200,height=h+200,seq=[]
 for(let [idx,f] of meta.frames.entries()){
 let [x,y,W,H]=f.box,src=sharp(file(meta.n,f.name)),{width:fw,height:fh}=await src.metadata(),scaleIn=f.ppu/108
 let dx=x-cx*108*(1-f.follow),dy=y
 let x1=Math.max(0,Math.floor(-dx*scaleIn)-2),y1=Math.max(0,Math.floor(-dy*scaleIn)-2),x2=Math.min(fw,Math.ceil((1920-dx)*scaleIn)+2),y2=Math.min(fh,Math.ceil((1080-dy)*scaleIn)+2)
 seq.push({input:await src.extract({left:x1,top:y1,width:x2-x1,height:y2-y1}).resize(Math.round((x2-x1)*scale/scaleIn),Math.round((y2-y1)*scale/scaleIn),{fit:'fill'}).png().toBuffer(),left:100+Math.round((dx+x1/scaleIn)*scale),top:100+Math.round((dy+y1/scaleIn)*scale)})
 if(idx===1)for(let o of meta.live){
 let r=lib.find(t=>t.n===o.key),f=r.layers[5],z=o.s*108/f.ppu,xx=o.x-cx*97.2-.5*r.w*z
 if(xx>1920||xx+r.w*z<0)continue
 let fscale=scale*z,ww=Math.round(r.w*fscale),hh=Math.round(r.h*fscale)
 if(ww>width||hh>height)continue
 seq.push({input:await sharp(existing(f.name)).extract({left:2,top:2,width:r.w,height:r.h}).resize(ww,hh,{fit:'fill'}).png().toBuffer(),left:100+Math.round(xx*scale),top:100+Math.round(o.y*scale-hh/2)})
 }
 }
 let b=await one(width,height).composite(seq).png().toBuffer()
 return sharp(b).extract({left:100,top:100,width:w,height:h}).png().toBuffer()
}
async function across(key){
 let row=require('./'+key+'.json'),rad=row.end==28,locations=rad?[0,7,14,21,28]:[0,8,16,24,32,40,48,56,64],pictures=[]
 for(let x of locations)pictures.push(await show(row,x,.25))
 let n=rad?2:3
 await one(486*n-6,276*3-6).composite(pictures.map((input,i)=>({input,left:486*(i%n),top:276*Math.floor(i/n)}))).png().toFile(path.join(dest,key+'沿途.png'))
}
if(require.main===module)(async()=>{for(let n of process.argv.slice(2))await across(n)})()
module.exports={show,one,lib}


