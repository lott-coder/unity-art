"""Preserve measured proofs, exact file lists, and the source hashes behind them."""
from pathlib import Path
from hashlib import sha256
import csv, re, shutil, sys, subprocess
from PIL import Image, ImageDraw,ImageFont,ImageOps
here=Path(__file__).resolve().parents[1]
work=here.parents[3]
r=here/'Review'
lab,game=map(Path,sys.argv[1:3])
ev=lab/'Evidence'
def h(f):return sha256(f.read_bytes()).hexdigest()
def cp(path,out):
    out.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(path,out)
    assert h(path)==h(out)
def table(path):
    with open(path,encoding='utf-8-sig') as src:return list(csv.DictReader(src))
for item in ['order.txt','new.txt','textures.csv','validation.csv','timing.csv','StageSources.csv','Sheet.jpg','chapters.csv','Chimes.ass']:
    cp(ev/item,r/item)
cp(lab/'targetExport.unitypackage',r/'王都送葬特效全库.unitypackage')
for d,folder in [(ev/'Views','Stage'),(lab/'Matched','Initial')]:
    for item in ['metrics.csv','surge.csv']:cp(d/item,r/folder/item)
    for key in ('Pursuit','Pull','Threat','Reap','Wake','Together'):
        cp(d/(key+'.png'),r/folder/(key+'.png'))
for key in ('BothBoss','TwoStars','Sail','EndSea','EndBell','Haven','Under','After','PursuitBase','StitchEnd','Impact'):
    cp(ev/'Views'/(key+'.png'),r/'Stage'/(key+'.png'))
for n in ['Slate.png','Slate.png.meta']:
    cp(lab/'Assets'/n,here/'Source/OpticalTest'/n)
data=table(r/'validation.csv')
time=table(r/'timing.csv')
assert len(data)==len(time)==29
for a,b in zip(data,time):
    assert a['name']==b['id'] and all(not int(a[k]) for k in ['clear','replaymax','endAlive','endVisible'])
    assert all(int(b[k])>0 for k in ['entry10','peak10','tail10','resumed10'])
    assert all(int(b[k])==0 for k in ['pausedMax','cleared10'])
    assert int(b['loopMin10'])!=0
print('total layers, sum caps, loops',sum(int(a['layers']) for a in data),sum(int(a['limit']) for a in data),[b['id'] for b in time if int(b['loopMin10'])>0])
for folder in ('Initial','Stage'):
    v=table(r/folder/'surge.csv')
    print(folder,max(int(b['white']) for b in v),max(int(b['above480']) for b in v),max(float(b['deltaRGBMean']) for b in v))
tex=set((ev/'new.txt').read_text('utf-8-sig').split())
print('BC7 total with mips',sum(int(b['rawBytes']) for b in table(r/'textures.csv') if b['name'] in tex))
print('staged art changed',[a['Path'] for a in table(r/'StageSources.csv') if not (game/a['Path']).exists() or h(game/a['Path'])!=a['SHA256']][:10])
material={re.search(r'guid: (\w+)',a.read_text())[1]:a.name[:-9] for a in (game/'Assets/Procession/Resources/VFX/Materials').glob('*.mat.meta')}
deps=set()
with open(r/'Links.csv','w',encoding='utf-8-sig',newline='') as f:
    out=csv.writer(f);out.writerow(['VFX','Original','New'])
    for a in data:
        text=(game/('Assets/Procession/Resources/VFX/Prefabs/'+a['name']+'.prefab')).read_text()
        use={material[g] for g in re.findall('guid: (\\w+)',text) if g in material}
        assert use,a['name']
        deps|=use-tex
        out.writerow([a['name'],' '.join(sorted(use-tex)),' '.join(sorted(use&tex))])
print('original materials',sorted(deps))
logs=[]
for name in ('syncOriginal.log','approved.log','targetExport.log'):
    log=lab/name;logs.append(str(log)+' SHA256 '+h(log))
    for i,t in enumerate(log.read_text('utf-8-sig',errors='replace').splitlines(),1):
        if t.startswith(('PassFX','Exiting batchmode successfully','Successfully changed project path to','    Renderer:','    Version:  Direct3D')):logs.append(str(i)+' '+t)
(r/'Unity.txt').write_text('\n'.join(logs),encoding='utf8')
refs=[]
def ref(f,pattern):
    lines=','.join(str(i) for i,s in enumerate(f.read_text('utf-8-sig').splitlines(),1) if re.search(pattern,s)) if pattern else 'Image'
    assert lines,f
    refs.append((str(f),lines,h(f)))
for n,k in [('Resonance',r'VFX/Prefabs|Flash\(|held\.transform|case Cue\.(Halo|Reap|Stitch|Repulse|Needle)|knife\.position|needleFx|Oath|Riverbed|Surge|StopEmittingAndClear|\.Play\(true'),('ParishGame',r'gaze=|fieldOfView=|eye=|float desired|Vector3 pivot'),('Combat',r'\.175f|needle\*|Cue\.Reap|AlternateStrike'),('Knight',r'DaggerLight|\.Alt|ArtId==22'),('Giant','Omen|save.fallen')]:
    ref(game/('Assets/Procession/Runtime/'+n+'.cs'),k)
