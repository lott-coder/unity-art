const {chromium}=require('playwright'),sharp=require('sharp'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url')
;(async()=>{
 let b=await chromium.launch({headless:true,executablePath:process.env.BBROWSER})
 try{
 let p=await b.newPage({viewport:{width:1440,height:880}})
 p.on('pageerror',e=>console.log('error',e.message));p.on('requestfailed',r=>console.log(r.url()))
 await p.goto(pathToFileURL(path.resolve('../双场演播.html')).href)
 await p.waitForFunction(()=>ready,null,{timeout:7200})
 let u=[]
 for(let [j,[k,f]] of [[0,36],[3,36],[1,42],[4,42],[2,48],[5,48]].entries()){
 await p.evaluate(([k,f])=>{play(false);mode(k);t=f/60;draw()},[k,f])
 let image=await p.locator('canvas').screenshot()
 u.push({input:await sharp(image).resize(764,430).png().toBuffer(),left:j%2*768,top:Math.floor(j/2)*434})
 }
 await sharp({create:{width:1532,height:1298,channels:3,background:'#060617'}}).composite(u).png().toFile('../预览/'+(process.argv[2]||'改前/初稿')+'.png')
 }finally{await b.close()}
})()

