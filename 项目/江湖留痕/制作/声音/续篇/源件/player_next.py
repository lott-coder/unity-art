"""Reuse first chapter's offline layout with a separate library and local links."""
from return_home import *
import json,re,hashlib
P=HERE/'试听'
groups={
'随行试听':'山河答灯 两地与终章 渡歌相认 渡歌问答 破势与直冲 六种动作 同灯两归 两个结尾 配乐前后 渡歌清晰度 八处接缝 循环首尾',
'雁回岭 · 山风递信':'RidgeMusic 过山驿 RidgeDay 晴岭 RidgeNight 夜风 Paper 展信 ReturnBell 回山铃',
'听潮埠 · 唱给谁听':'PortMusic 台前一折 PortDay 浮台 PortNight 船间 SongCall 前句 SongReply 接唱 SongTogether 戏班应和 SongEcho 远处回应',
'栖灯渡 · 江上万家灯':'FestivalMusic 万灯曲 Festival 灯会 EndLanterns 江上答灯 EndLetters 驿站家书',
'交锋与身法':'Spear 长枪入阵 Dagger 匕首回身 WindStep 借风越隙 WaterStep 掠水过滩 BossCharge 封七蓄势 BossRush 直冲 Exit 敌人退场'}
items=[]
for j,(group,s) in enumerate(groups.items()):
    v=s.split()
    for key,label in zip(v[::2],v[1::2]):
        f=(lib if j else P)/(key+'.wav')
        z,sr=sf.read(f,dtype='float32')
        peaks=np.array([np.max(abs(a)) for a in np.array_split(z,142)])
        items.append([group,key,label,os.path.relpath(f,P).replace(chr(92),'/'),round(len(z)/sr,3),key in loops,list(map(int,100*sqrt(peaks/peaks.max())))])
assert len(items)==29 and {v[1] for v in items[6:]}==set(keys)
tmpl=(HERE.parent/'试听/隔水听灯.html').read_text('utf8')
html=re.sub('const data=.*?,el=s=>',lambda m:'const data='+json.dumps(items,ensure_ascii=False)+',el=s=>',tmpl)
html=html.replace('隔水听灯','山河答灯').replace('栖灯渡　·　原声','两地与终章　·　原声').replace('游戏原音 37','本次新增原音 23').replace('i<4?', 'i<6?')
(P/'山河答灯.html').write_text(html,encoding='utf8')
for item in items:assert (P/item[3]).is_file()
print('library',len(items))

