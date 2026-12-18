"""Review-only edits of frames captured from BattleRound.Tick and CastView.Draw."""
from pathlib import Path
import sys,subprocess,csv,hashlib,shutil,json,io
from PIL import Image,ImageFont,ImageDraw
import imageio_ffmpeg as ff
from collections import defaultdict
src=Path(__file__).parent
t=Path(sys.argv[1]);dst=Path(sys.argv[2]);camera=t/'Native'
def digest(file):return hashlib.sha256(file.read_bytes()).hexdigest().upper()
def take(name):return list(csv.DictReader(name.open(encoding='utf-8-sig'),delimiter='\t'))
data=defaultdict(list)
for row in take(camera/'drive.tsv'):
    assert int(row['tick'])==len(data[row['test']])
    assert row['sprite'].startswith(row['role']+'_Master_')
    data[row['test']].append(row)
labels={'Ink':'喷漆手','Axle':'滚轴客','Baffle':'贝斯盾','Kite':'风筝客','Lyra':'鲸弦','Volt':'霆翼'}
names={'InkJet':'横喷','AxleSlide':'飞铲','BafflePulse':'箱震','KiteDrop':'坠剪','LyraString':'拨潮','LyraWell':'涡心','LyraBreach':'鲸跃','VoltDive':'掠空','VoltRod':'接地','VoltWings':'翼幕'}
places={'Alley':'涂鸦后巷','Platform':'深夜站台','Market':'盐风市集','Ridge':'风机山道','TideHall':'潮鸣水剧场','StormDeck':'引雷云台'}
phases={'Free':'移动','Windup':'预告','Active':'出手','Feint':'留拍','Recovery':'收势','Hurt':'受力','Out':'落败','Down':'倒地'}
react={'Armored':'承力','Break':'破势','Broken':'失衡','Flung':'击飞','Collision':'碰壁','Fall':'下落','Launch':'挑起','Crash':'撞击','Scoop':'挑起','Rebound':'弹地'}
def report():
    margins={x['sprite']:(float(x['leftPx']),float(x['rightPx'])) for x in take(dst/'画幅.tsv')}
    manifest=json.loads((src/'master_manifest.json').read_text(encoding='utf8'))
    tracks={c['name']:{r['sprite']for r in c['keys']}for c in manifest['clips']}
    lines=['test\tframes\tminimumMargin\tframe\tfirstHP\tlastHP\tplayerStart\tplayerEnd\tkeyChanges\tcues\tresult']
    checked={}
    for name,rows in data.items():
        old='';changes=[];events=[];low=1e4
        for r in rows:
            k=r['key'];tm=r['tick'];file=camera/r['shot']
            assert r['sprite']in tracks[r['role']+'_'+k],(name,k,tm,r['sprite'])
            if r['shot']not in checked:checked[r['shot']]=digest(file)
            if k!=old:changes.append(tm+' '+k)
            old=k
            if r['event']:events.append(tm+' '+r['event'])
            left,right=margins[r['sprite']]
            if r['face']=='-1':left,right=right,left
            x=640+72*float(r['x']);m=min(x-left,1280-x-right)
            if m<low:low=m;when=tm
        s=rows[0];e=rows[-1]
        lines.append('\t'.join([name,str(len(rows)),str(round(low,3)),when,s['hp'],e['hp'],s['herohp'],e['herohp'],' / '.join(changes),' / '.join(events),e['result']]))
    (dst/'战斗读帧.tsv').write_text('\n'.join(lines)+'\n',encoding='utf8')
    (dst/'相机帧SHA256.txt').write_text(''.join(h+'  '+f+'\n'for f,h in sorted(checked.items())),encoding='utf8')
    shutil.copyfile(camera/'drive.tsv',dst/'drive.tsv')
    print('samples',sum(len(rows)for rows in data.values()),'cases',len(data),'files',len(checked))
    print('keys',len(set((r['role'],r['key']) for rows in data.values() for r in rows)))
    for row in lines[1:]:
        x=row.split('\t')
        if x[0].startswith(('Volt','Lyra','Ink')):print(x[0],x[2],x[7],x[8][:140])
