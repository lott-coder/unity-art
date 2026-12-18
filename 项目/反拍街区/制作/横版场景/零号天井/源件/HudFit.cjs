// Offline legibility proof only. HUD state and combat poses are independent fixtures.
const fs=require('node:fs'),sharp=require('sharp'),crypto=require('node:crypto'),path=require('node:path')
const hud=path.resolve(__dirname,'../../../界面/预览/零号天井'),p=path.resolve(__dirname,'../预览')
const cards=[['RingActive','第一体-静默','01   静默   /   低环起跳'],['Shift','切换-绝响展开','02   转形   /   环体崩开'],['Gap','第二体-独立满槽','03   绝响   /   连招间隙'],['CrashActive','第二体-独立满槽','04   绝响   /   崩拍起跳']]
const hash=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex')
;(async()=>{
 const pieces=[],logs=['场景与角色使用独立 Unity 定帧。HUD 按状态取界面岗样张并抠去单色背景。仅比较取景与遮挡。','界面数值和转形相位独立，转形 HUD 采自第 68 帧，场景合景为第 28 帧。']
 for(let [i,[shot,name,caption]] of cards.entries()){
  const from=path.join(hud,name+'.jpg'),base=path.join(p,'合景',shot+'.png')
  const {data,info}=await sharp(from).ensureAlpha().raw().toBuffer({resolveWithObject:true})
  const ref=(360*1280+640)*4
  if(info.width!==1280||info.height!==720)throw Error(name)
  for(let k=0;k<data.length;k+=4){
   let diff=Math.max(...[0,1,2].map(j=>Math.abs(data[k+j]-data[ref+j])))
   data[k+3]=Math.min(255,Math.max(0,Math.round((diff-4)*24)))
  }
  const a=await sharp(base).resize(1280,720).composite([{input:data,raw:info}]).png().toBuffer()
  const left=728*(i%2),top=Math.floor(i/2)*458
  pieces.push({input:await sharp(a).resize(720).png().toBuffer(),left,top:top+45})
  const note='<svg width="720" height="45" xmlns="http://www.w3.org/2000/svg"><text x="12" y="30" fill="#e8e4ff" font-family="Microsoft YaHei" font-size="19" font-weight="bold">'+caption+'</text><text x="704" y="30" fill="#b3adcd" font-family="Microsoft YaHei" font-size="16" text-anchor="end">顶栏遮挡试排  ·  仅看占位</text></svg>'
  pieces.push({input:Buffer.from(note),left,top})
  logs.push(hash(from)+'  '+from,hash(base)+'  '+base)
 }
 await sharp({create:{width:1448,height:908,channels:3,background:'#111024'}}).composite(pieces).png().toFile(path.join(p,'顶栏遮挡.png'))
 fs.writeFileSync(path.join(p,'顶栏原件.txt'),logs.join('\n')+'\n')
})()
