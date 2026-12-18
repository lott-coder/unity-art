const {chromium}=require('playwright'),{pathToFileURL}=require('url'),path=require('path'),fs=require('fs'),assert=require('node:assert/strict')
;(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.BBROWSER})
 const report=[],errors=[]
 try{
 const page=await browser.newPage({viewport:{width:1440,height:945}})
 page.on('pageerror',e=>errors.push(e.message));page.on('requestfailed',r=>errors.push(r.url()))
 await page.goto(pathToFileURL(path.resolve('../双台走查.html')).href)
 let last=''
 for(let k of [0,1]){
  await page.locator('nav button').nth(k).click()
  await page.waitForFunction(i=>document.body.dataset.stage===String(i),k)
  await page.locator('#reset').click()
  for(let j of [1,2,0]){
   await page.locator('#size button').nth(j).click()
   const box=await page.locator('canvas').boundingBox()
   assert.ok(Math.abs(box.width/box.height-[16/9,21/9,4/3][j])<.002)
  }
  const snap=()=>page.locator('canvas').screenshot()
  const zero=await snap();await page.waitForTimeout(230);assert.ok(zero.equals(await snap()))
  await page.keyboard.press('Space');await page.waitForTimeout(540);await page.keyboard.press('Space')
  assert.ok(!zero.equals(await snap()));await page.locator('#reset').click()
  assert.ok(zero.equals(await snap()));await page.locator('#motion').click()
  for(let i=1;i<=6+2*k;i++){
   await page.locator('#samples button').nth(i).click()
   await page.waitForFunction(()=>{let el=document.querySelector('img');return el.complete&&el.naturalWidth===1920&&!el.hidden})
   let file=await page.locator('img').getAttribute('src');assert.notEqual(file,last);last=file
  }
  await page.locator('#samples button').first().click()
  assert.ok(await page.locator('canvas').isVisible())
  if(k===1)await page.screenshot({path:'../预览/双台走查.jpg',quality:90,fullPage:true})
  report.push(['Sluice','Spire'][k]+' | 21:9, 4:3, 16:9 | pause, resume, matching reset | '+(6+2*k)+' stills loaded')
 }
 await page.keyboard.press('ArrowLeft');await page.waitForFunction(()=>document.body.dataset.stage==='0')
 await page.setViewportSize({width:390,height:850})
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 report.push('Keyboard scene return OK | 390px no horizontal overflow')
 assert.deepEqual(errors,[])
 fs.writeFileSync('../预览/浏览器测试.txt',report.join('\n')+'\n');console.log(report)
 }finally{await browser.close()}
})()