def font(n):return ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',n)
f24=font(24);f19=font(19);f15=font(15)
def encode(title,sequence):
    lines=['frame\tcase\ttick\tkey\tsprite\tshot']
    out=dst/(title+'.mp4')
    movie=subprocess.Popen([ff.get_ffmpeg_exe(),'-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(out)],stdin=subprocess.PIPE)
    samples=dst/'相机取样';samples.mkdir(exist_ok=True)
    for case,head,start,end in sequence:
        takeRows=data[case][start:end]
        assert takeRows and takeRows[0]['test']==case
        last='';oldkey=''
        for j,r in enumerate(takeRows):
            if last!=r['shot']:
                with Image.open(camera/r['shot'])as frame:pic=frame.convert('RGB')
                last=r['shot']
            shot=pic.copy();draw=ImageDraw.Draw(shot)
            phase=r['phase'];act=r['key'];role=r['role']
            state=react.get(act,phases.get(phase,phase))
            if act.endswith('Armor'):state+='承力'
            name=names.get(r['threat'],'')
            if r['second']=='True' and phase=='Windup':state='二拍预告'
            if oldkey!=act and (phase in ('Windup','Active','Feint','Out','Recovery') or act in react):
                shutil.copyfile(camera/r['shot'],samples/(case+'_'+r['tick']+'.jpg'))
            oldkey=act
            accent='#fec752' if phase=='Windup' else '#ff6350' if phase=='Active' else '#8be4d8'
            draw.rectangle((0,0,1279,56),fill='#171324');draw.rectangle((0,54,round(1280*(j+1)/len(takeRows)),56),fill=accent)
            draw.text((32,26),labels[role]+'   /   '+head,font=f24,fill='#fff3dd',anchor='lm')
            draw.text((630,26),places[r['stage']],font=f19,fill='#c6b4d1',anchor='mm')
            draw.text((1248,26),(name+'   '+state+'    '+r['tick'].zfill(3)+' F').strip(),font=f24,fill=accent,anchor='rm')
            draw.rectangle((0,686,1279,719),fill='#171324')
            draw.text((32,703),'BACKBEAT    /    母带进阶      ·      战斗驱动回放      60 Hz',font=f15,fill='#e8c399',anchor='lm')
            draw.text((1248,703),act+'      /      纯角色动作，场效关闭',font=f15,fill='#ddd6ea',anchor='rm')
            movie.stdin.write(shot.tobytes())
            lines.append('\t'.join([str(len(lines)-1),case,r['tick'],act,r['sprite'],r['shot']]))
    movie.stdin.close();assert not movie.wait()
    (dst/(title+'.tsv')).write_text('\n'.join(lines),encoding='utf8')
    count,duration=ff.count_frames_and_secs(str(out));print(title,count,duration,flush=True);assert count==len(lines)-1
if __name__=='__main__':report()
def cut():
    acting=[]
    for k,s in [('Ink','横喷'),('Axle','飞铲'),('Baffle','箱震'),('Kite','坠剪')]:
        acting.extend([(k+'Cast',s+'命中',0,None),(k+'Evade',s+'避开',0,None)])
    for k,s1,s2,s3,pair in [('Lyra','拨潮','涡心','鲸跃','涡心接鲸跃'),('Volt','掠空','接地','翼幕','翼幕接掠空')]:
        acting.extend([(k+'Open','首招命中',40,None),(k+'One',s1+'避开',0,None),(k+'Two',s2+'避开',0,None),(k+'Three',s3+'避开',0,None),(k+'Double','半血 · '+pair,0,None)])
    encode('母带交手',acting)
    reactions=[]
    for k in labels:
        if k in ('Lyra','Volt'):
            reactions.extend([(k+'Guard','承力后出招',0,103),(k+'Live','出手时受力',28,106),(k+'Cancel','打断追拍',40,186)])
        reactions.extend([(k+'Catch','两拳挑起',0,121),(k+('MioWall'if k in ('Baffle','Axle','Volt')else 'Wall'),'击飞碰壁',0,99),(k+'KO','落败',0,53)])
    encode('破势与追击',reactions)
if __name__=='__main__' and 'cut' in sys.argv:cut()
