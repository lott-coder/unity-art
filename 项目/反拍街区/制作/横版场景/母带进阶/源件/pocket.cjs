// Standalone review print. Keeps the underlying production art editable.
const fs=require('fs'),sharp=require('sharp'),{plates,details}=require('./kit.json')
const encode=buf=>'data:image/png;base64,'+buf.toString('base64')
async function go(){
 let src=fs.readFileSync('../双场演播.html','utf8')
 let images={}
 for(let p of plates)images[p.id]=encode(fs.readFileSync('烘焙/MD_'+p.id+'.png'))
 for(let d of details)images[d.key]=encode(fs.readFileSync('烘焙/'+d.key+'.png'))
 images.Wings=encode(fs.readFileSync('../../源件/烘焙/Wings.png'))
 let stills={}
 for(let f of fs.readdirSync('../预览/合景').filter(f=>f.endsWith('.png'))){
  stills[f.slice(0,-4)]='data:image/webp;base64,'+(await sharp('../预览/合景/'+f).resize(1280).webp({quality:90}).toBuffer()).toString('base64')
 }
 let extras='<article><h2>Unity 定帧 · 角色与六招</h2><p>上方切换场地，下方选择动作。使用正式角色及预警原件独立摆位，未运行战斗判定。</p><aside></aside><img id="proof" alt="实景角色与场地对照"></article>'
 src=src.replace('</main>',extras+'</main>').replace('</style>','article{border-top:1px solid #34324d;margin:24px 0 6px;padding-top:2px}aside{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0}#proof{display:block;width:100%;max-width:1280px;margin:auto}h2{font-size:18px;margin-bottom:3px}</style>')
 src=src.replace('<script src="源件/kit.js"></script>','<script>'+fs.readFileSync('kit.js','utf8')+'const Images='+JSON.stringify(images)+',Stills='+JSON.stringify(stills)+'</script>')
 .replace('el.src=path','el.src=Images[id]').replace('function mode(k)','function mode(k)').replace('desc[k];draw()','desc[k];cases(k);draw()').replace('function aspect(k)',String.raw`function cases(k){
 let boss=k<3?'Lyra':'Volt',title=k<3?['拨潮','涡心','鲸跃']:['掠空','接地','翼幕'],roles=k<3?['String','Well','Breach']:['Dive','Rod','Wings']
 let pairs=[['登场','Idle'],['半血','Frenzy'],...roles.flatMap((r,j)=>[[title[j]+'预警',r+'Windup'],[title[j]+'出手',r+'Active']]),['连招间隔','Feint'],['破势','Broken'],['倒地','Down'],['落败','Out'],['退场后','Clear']]
 let area=$('aside')
 area.replaceChildren()
 pairs.forEach(([label,id],j)=>{
  let el=document.createElement('button');el.textContent=label
  el.onclick=()=>{active('aside',j);$('#proof').alt=(k<3?'潮鸣水剧场 · ':'引雷云台 · ')+label;$('#proof').src=Stills[boss+id]}
  area.appendChild(el)
 })
 area.children[[0,1,11][k%3]].click()
}
function aspect(k)`)
 fs.writeFileSync('../逐日海岸双场.html',src)
}
go().catch(e=>{console.error(e);process.exitCode=1})
