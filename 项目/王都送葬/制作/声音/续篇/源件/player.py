from chapter import *
import csv
from html import escape
from urllib.parse import quote
label={
'原声与两个结局':dict(zip(SONGS,['陵门 · 灯芯','墓河 · 棺铭','持桨者 · 守闸','无昼 · 镜中骑士','无昼 · 夺步','日棺 · 誓言之后','留钟王都 · 停步','送往黑海 · 人声'])),
'水位与城内环境':dict(zip(BEDS2,['棺群底流','退水石道','主棺回廊','停步后的余响','近街人声'])),
'墓河与摆渡人':dict(zip('Coffins Wade1 Wade2 Wade3 Wade4 FordRoll Swell RiverOmen Surge HighWater OarLift OarChase OarHit FerrymanDown Sluice Ebb ChannelOpen'.split(),
['水下木棺','涉水 · 一','涉水 · 二','涉水 · 三','涉水 · 四','翻滚入水','预兆 · 水先抽走','预兆 · 链钟与水','低滩 · 浪过膝','高台 · 远浪','起桨','桨柄追击','击水','败退落水','启闸','水位回落','露出石道'])),
'无昼与活人的声音':dict(zip('OathMeet OathStar StarSnap OathBurst OathPass OathKnife OathDraw OathBrace OathBorrow OathLose OathThreat OathCrash OathFall Alive'.split(),
['守誓者现身','敌方留星','星火将爆','星火引爆','错身','出刀','换大剑','试图稳身','借力成立','失去借力','带力蓄砸','重砸落地','放下兵刃','近街 · 笑声和应答']))}
previews={'从墓河到日棺':'听完一趟旅程 · 92 秒','两种归处':'留城与送海 · 全长对照','谁借了这一步':'玩家 / 无昼 / 双方','浪中追击':'原浪 / 调整后 / 高台','十处回环':'每四秒一次换景'}
def build():
    tracks={r['key']:r for r in csv.DictReader((ROOT/'音频校验.csv').open(encoding='utf-8-sig'))}
    assert len(tracks)==44 and set(tracks)=={k for m in label.values() for k in m}
    page="""<!DOCTYPE html><html lang="zh-Hans"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>王都送葬 · 日棺前的两种归处</title><style>
*{box-sizing:border-box}body{background:#121719;color:#ede5d5;font:16px/1.65 system-ui,'Microsoft YaHei',sans-serif;max-width:1080px;margin:auto;padding:38px 5vw 90px}
header{padding:32px 0}h1,b,h2,summary{font-family:'STSong','SimSun',serif;font-weight:400}h1{font-size:clamp(32px,5.7vw,68px);letter-spacing:.12em;margin:12px 0}h2,summary{font-size:23px;margin:18px 0}small{font:12px/1.65 Cambria,serif;letter-spacing:.17em;color:#d5ae76}p{color:#b9c2c1;max-width:680px;margin:8px 0 18px}a{color:#d6b77d;text-underline-offset:5px}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(277px,100%),1fr));gap:10px;margin-bottom:20px}article{background:#202729;padding:16px;border:1px solid #30393a;min-width:0}article b{font-size:19px;display:block}article small{font-family:Consolas,monospace;letter-spacing:.03em;color:#aebdbd}audio{width:100%;height:38px;margin-top:9px;color-scheme:dark}summary{cursor:pointer;color:#dab477}details{border-top:1px solid #475352}summary span{float:right;font:17px/2 Cambria,serif}svg{display:block;width:100%;height:52px;margin:9px 0 4px}footer{margin:35px 0}header a,footer a{font-size:14px}
</style><header><small>PROCESSION　/　II　　 王都送葬　·　王陵</small><h1>日棺前的两种归处</h1>
<p>一口钟沿着城墙折回，另一口钟越过海面。先听两段结局，留意第十四秒的静场和第十九秒的呼吸。</p><a href="接入.md">查声音键</a>　<a href="Unity回读.csv">Unity 回读</a>　<a href="../悬钟教区试听.html">回到悬钟教区</a></header>"""
    def panel(k,z,folder='母版',wave=False):
        rel=folder+'/'+k+'.wav'
        p=ROOT/rel;d=sf.info(p).duration
        desc=(k if k in tracks else 'MIX')+'　%.2f s'%d+('　LOOP' if k in CYCLE else '')
        svg=''
        if wave:
            y,s=sf.read(p,always_2d=True)
            data=np.max(np.abs(y.mean(1)[:len(y)//188*188].reshape(188,-1)),axis=1)
            path=' '.join('M%d %dv%d'%(i*3,40-h,2*h) for i,h in enumerate(np.maximum(1,np.round(39*(data/data.max())**.65).astype(int))))
            svg=f'<svg aria-hidden="true" viewBox="0 0 564 80" preserveAspectRatio="none"><path d="{path}" stroke="#c8ad80" stroke-width="2"/></svg>'
        return f'<article><b>{escape(z)}</b><small>{desc}</small>{svg}<audio controls preload="none" aria-label="{escape(z)}" src="{rel}"></audio></article>'
    page+='<section>'+''.join(panel(k,label['原声与两个结局'][k],wave=True) for k in SONGS[-2:])+'</section><h2>沿途与战斗</h2>'
    page+='<p>整段路线在 21.11 秒进入水战，57 秒双方准备借步，74 秒起依次节选结局。单独听三次借步时，第一段是玩家，第二段是无昼，第三段二人同时成功。</p><section>'
    page+=''.join(panel(k,z,'试听') for k,z in previews.items())+'</section>'
    for title,group in label.items():
        shown=[(k,z) for k,z in group.items() if k not in SONGS[-2:]]
        page+='<details'+(' open' if title.startswith('原声') else '')+'><summary>'+('其余六首原声' if title.startswith('原声') else title)+f'<span>{len(shown):02}</span></summary><section>'
        page+=''.join(panel(k,z) for k,z in shown)+'</section></details>'
    page+='<footer><p>48 kHz · 44 条续篇录音与 5 组离线样带。活人的声音为原创无词合成。试听使用原始 WAV，游戏中的相对电平见接入表。</p><a href="README.md">制作与核验</a>　<a href="音频校验.csv">逐曲数据</a></footer></html>'
    (ROOT/'王陵试听.html').write_text(page,encoding='utf8')
if __name__=='__main__':build()
