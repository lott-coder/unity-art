const sharp=require('sharp'),fs=require('fs')
const u='../预览/'
async function grid(files,n,w,name){
 let h=w*9/16,b=[]
 for(let [j,f] of files.entries())b.push({left:j%n*(w+6),top:Math.floor(j/n)*(h+6),input:await sharp(u+f+'.png').resize(w,h).png().toBuffer()})
 await sharp({create:{width:n*(w+6)-6,height:Math.ceil(files.length/n)*(h+6)-6,channels:3,background:'#0a0918'}}).composite(b).png().toFile(u+name+'.png')
}
;(async()=>{
 const fit=a=>a.map(z=>'合景/'+z)
 const scene=a=>a.map(z=>'Unity/'+z)
 await grid(fit(['Ring','RingActive','Pillar','Return','MuteBack','MuteBackActive','MuteFront','MuteFrontActive','Crash','CrashActive']),2,528,'地面威胁')
 await grid(fit(['RingActive','MuteFront','CrashActive','Live']),2,704,'终战合景')
 await grid(scene(['ZeroCourt-30','ZeroRift-78','ZeroCourtLive-92']),1,832,'三态')
 await grid(['../../全城开麦/预览/Unity/Summit-32','../../全城开麦/预览/Unity/Summit-56',...scene(['ZeroCourt-00','ZeroCourt-30','ZeroRift-21','ZeroRift-36','ZeroRift-78','ZeroCourtLive-30','ZeroCourtLive-92'])],3,512,'从断讯廊到复播')
 let out=[]
 for(let step of [0,1]){
 const a=step?'ZeroRift-align78':'ZeroCourt-align30',b=step?'ZeroCourtLive-align0':'ZeroRift-align0'
 let pics=await Promise.all([a,b].map(s=>sharp(u+'Unity/'+s+'.png').removeAlpha().raw().toBuffer()))
 if(!pics[0].equals(pics[1]))throw Error('reset shift '+b)
 out.push(a+' == '+b)
 }
 let base
 for(let file of fs.readdirSync(u+'Unity').filter(f=>/^Zero(Court|Rift)-\d\d.png$/.test(f))){
 let buf=await sharp(u+'Unity/'+file).extract({left:0,top:550,width:1920,height:369}).removeAlpha().raw().toBuffer();if(!base)base=buf
 if(!buf.equals(base))throw Error(file+' changed the floor')
 out.push(file+' y550..918 '+require('crypto').createHash('sha256').update(buf).digest('hex'))
 }
 fs.writeFileSync(u+'走面和接缝.txt',out.join('\n')+'\n')
})()
