"""Keep selected clean frames and measurements from this revision, never the Unity project."""
from hashlib import sha256
from pathlib import Path
import shutil,csv,re,sys
from PIL import Image,ImageDraw,ImageFont
import numpy as np
lab=Path(sys.argv[1]); game=Path(sys.argv[2]);here=Path(__file__).resolve().parents[1];r=here/'Review';ev=lab/'Evidence'
def cp(source,dest):
    dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest)
def hash(f):return sha256(f.read_bytes()).hexdigest()
for name in ('angles.csv','textures.csv','validation.csv','chapters.csv','order.txt','StageSources.csv','Sheet.jpg','Scale.jpg','Ignite-AB.png'):
    cp(ev/name,r/name)
for name in ('Combat.jpg','Surface.jpg','Bridge.jpg','duel.csv','Duel.png','Base.png','Parry.png','Loaded.png','T498.png','T589.png'):
    cp(ev/'Parish'/name,r/'Parish'/name)
cp(lab/'Original/angles.csv',r/'Trials/Before.csv')
cp(lab/'arc.csv',r/'Trials/ArcOnly.csv')
cp(lab/'Original/Sheet.jpg',r/'Trials/First.jpg')
cp(lab/'finalExport.unitypackage',r/'悬钟教区特效.unitypackage')
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',20)
im=Image.new('RGB',(1440,529),'#13171c')
for i,(file,title) in enumerate([(lab/'ParishFirst/Loaded.png','石缝初版    /    软粒子淡化系数 2.6'),(ev/'Parish/Loaded.png','修正    /    保持深度测试，淡化系数 28')]):
    im.paste(Image.open(file).crop((605,607,1315,1080)),(5+720*i,48));ImageDraw.Draw(im).text((14+i*720,11),title,font=font,fill='#efd9ad')
im.save(r/'Trials/SoftDepth.png')
report=[]
for file in ('verify.log','movie.log','targetExport.log','finalExport.log'):
    f=lab/file
    report.append(f'{f}  SHA256 {hash(f)}')
    data=f.read_text('utf-8-sig',errors='replace').splitlines()
    for i,l in enumerate(data,1):
        if l.startswith(('PassFX','Exiting batchmode successfully','Successfully changed project path to','    Renderer:','    Version:  Direct3D')):
            report.append(f'{i}  {l}')
    for e in ('mat','prefab','png'):
        lines=[(i,m[1]) for i,l in enumerate(data,1) if (m:=re.search(r'Start importing (Assets/Procession/Resources/VFX/[^ ]+\.'+e+') ',l))]
        if lines:report.append(f'{lines[0][0]}–{lines[-1][0]}   {len(set(x[1] for x in lines))} distinct .{e}')
    report.append('')
(r/'Unity.txt').write_text('\n'.join(report),encoding='utf-8')
filelist=[]
src=game/'Assets/Procession/Runtime'
for name,pat in [('Resonance','VFX/Prefabs|Flash\\(|star\\.transform|held\\.transform|SetActive\\(false|StopEmittingAndClear|\\.Play\\(true'),('Combat','Emit\\(Cue|borrowed|h.Start\\(m,Gear|Impact\\(Cue\\.(Glance|Kill|Block|Interrupt)|Emit\\(cue,'),('Giant','Omen|Emit\\(Cue|Sheltered'),('Campaign','Emit\\(Cue|public float Fall|elapsed>5.9f|enum Cue'),('Parish','Hinge|Sheltered|Arches|Flames|Shackle'),('ParishGame','pivot=|desired=|fieldOfView|Game.Effect|gaze=|eye=Vector')]:
    f=src/(name+'.cs')
    lines=[n for n,l in enumerate(f.read_text('utf-8-sig').splitlines(),1) if re.search(pat,l)]
    filelist.append((f,','.join(map(str,lines))))
desk=here.parents[3]
for name,where in [('项目/王都送葬/制作/悬钟教区/Review/Parish_Concept.png','整体配色、裂钟、负重日轮'),('项目/王都送葬/制作/悬钟教区/接入.md','环境根、铰点、光照和雾'),('项目/王都送葬/制作/角色与动作/接入.md','骑士与奥铎动画'),('项目/王都送葬/制作/声音/接入.md','预兆与城倾时基'),('项目/独立练习/星汐/Source/Study.cs','47-85,136-157'),('项目/独立练习/星汐/Source/Dust.shader','1-29'),('knowledge/逆晓列车/特效复盘.md','接触时序与弹反遮挡'),('项目/王都送葬/制作/悬钟教区/Review/Integrated/03-omen.png','他岗留存的走廊机位')]:
    f=desk/name
    if f.exists():filelist.append((f,where))
with open(r/'References.csv','w',encoding='utf-8-sig',newline='') as h:
    c=csv.writer(h);c.writerow(['path','lines or content','SHA256'])
    for f,where in filelist:c.writerow([str(f),where,hash(f)])
for row in csv.DictReader(open(ev/'validation.csv',encoding='utf-8-sig')):
    assert all(int(row[k])==0 for k in ('replaymax','clear','endAlive','endVisible')),row['name']
    assert int(row['pixels10'])>0,row['name']
for key in ('Before','ArcOnly','Final'):
    c=r/'Trials'/(key+'.csv') if key!='Final' else r/'angles.csv'
    l=list(csv.DictReader(open(c,encoding='utf-8-sig')))
    print(key,max(int(row['white']) for row in l if row['sample'].startswith('Active')))
print('stage changed:',[l['Path'] for l in csv.DictReader(open(ev/'StageSources.csv',encoding='utf-8-sig')) if not (game/l['Path']).is_file() or hash(game/l['Path'])!=l['SHA256']][:6])

