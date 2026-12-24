const fs=require('fs'),sharp=require('sharp'),path=require('path'),{pose,celSize}=require('./Exposure.cjs'),{spawn}=require('child_process')
const dir=process.argv[2],ff=process.argv[3],out='../预览/',base='../../终点站与界面/源件/Seventh.png'
const width=1600,height=900,floor=686
const cache={},motion={}
for(let line of fs.readFileSync('Timeline.txt','utf8').trim().split(/\r?\n/)){
 let [r,id,n,...ticks]=line.split(' ')
 motion[r+id]=Array.from({length:+n},(_,t)=>r+ticks.map(v=>v.split(':')).filter(p=>+p[0]<=t).at(-1)[1])
}
async function prepare(zoom){
 let top=await sharp(base).extract({left:0,top:0,width:1672,height:734}).resize(1600,610,{fit:"fill"}).png().toBuffer(),bottom=await sharp(base).extract({left:0,top:734,width:1672,height:207}).resize(1600,290,{fit:"fill"}).png().toBuffer()
 let platform=await sharp({create:{width,height,channels:3,background:"#333"}}).composite([{input:top,left:0,top:0},{input:bottom,left:0,top:610}]).png().toBuffer()
 let bg=await sharp(platform).resize(Math.round(1600*zoom),Math.round(900*zoom),{fit:'fill'}).extract({left:Math.round(800*(zoom-1)),top:Math.round(floor*(zoom-1)),width,height}).png().toBuffer()
 cache[zoom]=bg
}
async function frame(z,dist,j,x,y1=0,y2=0,front='J'){
 let layers=[],shadow='<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900">'
 for(let [id,face,up] of [[j,1,y1],[x,-1,y2]]){
  let [w,h,cx,cy]=celSize(id[0]),s=z/2.4,x0=800-face*dist*z/2
  shadow+='<ellipse cx="'+x0+'" cy="687" rx="'+(z*(92-up*.14))+'" ry="'+z*10+'" fill="#100f20" opacity=".66"/>'
  if(!cache[id+z]){
   let im=sharp(path.join(dir,'RailCel'+id+'.png')).resize(Math.round(w*s),Math.round(h*s))
   if(face<0)im=im.flop()
   cache[id+z]=await im.png().toBuffer()
  }
  layers.push({input:cache[id+z],left:Math.round(x0-s*(face<0?w-cx:cx)),top:Math.round(floor-up*z-cy*s)})
 }
 if(front==='J')layers.reverse()
 layers.unshift({input:Buffer.from(shadow+'</svg>')})
 return sharp(cache[z]).composite(layers)
}
async function review(){
 await prepare(1.88)
 for(const [name,dist,j,x,front] of [['对峙',280,'JA0','XA0','J'],['踏步重拳',122,'JA2','XC3','J'],['近身前倾',122,'JA2','XR1','J'],['极距',234,'JA2','XR1','J'],['横斩',294,'JR1','XA2','X'],['架刀',170,'JA3','XR0','J'],['近身',112,'JA0','XA0','J']]){
   let p=await frame(1.88,dist,j,x,0,0,front);await p.png().toFile(out+name+'.png')
 }
 if(!ff)return
 await prepare(1.36)
 let video=spawn(ff,['-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1600x900','-r','60','-i','-','-an','-vcodec','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',out+'双人动作.mp4'],{windowsHide:true,stdio:['pipe','ignore','inherit']})
 let last='',pixels
 async function play(count,fn){
  for(let i=0;i<count;i++){
   let args=fn(i),key=args.join()
   if(key!==last){let pic=await frame(...args);pixels=await pic.removeAlpha().raw().toBuffer();last=key}
   if(!video.stdin.write(pixels))await new Promise(resolve=>video.stdin.once('drain',resolve))
  }
 }
 function clip(r,id,t){let list=motion[r+id];return list[Math.min(list.length-1,Math.max(0,t))]}
 function J(id,t){return clip('J',id,t)}
 function X(id,t){return clip('X',id,t)}
 function stop(t,frame,n){return t<frame?t:Math.max(frame,t-n)}
 await play(72,t=>[1.88,280,J('Idle',t),X('Idle',t)])
 await play(24,t=>[1.88,280-4.1*t,J('Forward',t),X('Back',t)])
 await play(16,t=>[1.88,182,J('Light',stop(t,5,6)),t>=5?X('Hit',stop(t,5,6)-5):'XA0'])
 await play(55,i=>{let t=stop(i,12,10);return [1.88,202-Math.min(80,Math.max(0,t-3)*10)+Math.round(180*(1-.84**Math.max(0,t-12))),J('Heavy',t),t>=12?(t<15?'XC3':X('Hit',t-12)):X('Hit',4+t)]})
 await play(72,i=>{let t=stop(i,17,10);return [1.88,294+Math.round(164*(1-.84**Math.max(0,t-17))),t<17?J('Idle',t):J('Hit',t-17),X('Heavy',t),0,0,'X']})
 await play(40,i=>{let t=stop(i,7,3);return [1.88,210+Math.round(27*(1-.84**Math.max(0,t-7))),t<7?J('Back',t):J('Guard',t-7),X('Light',t),0,0,'X']})
 for(let who of ['J','X'])await play(60,i=>{
  let t=stop(i,34,7),y=Math.max(0,(t+1)*(44-t)*.5),a=t<22?'Jump':t<44?'Air':'Land',age=t<22?t:t<44?t-22:t-44
  let b=t<34?'Idle':'Hit',bt=t<34?t:t-34
  return [1.36,192,who==='J'?J(a,age):J(b,bt),who==='J'?X(b,bt):X(a,age),who==='J'?y:0,who==='X'?y:0,who]})
 for(let win of [true,false])await play(108,t=>[1.88,308,win?J('Victory',t):J('Defeat',t),win?X('Defeat',t):X('Victory',t)])
 video.stdin.end()
}
review()


