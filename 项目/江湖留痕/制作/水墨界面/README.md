# 江湖留痕 · 栖灯渡水墨界面

[逐页看样](预览.html) · [绑定清单](接入.md) · [初次习得](Preview/FirstInk.mp4) · [灯与倒影](Preview/LanternTide.mp4) · [正式记录](../../../../change/江湖留痕/界面/2026-12-15-栖灯渡水墨界面.md)

![标题、战斗、选择和游记](Preview/Overview.jpg)

## 交付位置与续作

目标工程 `D:\やりたい放題\HD2DTest`。编辑入口是 `Assets/Resources/RiverUI/` 下 14 个 UGUI Prefab、Art 的 43 个单张 Sprite、Motion 的两个 Animator Controller 与两个可编辑片段。独立控件、五态图、标题底景、题字和焦点分件，字号、文案、键名、血条、遮片和锚点都能在 Inspector 改。运行时不需要美术脚本。程序接入表也放在工程的 `ArtHandoff/RiverUI.md`。

- 标题原画 Crossing、题字 TitleInk、游记插图 Scroll 通过内置 imagegen 为本作生成。[原始提示](Source/imagegen.txt)按图名顺序排列。工程内 PNG 保留生成分辨率和原始透明度。题字不承担动态文字。其余图形从[原创矢量稿](Source/Vector/)及[离线纹理源](Source/etch.py)续作，纸纹、毛边、墨斑使用固定种子。单图替换保留同名 meta。美术样场使用当时程序已有的场景，不交付其他岗资产。
- 霞鹜文楷 Medium 1.530 来自本机已有的 [LXGW 发布版](https://github.com/lxgw/LxgwWenKai)，复核 [版权和许可](https://github.com/lxgw/LxgwWenKai/blob/main/OFL.txt)。[马善政 2.003](https://github.com/google/fonts/tree/main/ofl/mashanzheng) 取自 Google Fonts。两个 TTF 都是完整原版，按 SIL OFL 1.1 随 Fonts 下两份 OFL 署名许可交付，发布时保留。两字体均覆盖首案主要人名与武学名，稀有字优先文楷。未把第三方美术样例带入工程。
- [Mount.cs](Source/Mount.cs) 是隔离工作台的装配记录，原生预制体可直接编辑。复做才需要工程外的 Python 3.12、numpy、scipy、Pillow、resvg-py、fontTools 和后台同版 Unity。[Proof.cs](Source/Proof.cs) 载入单件，[Compare.cs](Source/Compare.cs) 用[当时的 Stage 版本](Preview/StageSnapshot.csv)合景。验证源与游戏运行时分开，禁止把这些工具拷入正式工程。Unity 独立副本的 work.txt 指向本目录，在仅供美术检查的副本载入上述工具，RiverMount.Verify 依次装配、渲染与复核。已有人工编辑时先保留 Prefab 修改，不在已接入成品上重新制作。
- [散列清单](Preview/SHA256.txt)与[文件复核](Source/verify.py)覆盖游戏目录的非 meta 资源。43 张图全量 RGBA32 无 mip 理论合计 33.45 MiB，含互斥页和备用图，成品非 meta 合计 39.02 MiB。Sun 用作昼间切换，Jade 与 Needle 是可选状态底和指示。无整机帧率、实际显存或批次数结论。

## 从原件到复验

核对 [Chop Chop 社区协作与评审背景](../../../独立练习/外部工程拆解/README.md#L7-L14)并重新读取同一固定提交的 [ButtonMenu](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Prefabs/UI/MainMenu/ButtonMenu.prefab#L342-L417) 和 [MainMenu_Panel](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Prefabs/UI/MainMenu/MainMenu_Panel.prefab#L465-L1350)。多人评审是工程层证据。其按钮以文字为变色目标，选中／取消另用 9、10 事件控制图形，Continue 的交互能力由实例覆盖。未运行第三方工程。复核本机 UGUI 1.0.0 的 Selectable 输入路径和[原件哈希](Preview/Reference.txt)。本件改为原生 SpriteSwap 统一置换选中底图。对照[夜巡电台](../../../../示例/夜巡电台.html)中 460/320 ms 的可逆交接与减弱动态支路，本作选择高频进退当帧换页，视觉锚点是选项而非过场。参考程序只静态查阅。

| 试验 | 复查结果 |
| --- | --- |
| [选中沿用常态图](Preview/SelectionPlain.jpg) 和 [仅替换选中图](Preview/SelectionLamp.jpg) | 同一 Settings 选中事件、相同位置。前者无法从画面区分所在行，后者由灯笼、朱红笔触和右侧尖角定位。另查[悬停](Preview/TitleHover.jpg)、[按下](Preview/TitlePress.jpg)和[禁用](Preview/Title.jpg) |
| [甲板旧位置](Preview/Before/DeckChoice.jpg) 和 [收窄右移后](Preview/DeckChoice.jpg) | 在同版镜头保持沈照头脸和两行后果可读。[甲板交战](Preview/DeckFight.jpg)和[夜市](Preview/QidengNight.jpg)复查小件定位。人物、场景是采样版，数值和输入提示是排版样例 |
| [超宽屏改前](Preview/Before/Title_2560x1080.jpg) 与 [改后](Preview/Title_2560x1080.jpg) | EnvelopeParent 的裁切支点靠上，保住月亮。另查 [4:3](Preview/Title_1280x960.jpg)、[1% 气血与手柄键位](Preview/HUDPad.jpg)、[126 字对白](Preview/LongDialogue.jpg)和[138 字游记](Preview/LongJournal.jpg) |
| [Unity 环境](Preview/UnityVersion.txt) · [射线和字体](Preview/Checks.txt) · [返回测试](Preview/Return.txt) | 1920×1080 和 1280×720 检查 12 页共 26 个按钮，另抽测超宽与窄屏。66 个中心射线命中对应控件。禁用仍能命中图形，点击响应要看 interactable。15 次切项和 8 次打开设置后返回，测试主动恢复原选项。未测硬件输入 |
| [墨滴关键帧](Preview/FirstInk.jpg) · [首尾哈希](Preview/Endpoints.txt) | 动画逐时刻采样并按原时长编码。首次习得起止画面相同，题名灯影 4.8 秒循环首尾一致。没有实机首学事件和音画联动结论 |

实际验收用独立临时副本，不领取其他人的 Play。检查时 `HD2DTest_clone_0` 的 Assets、ProjectSettings 仍指向主工程，未操作该实例。程序现有 HudLayout、FieldHud 在检查时还使用旧的运行时绘制方式，当前交付不包含替换代码、菜单数据、自动记录、焦点恢复逻辑或场景接线。
