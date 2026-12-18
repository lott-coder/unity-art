const {chromium}=require('playwright'),{pathToFileURL}=require('url'),path=require('path'),fs=require('fs')
;(async()=>{
 let browser=await chromium.launch({headless:true,executablePath:process.env.BBROWSER}),report=[]
 try{
 let p=await browser.newPage({viewport:{width:1440,height:945}})
 p.on('pageerror',e=>report.push('ERROR '+e.message))
 await p.goto(pathToFileURL(path.resolve('../全城走查.html')).href)
 for(let j=0;j<9;j++){
 await p.locator('nav button').nth(j).click()
 await p.waitForFunction(j=>document.querySelectorAll('nav button')[j].getAttribute('aria-pressed')==='true',j,{timeout:6000})
 for(let z of [1,2,0]){
 await p.locator('#size button').nth(z).click()
 for(let i of [0,1,2]){
 await p.locator('#spots button').nth(i).click()
 await p.waitForFunction(x=>+document.querySelector('#seek').value===x,i*32)
 }
 }
 let end=+(await p.locator('#seek').inputValue())
 await p.keyboard.down('a');await p.waitForTimeout(200);await p.keyboard.up('a')
 let x=+(await p.locator('#seek').inputValue())
 if(!(x<end))throw Error("Reverse failed")
 report.push(j+' ratio 21:9 4:3 16:9 | click stops, then A '+end+' > '+x)
 if(j===6){await p.locator('#spots button').nth(1).click();await p.screenshot({path:'../预览/汇流走查.jpg',quality:88})}
 }
 await p.locator('#spots button').nth(2).click()
 for(let i of [7,8,7,8]){
   await p.locator('nav button').nth(i).click()
   await p.waitForFunction(j=>document.querySelectorAll('nav button')[j].getAttribute('aria-pressed')==='true',i)
   if(+(await p.locator('#seek').inputValue())!==64)throw Error('moved on change')
 }
 await p.locator('#motion').uncheck()
 let r=await p.locator('canvas').boundingBox()
 await p.mouse.move(r.x+120,r.y+226);await p.mouse.down();await p.mouse.move(r.x+480,r.y+226,{steps:7});await p.mouse.up()
 await p.waitForFunction(()=>+document.querySelector('#seek').value<61)
 report.push('Summit / on-air return at X=64 passed. Drag left, pause passed.')
 if(report.some(x=>x.startsWith('ERROR')))throw Error(report)
 console.log(report);fs.writeFileSync('../预览/浏览器测试.txt',report.join('\n'))
 }finally{await browser.close()}
})()
