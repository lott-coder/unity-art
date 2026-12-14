from pathlib import Path
import hashlib,os
here=Path(__file__).resolve().parents[1];w=here.parents[3]
assert w.name=='Unity资深美术'
def write(n,t):
 p=w/n;p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():assert p.read_text(encoding='utf8')==t
 else:p.write_text(t,encoding='utf8')
def insert(n,anchor,v):
 p=w/n;t=p.read_text(encoding='utf8')
 if v not in t:
  assert anchor in t
  p.write_text(t.replace(anchor,anchor+'\n'+v,1),encoding='utf8')
write('spec/驮春记/界面.md',"""# 驮春记 · 界面

Windows · Unity 2021.3.53f1 · 设计 1.0 · [首次交付](../../change/驮春记/界面/2026-12-14-杏花旅记.md) · [接入与证据](../../项目/驮春记/制作/杏花旅记/README.md)

## R1 青禾的随身旅记

标题以熟睡的满满为实景，左侧为深青绣花挂轴。四个入口保持文字与命中框稳定，花瓣和流苏做 6 秒循环。书页以杏色纸、铜色线脚、朱红花签标示当前项。Tab 旅册分行程、委托、绣纹、逆霜。三地依次以水车、燕尾筝、铜环星架识别，三章沿用策划表章名。六纹、信物与已装标记可单独替换。

## R2 选择、消费和所得

切页时固定书脊，花签、卷角短动。购买前显示消耗、扣前扣后余额及效果，换装前并列当前与换后数值。取消回原行。关闭重开目标为保留原阅读位置，实际复验的入口差异见交付。普通清场、拾到信物、首次获得绣纹使用独立非阻塞提示。首通列明春脉、成长、镇上变化与下一站，重游和逆霜不重复展示首通收益。

## R3 战斗与近景

玩家血茶和操作提示在左上，目标与计时在右上，短闪、春种回线信息在底部两角。守主信息在画面上沿分列，中央留给头部和预告，右列以霜片与数字显示壳数，露出时换倒时条。普通敌人可并列三块。交种和睁眼时撤下战斗与旅册，只保留底部短字幕和跳过。

## R4 编辑与复查

工程根 `D:/やりたい放題/驮春记`。Resources/SpringUI 由 Journey 主流程按名加载，Art 子目录存 Sprite，Assets/SpringUI 下存字体与原生动效。1600 × 900 设计区按较小缩放比适配，保留节点名和 .meta。复查正式镜头及最长中文。主流程、存档、输入和场景总装归程序。依据为本次委托、策划《画面与交互》R2 至 R5、《归镇与旅程》R1 至 R6、《春种与实战》R1 至 R3 及正式配置，见[查阅快照](../../项目/驮春记/制作/杏花旅记/Proof/References.sha256)。
""")
write('change/驮春记/界面/2026-12-14-杏花旅记.md',"""# 驮春记 · 杏花旅记界面首交

2026-12-14 · [界面规格新增 R1 至 R4](../../../spec/驮春记/界面.md) · [源稿、依赖与逐页交接](../../../项目/驮春记/制作/杏花旅记/README.md)

从空白示例场景起稿，沿用随后落地的 Journey 主流程设计区。交付 30 个 UGUI Prefab、75 张 Sprite、9 段动画、7 个控制器、两套开源字库及许可。成品在 `D:/やりたい放題/驮春记/Assets/Resources/SpringUI` 和同一工程 `Assets/SpringUI`。不含生成器、检查代码、场景背景或运行脚本。界面岗未改主场景、存档与输入。回退时对照[成品清单](../../../项目/驮春记/制作/杏花旅记/Proof/Assets.sha256)成套恢复对应版本及 .meta。现有主流程依赖这些键，移除前需同步处理引用。

标题提示离开绣边，购买焦点改为单红，新增不会覆盖翻页和返回的获得签。修复 Banner/Icon 动画层级及帮助和选择页的动画引用。由整条守主栏改为两列，证据见[同场返工](../../../项目/驮春记/制作/杏花旅记/Proof/Changes.jpg)。[编辑器回读](../../../项目/驮春记/制作/杏花旅记/Proof/ParrelSync/Audit.txt)验证 93 个原生控件中心射线和动画引用。独立样场使用原生页面采样[演示](../../../项目/驮春记/制作/杏花旅记/Proof/Apricot.mp4)。

正式工程驮春记_clone_1 的 Journey.unity 使用临时档完成[九项 PlayMode 测试](../../../项目/驮春记/制作/杏花旅记/Proof/ParrelSync/PlayMode-rpmixf_4/results.xml)，见[入口画面](../../../项目/驮春记/制作/杏花旅记/Proof/Overview.jpg)。测试包含加速流程、传送与直接结算，不覆盖全程手操或独立构建。Pipeline 启动扫描曾抛出字符串转换异常，测试仍全部通过。独立 Choices、Ending 已回读，正式流程通过 Tree、Confirm 进行选择。收起后重开书签仍有[入口差异](../../../knowledge/驮春记/旅册与战斗留白.md)，请主流程核对。
""")
write('knowledge/驮春记/旅册与战斗留白.md',"""# 驮春记 · 旅册与战斗留白

2026-12-14 · [杏花旅记交付](../../change/驮春记/界面/2026-12-14-杏花旅记.md) · Journey.unity，Unity 2021.3.53f1，Windows 编辑器副本。

## 先看最靠近上边沿的敌人

在逆霜第三场，可操作首帧的鹿头正好落在血条下面。只查脚下留白和空地图会漏掉。对比[原图](../../项目/驮春记/制作/杏花旅记/Proof/FirstPlay/Trial2.png)和[返修](../../项目/驮春记/制作/杏花旅记/Proof/Final/Trial2.png)，两组面板之间留出约 180 个 720p 像素。左读守主名和生命，右数壳或读秒。继续用[石背狛露出](../../项目/驮春记/制作/杏花旅记/Proof/Final/Exposure.png)和[断线鸢](../../项目/驮春记/制作/杏花旅记/Proof/Final/Trial1.png)复看。改相机、出生点和队形后原有间距未必成立。

## 同签记忆与重开入口分开查

[记录](../../项目/驮春记/制作/杏花旅记/Proof/Bookmark/Focus.txt)的 section 与 row 从零起算。[图示](../../项目/驮春记/制作/杏花旅记/Proof/Focus.jpg)第一排为初星与 Tab 重开，第二排为木台预览冻星台和重开。调用与 Tab 相同的 Book(false) 后到行程，再切绣纹仍是第六项。老杏直接打开绣纹也记得初星。木台未通关时预览第三项再重开，显示第一项。

主流程 `Assets/Scripts/Journey/JourneyDirector.cs` 的 Tab 入口调用 Book(false)，`JourneyMenus.cs` 的 Switch 读取每签选中项，Book 在木台按已净化数指定行程位置，详见[入口快照哈希](../../项目/驮春记/制作/杏花旅记/Proof/References.sha256)。这几次测试使用页面调用和临时档，未验证跨进程书签。焦点归主流程，不能靠在 Prefab 中预先点亮另一行解决。本例沿用现有 unity-art 的同机位复查与实际焦点检查，无需增加通用技能入口。
""")
insert('项目/驮春记/项目卡.md','## 制作与交接\n','- [杏花旅记中文界面](制作/杏花旅记/README.md)在 Assets/Resources/SpringUI，动效与字体在 Assets/SpringUI。[规格](../../spec/驮春记/界面.md) · [交付](../../change/驮春记/界面/2026-12-14-杏花旅记.md) · [复核](../../knowledge/驮春记/旅册与战斗留白.md)')
insert('spec/README.md','| --- | --- | --- |','| 驮春记 | [界面](驮春记/界面.md) | 杏花旅记、战斗 HUD、消费与演出 |')
insert('change/README.md','| --- | --- | --- |','| 2026-12-14 | 驮春记 · 界面 | [杏花旅记原生控件、战斗留白与主流程复验](驮春记/界面/2026-12-14-杏花旅记.md) |')
insert('knowledge/README.md','| --- | --- |','| [《驮春记》旅册与战斗留白](驮春记/旅册与战斗留白.md) | 区分页签选中和重开位置，用逆霜开场复查守主遮挡 |')

