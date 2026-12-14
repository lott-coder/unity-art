# 驮春记 · 青禾的杏花旅记

2026-12-14 · Windows 键鼠 · Unity 2021.3.53f1 · Built-in / Linear

[正式入口录像](Proof/Journey.mp4)　[主场景四帧](Proof/Overview.jpg)　[旅册、设置与整备](Proof/Book.jpg)　[战斗与回镇](Proof/Wild.jpg)　[对白与演出](Proof/Story.jpg)　[界面动效样片](Proof/Apricot.mp4)　[返工前后](Proof/Changes.jpg)

## 在工程里继续编辑

工程根为 `D:/やりたい放題/驮春记`。主流程从 `Assets/Scenes/Journey.unity` 进入。以下资源随工程交付，独立于美术制作脚本。页面样例值由主流程打开时更新。GUI 画布由程序提供，按 1600 × 900 等比缩放取短边适配系数。源稿坐标为 1920 × 1080，进入 Prefab 前统一乘以 5/6。画布使用主相机，HUD 按角落锚定，宽屏不拉长书页。

| 路径 | 交付和编辑方式 |
| --- | --- |
| `Assets/Resources/SpringUI` | 30 个独立 Prefab，含 90 个 Button、2 个 Slider、1 个 Toggle、266 个 Text、311 个 Image。可直接在 Prefab Mode 改图、文字、颜色、锚点及状态。保留页内唯一控件名和原有 .meta。 |
| `Assets/Resources/SpringUI/Art` | 75 个独立 Sprite。三幅插画、信物、绣纹、守主壳片由资源名切换。按钮与信息底为九宫格，条形表用 Image.fillAmount，箭头单转。 |
| `Assets/SpringUI/Motion` | 9 段 AnimationClip、7 个 AnimatorController，24 页有 Animator。使用非缩放时钟。既有输入、页栈、存档、业务与主场景由程序维护。 |
| `Assets/SpringUI/Fonts` | 两份原版 TTF 与各自的 OFL 原文。章名和题字用马善政，正文、数值、含「狛」的守主名及含间隔号的标题用霞鹜文楷。 |

[节点表](Source/Hierarchy.tsv)列出名称与示例值，滑杆另外有 Area 和 FillArea 作为手柄、填充父节点。资源引用及最终层级以工程 Prefab 为准。[工程成品 SHA-256](Proof/Assets.sha256)含 .meta。[查阅快照](Proof/References.sha256)包含三份策划规格、正式表及当次主流程源码指纹。多人并行更新时先对照新版本。

## 页面与接线

| 用途 | 页名 | 数据与视觉约定 |
| --- | --- | --- |
| 标题与操作 | Title / Pause / Help / Settings | 满满睡眠实景由主流程播放。左边挂轴的花瓣和流苏独立循环。四个标题入口都有普通、悬停、选中、按下、不可用状态。设置用 Volume、Sensitivity、Shake 及各自的 Value。 |
| 确认、异常与失败 | Confirm / Purchase / Defeat / Settlement / ConfigError | 覆盖、回镇、交还与退出共用 Confirm。消耗显示余额前后和扣除量。结算写入失败与配置失败有独立重试用语。 |
| 对话与结局 | Prompt / Dialogue / Choices / Tree / Ending / Subtitle / Epilogue | 对话行与说话者分开。实际老杏两选一由 Tree 和 Confirm 处理，演出仅用底部 Subtitle 和右上跳过，合景由世界控制。Choices 与 Ending 是可替换的独立二选一版式，当前主流程没有单独打开这两页。 |
| 旅册 | Journey / Errands / Stitches / Trial | TabJourney、TabErrands、TabStitches、TabTrial 分别对应 0 到 3。Entry1 起按表中编号排列。Selection 是花签或绣圈，当前格与已装的 Worn1、Worn2 分开。按当前焦点刷新右页，野外 Action 禁用。三章顺序为先烧一壶水、风知道回家的路、借一颗星。 |
| 整备与所得 | Slot / Acquire / AcquireStitch / Notice / Result / TrialResult | 首得旧物在右上，获得绣纹在书签与返回之间。两者和普通清场均不拦截射线。Slot 表现装入、比较和卸下。Result 有首通、重游与回镇变化，TrialResult 显示本次和最佳。 |
| 战斗与方向 | HUD / Enemy / Boss / Navigation | 玩家左上，目标右上，短闪和春种在底部两角。Enemy 可按存活只数复用。Boss 顶中两组保留视线，Shell1 至 Shell4 对应层数，露出时切到 Exposure 和 BreakFill。Direction 在镜头平面上转向，Distance、Warmth、SeedState 分别显示距离、暖地、可命中数或恢复。 |

三地按 ID 1 至 3 使用 Scene1、Scene2、Scene3。信物为 Bowl、Kite、Compass。厚土、抽枝、飞絮、暖盏、穿云、初星依次使用 Soil、Shoot、Floss、WarmCup、Cloud、FirstStar。数值、获得条件、归还结果由 SpringCfg 与 Campaign 提供，样例不参与判断。

## 动效复核

[首稿](Proof/Study.jpg)中纸白版与雪地相连，最后选深青织物挂轴。页内读字用暖纸，朱色绣线和杏花引导视线。[图案近看](Proof/Stamps.jpg)可对照水车、晾线和观星架。实战发现守主条压在霜冠鹿脸上，改成血量与壳片两组。消费弹窗初版双红产生两个焦点，改成两张常态青签，聚焦才朱红。首轮键位在实机换行，调整提示底并复看程序精简后的文字。

