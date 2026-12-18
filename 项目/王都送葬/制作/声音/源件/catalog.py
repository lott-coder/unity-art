"""Static offline catalogue. Native audio controls. No web dependency."""
from publish import *
from html import escape
labels={
'行列与裂钟':'FarBell 远钟 Coffin 开棺 Chain 收链 Swing 悬钟偏摆 Omen 两段预兆合并 Quake 露天落足 Arch 拱下落足 CrackUp 竖塔裂钟 CrackDown 横塔裂钟 Winch 捷径绞盘 Release 解主链 Kneel 巨人屈膝 Fall 钟楼倾斜 Land 横架裂谷',
'移动与防御':'Evade 翻滚 Guard 举盾 Switch 换装 Block 盾面阻挡 GuardBreak 自身破防 Parry 精准格挡 Borrow 借步 BorrowShort 借步遇追击 Spend 力量兑现 Expire 力量散去',
'近战与法术':'Charge 蓄力 Miss 通用挥空 Magic 通用魔力 Interrupt 通用打断 Glance 通用擦伤 Hurt 玩家受伤 Break 真破势 Execute 处决 Kill 敌方倒下',
'战技与追击':'Press 压棺蓄势 Slam 压棺落地 Reap 截丧 Pass 穿丧错身 Chase 穿丧追击 Stitch 缝影 Star 挽星放置 Burst 挽星引爆 Halo 还光',
'敌招与首领':'Watch 守灵人 Sentinel 盾卫 Heave 延迟重击 Sweep 回扫 Brace 奥铎稳身 Pursue 震后追击 EnemyAir 敌人挥出 Thrust 抢身 Bell 首领进入与转阶段 Victory 执绳人败亡',
'灵烛与献葬':'Light 点燃灵烛 Rest 休整 Drink 用药 Reclaim 拾回遗烬 Kindle 添薪 Learn 领悟战技 Death 战败 Open 献葬开启 Bury 安葬 Inherit 继承 Defile 亵渎',
'选择':'Select 切换焦点 Accept 确认 Back 返回 Denied 不可用 Lock 锁定',
'环境':'Wind 教区风口 Vault 拱廊与塔腹 BlackSea 裂谷下的黑海'}
for k,n,c in [('Walk',4,'步行'),('Run',4,'跑步'),('Boot',3,'重甲敌步'),('Evade',2,'翻滚'),('Glance',3,'敌招继续')]:
    for i in range(1,n+1):labels['移动与防御' if k!='Glance' else '近战与法术']+=f' {k}{i} {c}・{i}'
for pre,c in [('Sword','大剑'),('Knife','短刀'),('Staff','法杖')]:
    for act,z in [('Draw','出手'),('Air','挥出'),('Hit','命中'),('Miss','挥空')]:
        labels['近战与法术']+=f' {pre}{act} {c}・{z}'
preview=['从棺中到陵门','第十三位抬棺人','武器与攻防','战斗预兆对照','震后追击对照','长混响对照','八处循环']
groups={'同场样带':dict(zip(preview,['整章混音 · 47.50 秒解链','乐章选段 · 六曲连奏','三兵器、破势与战技','原始 / 背景让位','原始 / 错开 / 收短借步','同响度 · 前后两版','每四秒换一个接缝'])),
        '原声总谱':dict(zip(MUSIC,['守夜 · 标题','十二人的道路 · 探索','执绳人 · 奥铎','断誓 · 奥铎二阶段','横过旧塔 · 过桥','黑海门前 · 尾声']))}
for title,items in labels.items():
    keys=items.split();groups[title]=dict(zip(keys[::2],keys[1::2]))
if __name__=='__main__':
    data={r['key']:r for r in csv.DictReader((ROOT/'音频校验.csv').open(encoding='utf-8-sig'))}
    assert set(data)=={k for group in groups.values() for k in group if k not in preview}
    head="""<!doctype html><html lang=zh-Hans><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>王都送葬 · 悬钟教区试听</title>
<style>
*{box-sizing:border-box}body{background:#141719;color:#e5ddcc;margin:auto;max-width:1080px;padding:4vw;font:16px/1.6 system-ui,'Microsoft YaHei',sans-serif}h1,summary,b{font-family:Cambria,'SimSun',serif}h1{font-size:clamp(38px,6vw,72px);margin:.22em 0;letter-spacing:.16em;font-weight:400}header{margin:32px 0}header small{font-size:12px;color:#ccaa78;letter-spacing:.28em}header p{max-width:660px;color:#bdbbb5}a{color:#d7b579;text-underline-offset:5px}details{border-top:1px solid #665a47}summary{cursor:pointer;font-size:22px;padding:19px 0;color:#e2c597}summary span{float:right;font:16px/2 Georgia;color:#b4976d}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,286px),1fr));gap:10px;padding:0 0 24px}article{background:#1d2224;padding:19px}b{display:block;font-size:19px;font-weight:400;letter-spacing:1px}article small{font:12px/2.4 Consolas,monospace;color:#b4b6b9}audio{width:100%;height:38px;margin-top:9px;color-scheme:dark}footer{font-size:14px;margin:24px 0;color:#ababab}
</style><header><small>PROCESSION　/　I　·　悬钟教区</small><h1>王都送葬</h1>
<p>同一口钟，上楼时悬在身侧，过桥时横卧脚边。先听第一段，14 秒和 61 秒会经过它两次。</p>
<a href="接入.md">总装接入表</a>　<a href="音频校验.csv">母版读数</a>　<a href="总谱/">六曲 MIDI</a></header>"""
    for title,group in groups.items():
        opened=' open' if title in ('同场样带','原声总谱') else ''
        head+=f'<details{opened}><summary>{title}<span>{len(group):02}</span></summary><section>'
        for k,label in group.items():
            reel=k in preview
            src=('试听/' if reel else '母版/')+k+'.wav'
            info=sf.info(ROOT/src)
            desc=('MIX' if reel else k)+' · %.2f s'%info.duration
            if k in LOOPS:desc+=' · LOOP'
            head+=f'<article><b>{escape(label)}</b><small>{desc}</small><audio controls preload="none" aria-label="{escape(label)}" src="{src}"></audio></article>'
        head+='</section></details>'
    head+='<footer>48 kHz　·　105 条母版　·　离线混音与独立声音　·　播放时请保留本页与母版、试听目录的相对位置。</footer></html>'
    (ROOT/'悬钟教区试听.html').write_text(head,encoding='utf8')
