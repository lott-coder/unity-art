const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),assert=require('node:assert/strict'),{pathToFileURL}=require('url')
;(async()=>{
 let b=await chromium.launch({headless:true,executablePath:process.env.BBROWSER})
 try{
  const p=await b.newPage({viewport:{width:1440,height:880}}),log=[],errors=[]
  p.on('requestfailed',r=>errors.push(r.url()));p.on('pageerror',r=>errors.push(r.message))
  await p.goto(pathToFileURL(path.resolve('../双场演播.html')).href)
  await p.waitForFunction(()=>ready,null,{timeout:10000})
  for(let [j,len] of [36,42,48,36,42,48].entries()){
   await p.locator('nav button').nth(j).click()
   await p.waitForFunction(()=>t>.05)
   await p.locator('#play').click()
   assert.equal(await p.locator('input').getAttribute('max'),String(len))
   for(let k of [2,1,0]){
    await p.locator('div button').nth(k).click()
    let b=await p.locator('canvas').boundingBox()
    assert.ok(Math.abs(b.width/b.height-[16/9,21/9,4/3][k])<.004)
   }
   await p.locator('input').focus()
   await p.keyboard.press('Home')
   let pose=()=>p.locator('canvas').screenshot()
   const a=await pose()
   await p.keyboard.press('End')
   assert.equal(await p.locator('input').inputValue(),String(len))
   const z=await pose()
   assert.ok(!a.equals(z));assert.ok(z.equals(await pose()))
   await p.keyboard.press('Home');assert.ok(a.equals(await pose()))
   await p.keyboard.press('Space')
   await p.waitForFunction(()=>t>.18)
   await p.keyboard.press('Space')
   assert.ok(!a.equals(await pose()))
   await p.locator('#reset').click()
   await p.waitForFunction(k=>t*60>k,len)
   const hold=await pose();await p.waitForTimeout(330);assert.ok(!hold.equals(await pose()))
   log.push(j+' | '+len+' ticks | all aspects, paused, Home-End-Home, Space, replay, ambient after end OK')
   if(j===1)await p.screenshot({path:'../预览/网页走查.jpg',quality:90})
  }
  await p.setViewportSize({width:390,height:844});assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  assert.deepEqual(errors,[]);log.push('390 px no overflow. No page errors.')
  console.log(log);fs.writeFileSync('../预览/浏览器测试.txt',log.join('\n')+'\n')
 }finally{await b.close()}
})()

