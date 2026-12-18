// Match the same strip of world space in *different* Unity camera renders.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp')
const root=path.join(__dirname,'../预览/Unity')
const {runs}=require('./routes.json')
function strip(key,c,left,width){
 const frame=path.join(root,key+'-'+String(c).padStart(2,'0')+'.png')
 return sharp(frame).extract({left,top:550,width,height:369}).removeAlpha().raw().toBuffer()
}
async function check(){
 let out=['Unity 1920x1080. Ground intersection, y in [550,919). 108 screen pixels/world unit.',
  'scene  from..to  strip (px)  changed RGB components  max difference /255  mean absolute difference /255']
 let bad=0
 for(const run of runs){
  const step=run.end===64?16:14,dx=108*step,w=1920-dx
  for(let c=0;c<run.end;c+=step){
   const a=await strip(run.n,c,dx,w),b=await strip(run.n,c+step,0,w)
   let count=0,sum=0,max=0
   for(let p=0;p<a.length;p++){
    const d=Math.abs(a[p]-b[p])
    if(d>0)count++
    max=Math.max(d,max)
    sum+=d
   }
   out.push([run.n,c+'..'+(c+step),w+'x369',count,max,(sum/a.length).toFixed(6)].join('  '))
   if(max>2)bad++
  }
 }
 const report=out.join('\n')+'\n'
 console.log(report)
 fs.writeFileSync(path.join(root,'地面交叠.txt'),report)
 if(bad)throw Error(bad+' overlaps require visual review')
}
check().catch(err=>{console.error(err);process.exitCode=1})
