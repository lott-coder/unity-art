
const fs=require('fs'),sharp=require('sharp'),{details}=require('./kit.json')
;(async()=>{
 let log=[],errors=0
 for(let {key,w,h,cells,cols} of details.filter(v=>v.key.startsWith("MD_"))){
 let {data,info}=await sharp('烘焙/'+key+'.png').ensureAlpha().raw().toBuffer({resolveWithObject:true})
 let mx=0,edge=0,max=0,min=1e8
 for(let j=0;j<cells;j++){
  let ox=j%cols*(w+4),oy=Math.floor(j/cols)*(h+4),sum=0
  for(let x=0;x<w+4;x++)for(let y=0;y<h+4;y++){
   let a=data[4*((y+oy)*info.width+x+ox)+3];sum+=a
   if(x<2||x>=w+2||y<2||y>=h+2)mx=Math.max(mx,a)
   if(x<=2||x>=w+1||y<=2||y>=h+1)edge=Math.max(edge,a)
  }
  max=Math.max(max,sum);min=Math.min(min,sum)
 }
 log.push([key,cells,w,h,mx,edge,min,max].join('\t'))
 if(mx>0||edge>0||!min)errors++
 }
 console.log(log.join('\n'));fs.writeFileSync('../预览/边缘.tsv','key\tcells\tw\th\tgutter alpha\tedge alpha\tmin opacity sum\tmax opacity sum\n'+log.join('\n'))
 if(errors)process.exitCode=1
})()



