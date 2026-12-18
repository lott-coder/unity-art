# 首章界面源件与复验

## 续作入口

以目标工程 Assets/Procession/Resources/Procession/UI 的实际预制体和 .meta 为准。形状、字、按钮、进度、遮罩、界面动画都可由 Unity 2021.3.53f1 直接编辑。[接入表](../接入.md)列出了 18 层和程序接口。

- [BlackSea.png](BlackSea.png) 是内置 imagegen 生成的原创无字背景，见[原提示词](Plate.txt)。插画本身是单张位图。前景飘灰与海雾都是独立图，不拉伸底画来做动画。
- [Engrave.cjs](Engrave.cjs) 是界面图形原件。日轮、棺、承冠之手、破轮、裂链、火种、图示武器和按钮线框均在源文件中以可编辑矢量路径定义。用 Node、@resvg/resvg-js 2.6.2 和目标 Art 路径导出 43 张 PNG，将标题原图一并放入。九切边界见 Bind 的 Import。
- [SerifSC.ttf](SerifSC.ttf) 来自 Google Fonts 的 ofl/notoserifsc/NotoSerifSC[wght].ttf，内部版本 2.003-H1。原始下载地址和 SHA-256 见[字体记录](Font.txt)。保留 [SIL OFL 1.1](OFL.txt) 版权声明和许可。用 fontTools 4.69.1 的 [Type.py](Type.py) 固定字重 560 并更名 Procession Serif，保留完整映射。工程内 Type 目录含修改后的字体和 OFL。发行时一并提供授权原文。

## 复建和采样边界

[Bind.cs](Bind.cs)、[Readability.cs](Readability.cs)、[Sample.cs](Sample.cs) 只在独立离线美术工坊里使用。目标项目只接收美术资产与元数据。新建空白工坊时用内置管线、Gamma 和项目相同版本的 uGUI。后续修改复制已有成品与 .meta 到工坊的 Assets/Resources/Procession/UI，先保留原始引用。新制时的 Bind.Make 使用原生组件、导入器和 PrefabUtility 装配。返修时只对已有副本使用 LoadPrefabContents。重新执行全量装配会覆盖手调值。

- 通过 PALL_OUT 指定采样输出，PALL_BG 指向环境岗的 Cathedral_07.jpg。备好同目录 Cathedral_00.jpg 及输出目录 Route/04-shield.png。Bind.Test 在离线编辑器将实例切换至世界空间画布，按 Expand 等效尺寸正交采样，并通过 GraphicRaycaster 与手工事件检查中心命中、选中、按下、抬起、悬停、移出和禁用。静图中用的是同期环境稿，未驱动角色或战斗。PALL_MOTION 设为 1 时额外采样动画及反向测试，帧在工坊工程同级的 reel 下。
- Bind.Recheck 是从初版副本修正视线和明底反差的复查入口。比较图只将教学条叠到 Route/04-shield.png，原图中的其他界面不变。明底两图只看生命和耐力数字。返修没有移动按钮、层名或任何原有引用。
- ffmpeg 将 T 序列以每秒 24 帧、R 序列以每秒 30 帧编码为 H.264。样片按手动采样次序播放，未模拟真实输入延迟和存档。标题第 0、240 帧 JPG 的 SHA-256 一致，续播 10 帧。对照图由 [Proof.cjs](Proof.cjs) 与 [Review.cjs](Review.cjs) 用 playwright-core 1.66.0、无头 Edge 采集。[Inspect.py](Inspect.py) 只读取文件，输出字体映射、纹理估算、GUID 核对与哈希清单。
- [Route](../Proof/Route/) 保留程序副本在 2026-12-15 21:06 生成的 960 × 540 样本。它们早于美术最后一次 HUD 返修。取自 D:/やりたい放題/类魂游戏_clone_1/Logs/ParishViews，测试入口为 Assets/Procession/Tests/ParishPlay.cs 的 Snap，手工驱动菜单后将画布切至 ScreenSpaceCamera 并采样。没有占用该副本，未操作任何共享 Play。源引用的版本见 [Sources.txt](../Proof/Sources.txt)，图像和本次资源哈希见 [SHA256.txt](../Proof/SHA256.txt)。


- [Route/Recheck](../Proof/Route/Recheck/) 是原副本于 21:24 复测的四个机位，含本次返修。不覆盖首批，对照时注意角色和总装同时变化。

