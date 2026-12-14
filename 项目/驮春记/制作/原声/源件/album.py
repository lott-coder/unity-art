"""Build the local listening page using the verified manifest. Nothing is published to Unity."""
from check import *
names="""Winter 01_背上有雪
Stage1 02_隔冰听水
Stage2 03_借一截风
Stage3 04_星子过湖
Battle 05_绕到花后
Boss 06_谁守着山口
BossHalf 07_鹿角第二声
Return 08_壶上白汽
Spring 09_驮春记
Ending 旧播放器兼容曲
Offer 青禾交种
Rise 满满醒来
Wake 睁眼、抖雪与站稳
Together 三人相聚
Travel 与满满远行
Stay 留在谷中
Breath 山貘的呼吸
TeaStall 茶摊
KiteShop 筝铺
Observatory 观星架
FrozenStream 冰下溪流
Wheel 水车
PassWind 垭口
TautLine 风筝线
IcePlain 冰原
StarPool 星池
Step 走跑通用
Walk1 慢行一
Walk2 慢行二
Walk3 慢行三
Run1 跑步一
Run2 跑步二
Run3 跑步三
Slash1 拂花一
Slash2 拂花二
Slash3 拂花三
Dash 短闪
Plant 暖地生长
Recall 直线回春
Ready 春种就绪
Drink 饮茶
Hurt 受伤
Windup 蓄势
Lock 锁向
Rush 扑冲
Ice 落冰
Shock 震圈
Freeze 封冻
WarnIce 落冰预警
WarnShock 向外移动
WarnFreeze 向内移动
Contact 接触
Peel 削壳
Break 破壳打断
Recoat 恢复覆壳
Phase 半血
Defeat 净化
Move 移选
Confirm 确认
Page 翻页
Back 返回
Token 拾取信物
Deliver 交还旧物
Buy 购买
Equip 换纹
Bloom 花桥
Tea 歇脚
Lose 失败
Retry 重试
Depart 出发
Bell 回镇
Win 重游获胜
Clear 春脉初归"""
head="""<!DOCTYPE html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>驮春记 · 满满醒来</title>
<style>
*{box-sizing:border-box}body{background:#f4eddb;color:#203e3a;font:16px/1.65 'Microsoft YaHei',sans-serif;margin:0}main{max-width:1010px;margin:auto;padding:34px 5% 95px}h1,h2{font-family:STSong,SimSun,serif;letter-spacing:.08em}h1{font-size:clamp(35px,6vw,63px);line-height:1.17;margin:24px 0}small{font:13px/1.6 Consolas,monospace;letter-spacing:.07em;color:#81442c}header{display:grid;grid-template-columns:4fr 5fr;align-items:center;gap:28px;padding:22px 0 32px}video{border-radius:16px;width:100%;background:#214443}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(186px,1fr));gap:1px;background:#c9c6ac;border:1px solid #c9c6ac}button{border:0;background:#faf6ec;color:inherit;padding:13px 14px;text-align:left;cursor:pointer;font:inherit}button:hover,button[aria-pressed=true]{background:#274840;color:#fff}button:hover small,button[aria-pressed=true] small{color:#ffcf99}button small{display:block;font-size:12px}footer{position:sticky;top:0;background:#274840;color:#fff;display:flex;align-items:center;justify-content:space-between;gap:18px;padding:13px 16px;border-bottom:4px solid #c97547}audio{width:65%;height:39px}h2{margin-top:34px}p{font-size:15px;margin:10px 0}a{color:inherit} @media(max-width:650px){header{display:block}footer{display:block}audio{width:100%}section{grid-template-columns:1fr 1fr}video{margin-top:18px}button{padding:9px;font-size:14px}button small{font-size:11px;letter-spacing:0}}
</style><main><header><div><small>驮春记　／　山野原声集</small><h1>满满醒来</h1><p>风筝线绷紧，冰底有水在走。<br>青禾一路哼到半句，山貘用第一步接上。</p><p>右侧样片依次为远行、安家与冬眠。<br>选择下方曲目试听，尾声含剧情。</p></div><video controls preload="metadata" playsinline src="试听/满满醒来.mp4"></video></header>
<footer><span id="label">从冬镇到春日</span><audio controls preload="metadata" src="试听/从冬镇到春日.wav"></audio></footer>
"""
tail="""<script>
const a=document.querySelector('audio'),v=document.querySelector('video'),l=document.querySelector('#label');
document.querySelectorAll('button').forEach(b=>b.onclick=()=>{v.pause();document.querySelectorAll('[aria-pressed=true]').forEach(x=>x.setAttribute('aria-pressed','false'));b.setAttribute('aria-pressed','true');l.textContent=b.firstChild.textContent;a.src=b.dataset.path;a.play()});v.onplay=()=>a.pause();a.onplay=()=>v.pause()
</script></main></html>"""
if __name__=='__main__':
    rows={r['key'].split('/')[1]:r for r in csv.DictReader((P/'逐件复核.csv').open(encoding='utf-8-sig'))}
    out=[head,'<h2>先听一段</h2><section>']
    def item(path,title,msg):
        assert (P/path).is_file()
        out.append(f'<button data-path="{path}" aria-pressed="false">{title}<small>{msg}</small></button>')
    for t in '从冬镇到春日 连扑与落冰 一镇三谷 旅册与桥 远行 相聚与安家 守主单声道 十九处回环'.split():
        path=f'试听/{t}.wav'
        item(path,t,'%g s'%sf.info(P/path).duration)
    assert len(rows)==len(names.splitlines())
    for line in names.splitlines():
        k,n=line.split()
        if k in ['Winter','Ending','Breath','Step','Windup','Move']:
            out.append('</section><h2>'+dict(Winter='山路九曲',Ending='归种与尾声',Breath='一镇三谷',Step='青禾',Windup='霜灵与守主',Move='旅册和归途')[k]+'</h2><section>')
        r=rows[k]
        item('母版/'+r['key']+'.wav',n.replace('_','　'),k+' · '+r['seconds']+'s')
    out+=['</section>',tail]
    (P/'听春.html').write_text(''.join(out),encoding='utf8')

