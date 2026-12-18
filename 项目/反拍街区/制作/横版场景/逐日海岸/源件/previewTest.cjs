const {chromium}=require('playwright'),{pathToFileURL}=require('url'),path=require('path'),fs=require('fs')
;(async()=>{
 let browser=await chromium.launch({headless:true,executablePath:process.env.BBROWSER}),report=[]
 try{
 let p=await browser.newPage({viewport:{width:1440,height:945}})
 p.on('pageerror',e=>report.push('ERROR '+e.message))
 await p.goto(pathToFileURL(path.resolve('../海岸走查.html')).href)
 for(let j=0;j<8;j++){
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

if(j===6){await p.locator('#spots button').nth(1).click();await p.screenshot({path:'../预览/走查.jpg',quality:90})}
 }
 await p.locator('#spots button').nth(2).click()
 let c=await p.locator('canvas').boundingBox()
 await p.mouse.move(c.x+90,c.y+241);await p.mouse.down();await p.mouse.move(c.x+440,c.y+241,{steps:7});await p.mouse.up()
 await p.waitForFunction(()=>+document.querySelector('#seek').value<62)
 for(let i of [8,9,8,9]){
  await p.locator('nav button').nth(i).click();await p.waitForFunction(i=>index===i,i)
  for(let k of [2,1,0])await p.locator('#size button').nth(k).click()
  if(i===9){
   await p.locator('#motion').uncheck();await p.locator('#seek').focus()
   await p.keyboard.press('Home');await p.waitForFunction(()=>shot===0)
   const dark=await p.locator('canvas').screenshot()
   await p.keyboard.press('End');await p.waitForFunction(()=>shot===96)
   if((await p.locator('canvas').screenshot()).equals(dark))throw Error('no daylight')
   await p.locator('#again').click();await p.waitForFunction(()=>shot<60)
   if(await p.evaluate(()=>camera!==0))throw Error('drift')
  }
 }
 await p.setViewportSize({width:390,height:840})
 if(await p.evaluate(()=>document.documentElement.scrollWidth>390))throw Error('overflow')
 report.push('Drag, Corona / CoronaLive, 96 frames, pause, replay and 390px tested')
 if(report.some(x=>x.startsWith('ERROR')))throw Error(report)
 console.log(report);fs.writeFileSync('../预览/浏览器测试.txt',report.join('\n'))
 }finally{await browser.close()}
})()