[样片](Proof/Apricot.mp4)按 30 帧每秒采样 571 帧。前 6 秒为完整待机，随后翻页、预览三纹、取消与重开消费、首次获得、破壳和结算。使用 Unity 原生页面和项目镜头静帧作衬底，数据及中断按样例驱动。程序入口实际截帧另在 [Final](Proof/Final/)。标题循环 6 秒，翻签 145 毫秒，确认 175 毫秒，首得 260 毫秒，首通 340 毫秒，普通提示 110 毫秒。Return 为 130 毫秒退场，Rest 复位透明度。主流程可按原规则直接切换或中断，不需要等待动画。未把样片的退场调度计入正式输入验证。

[中断记录](Proof/Timing.txt)中，第 294 与 298、295 与 297、293 与 299 帧分别一致。第二次打开时取消已获焦点，差异限于右侧按钮。标题首尾以流苏和花瓣位置复查。美术样场另测试了 1920 × 1080、1280 × 720 和 2100 × 900，并循环填入 33 行对白，最长 31 字。[样场记录](Proof/Unity/Report.txt)中抽枝预览的带空格长数字由 48 像素缩到 45 像素，仍完整显示。

[正式入口录像](Proof/Journey.mp4)来自驮春记_clone_2 的 Journey.unity、临时档和主相机。通过主流程已有操作方法逐帧采集 585 张，按 30 fps 编排为 19.5 秒无声演示。非缩放时钟受采集开销影响，不用视频推算实机秒数或帧率。对照工作台《夜巡电台》的焦点引导，旅册保留书脊与花签。看[播放记录](Proof/Live/Visible.txt)和[关键帧](Proof/Journey.jpg)。第 180 帧进设置，225 进帮助，259 回设置时落回按键帮助，285 回标题。549 切到委托，557 切回初星，577 收册。JourneyCanvas.End 当帧停用旧页，正式流程播放新页默认状态。Return 在样场手动采样，正式入口未调用。如要完整退场，主流程需给旧页保留 130 毫秒的可见区间并处理打断。

## 验证范围

- 最后一轮在驮春记_clone_3 运行[主流程 11 项](Proof/ParrelSync/PlayMode-w6il1wxi/results.xml)，全部通过，包括同档三谷到春日镇和旅册记忆。核查见[更新后指纹](Proof/Latest.sha256)。[编辑器日志摘录](Proof/ParrelSync/PlayMode-w6il1wxi/Pipeline异常摘录.txt)保留了原日志第 457 行起的 Pipeline 包启动扫描异常。

- [副本回读](Proof/ParrelSync/Audit.txt)在驮春记_clone_1 检查 30 页、字体、贴图、按钮各态与动画路径。93 个控件中心射线均落在本控件。流苏两次实际 Animator 采样相隔 0.9 秒，角度差约 6.97°。全量加载 75 张贴图，编辑器 Profiler 汇总约 52.4 MiB，未测独立包运行峰值。
- [主流程结果](Proof/ParrelSync/PlayMode-rpmixf_4/results.xml)由工程现有 Tuochunji.Journey.Tests 运行，9 项通过。使用独立临时档和 Journey.unity，覆盖标题、指针、覆盖保护、配置错误、重试、结算、购买与装备、三项委托、合景及三场逆霜。测试包含传送和直接结算，远行看完，留谷含跳过。截图覆盖 1280 × 720、1024 × 768 和 1680 × 720，未跑 Windows 独立包或逐招完整通关。[编辑器日志摘录](Proof/ParrelSync/PlayMode-rpmixf_4/Pipeline异常摘录.txt)保留了原日志第 522 行起的 Unity.Pipeline 扫描程序集时的字符串转换异常，测试仍执行完毕。未修改该包。
- [首轮记录](Proof/Bookmark/Focus.txt)中 Tab 会回行程。程序更新后按默认参数重走[焦点专项](Proof/BookmarkLatest/Focus.txt)。初星切到委托再切回、收起后按 Tab、从绣纹入口重开均回到初星。[复查图](Proof/FocusLatest.jpg)下排为木台例外。预览未开放的冻星台再从木台打开，定位到当前可去的杏溪埠。见[检查工序](Source/FocusCurrent.txt)。主流程测试还验证同次进程回标题继续保留原项，新旅程复位。未验证退出 Windows 进程后恢复书签。

## 源件与权利

原创图形由 [笔触和版材](Source/ink.py)、[图案](Source/motifs.py)、[三地插图](Source/valleys.py)、[战斗底与折角](Source/trim.py)绘制，分件在 [Paint](Paint/)。[布局](Source/layout.py)及 [快照](Source/Layout.json)记录排版。使用 Python 3.12、Pillow、numpy、fonttools、aggdraw、imageio-ffmpeg。改已经被程序使用的对象，优先在现有 Unity Prefab 内编辑并保留内部引用。Bind.cs、Proof.cs、Samples.cs 是离线同版美术样场记录，检查用代码和背景对照图不在交付目录中。

字体来自 [Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng) 与 [霞鹜文楷](https://github.com/lxgw/LxgwWenKai/tree/main/fonts/TTF)。已保留两家原始授权文件 [MaShan](Source/MaShan-OFL.txt) 和 [WenKai](Source/WenKai-OFL.txt)，发行时一并保留字体版权与 OFL 1.1 全文。样场衬底只读使用本项目背上镇、三谷、世界演出和战斗组的图像，正式页面透出实时镜头。