for n,k in [('墓河与日棺/接入.md','水线|水口|Tide|Refuge|石台|退水|Wake'),('墓河与日棺/Review/Procession.png',None),('墓河与日棺/Source/ark.py','funeral_barge|186|155.61'),('墓河与日棺/Source/weir.py','Wake|Tide|Herald'),('角色与动作/王陵/接入.md','Oath|Knight|Ferryman'),('角色与动作/接入.md','Odo|Hero|Knight|SampleAnimation'),('声音/续篇/接入.md','Oath|落足|12.3|Sluice|借步'),('悬钟教区特效/制作与验证.md','筛选|原件|验证'),('悬钟教区特效/Source/Chimes.cs','static.*(Layer|Sustain|Borrow|Start|Prep|Mats|Inward)')]:
    ref(here.parent/n,k)
ref(work/'knowledge/王都送葬/蒙皮与接地.md','同一帧|预览实例')
with open(r/'References.csv','w',newline='',encoding='utf-8-sig') as f:
    out=csv.writer(f);out.writerow(['path','lines','SHA256']);out.writerows(refs)
def compose(name,heading,details,files,cols=2,width=696,crop=False,gray=False):
    ht=width*9//16
    dest=Image.new('RGB',(cols*(width+8)+24,82+((len(files)+cols-1)//cols)*(ht+46)+12),'#101418')
    pen=ImageDraw.Draw(dest)
    def ink(x,y,txt,size=18,c='#e5d6b3',bold=False,anchor='la'):
        pen.text((x,y),txt,font=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',size),fill=c,anchor=anchor)
    ink(18,14,heading,25,bold=True);ink(18,49,details,15,'#b1bdc8')
    for i,(stem,title) in enumerate(files):
        img=Image.open((lab/'Matched' if stem.startswith('-') else ev/'Views')/(stem.strip('-')+'.png')).convert('RGB')
        if crop:img=img.crop((335,310,1615,1030))
        if gray:img=ImageOps.grayscale(img)
        x=16+(width+8)*(i%cols);y=82+(ht+46)*(i//cols)
        dest.paste(img.resize((width,ht),Image.Resampling.LANCZOS),(x,y));ink(x+6,y+ht+7,title)
    dest.save(r/(name+'.jpg'),quality=95,subsampling=0)
compose('River','墓河    /    高台和低滩','正式环境光照与水面    ·    追击画面由奥铎代测遮挡    ·    Unity 1920 × 1080 缩放',[
 ('Haven','稳固石台   ·   银弧随地纹呼吸'),('Free','浅滩预兆   ·   两侧水流向内收'),('Pull','落足前 0.29 秒   ·   锁定镜头'),('Pursuit','落足后 0.11 秒   ·   低浪让出上身'),
 ('Under','开闸前   ·   水下的铜环与碎光'),('After','退水后   ·   移除碎光，露出石路')])
compose('Oath','无昼    /    稳身、借力和强化重砸','奥铎代测轮廓与遮挡    ·    仅比较特效    ·    1920 × 1080 同区域裁切',[
 ('Prepare','准备稳身   ·   足边冷铁双弧'),('Refused','未借到   ·   碎片向外散去'),('BothBoss','同拍成功   ·   上举金拱与下落三钉'),('Stored','持有   ·   手边小拱与外肩短钉'),('Plain','普通出招   ·   仅保留玩家持有'),('Threat','强化蓄势   ·   三钉张开交叉'),('Impact','强化落地   ·   向前分开的裂击'),('TwoStars','双星   ·   蓝白暗心与绛色菱眼')],width=596,crop=True)
compose('Value','明度复看    /    隐去色相后检查方向和轮廓','奥铎代测    ·    同一区域裁切及灰度转换',[(s,a) for s,a in zip('Prepare Refused BothBoss Stored Threat Impact TwoStars StitchEnd'.split(),'稳身 失手 双方借到 双方保留 强化起手 强化砸地 两星同屏 缝影末刺'.split())],width=530,crop=True,gray=True)
compose('Arts','战技    /    贴身时的动作空间','骑士旧片段与奥铎代测    ·    仅比较特效    ·    1920 × 1080 同区域裁切',[('Sweep','截丧   ·   腰间横弧'),('Repulse','还光   ·   扩散的钟口'),('Stitch','缝影   ·   单刺细线'),('StitchEnd','缝影   ·   末刺交叉')],width=671,crop=True)
compose('Wake','日棺    /    两种归处','留城悬尘与回钟    ·    送海采用环境的远船终态    ·    Unity 1920 × 1080 缩放',[('Still','留钟   ·   悬尘缓落'),('Silent','12.30 秒   ·   静场'),('EndBell','留城钟回响   ·   钟口和金轮'),('EndSea','送钟黑海   ·   同一机位'),('Depart','海面   ·   入水低浪'),('Sail','远船   ·   船尾银沫和金线')])
compose('AB','同机位对照    /    左为初版，右为交付版','同一正式环境、人物版本、时点与固定种子    ·    奥铎代测    ·    各图只改变独立特效',[(k+j,t) for j,aa in [('Pull',['横向三排近似浪峰','两侧先向内收']),('Pursuit',['0.11 秒   ·   前景近白','0.11 秒   ·   压低浪峰，错开发射']),('Threat',['直钉与持有轮廓过近','张开汇聚，末段亮起竖刃']),('Reap',['双弧叠加过亮','保留冷暖两面，收小高光']),('Wake',['宽端贴船尾','窄端贴船，泡沫向后散开'])] for k,t in zip(['-',''],aa)],width=540)
