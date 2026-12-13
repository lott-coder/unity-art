# 截片与放映 · 美术源件

只在独立美术样场中制作。游戏加载交付好的 Prefab、原生 AnimationClip、带多帧形变的 Mesh、共享材质和图集。此目录的脚本均不进游戏工程。另见[接入说明](../接入.md)。

## 继续制作

- [stock.py](stock.py) 用 Python、Pillow 和 NumPy 离线绘制 [Emulsion.png](Emulsion.png)。八格从左到右、从上到下是胶片边、落日原片、透明片框、柔光、浪面、烧边、影院窗格和齿孔碎片。普通纯色使用柔光中心。整张 1024 方图，内置管线 Gamma，开启 Mip、三线性过滤、各向异性 4、Clamp、无压缩。
- [Splice.cs](Splice.cs) 管形状、采样、资源和 Prefab 入库。[Incoming.cs](Incoming.cs) 是来招、弹反、取片和返冲。[Responses.cs](Responses.cs) 是闪避、格挡、三种受击及抽片。[Projection.cs](Projection.cs) 是三色、回复、敌盾与首领。每个层的顶点顺序、UV、颜色和三角面在时间上固定，变化写入 Expose 的多帧形变。定点 t=1 为片尾，跨场 t=1 为接触，接触以后还有退场。改片长同步更新接入表和样场。
- 首次复做用自己独立的 Unity 2021.3.29f1 3D 工程，按目标工程 Gamma 和内置管线，保留 Animation、ImageConversion、Physics 及 ScreenCapture 模块。将本目录 C# 放到样场 Assets/Editor，Emulsion.png 放到样场 Assets/Tide/Art/VFX/Print。预建 Captures 目录。后台带图形设备运行 `-batchmode -force-d3d11 -projectPath <样场> -executeMethod Splice.Build -quit`。Build 会重建同名资产，请在独立目录运行。续作要先从成品复制自己的整个 VFX 目录和 .meta 保留 GUID，复查 Mesh 子件引用及全部下游关系，只同步本次差异。
- [Review.cs](Review.cs) 随 Build 生成五个时点的 PNG。运行 `python checksheet.py <样场>/Captures` 合成 [All.png](../Proof/All.png)。跨场前 3 列按到点时间的 10%、64%、92%，定点按片长的 10%、26.7%、52%。最后两列按全长 82%、100%。跨场第 4 列不保证晚于第 3 列，只用来查归一化差异。
- [Projector.cs](Projector.cs) 入口 Splice.Play 检查全部自动播放和单件暂停重用，运行时去掉 -quit，由样场检查完主动退出。[Show.cs](Show.cs) 的 Splice.Bench 采集机位和显隐对照，Splice.Project 输出十二组帧。两项分别以 -quit 运行。采用 `python reel.py <样场> <ffmpeg.exe>` 出样片、图版，依赖微软雅黑、Consolas 与 H.264 编码。把 Captures 的 pair 和 wave 系列复制至 Proof/Still。保留 [Review.html](../Proof/Review.html) 及同目录文件可离线播放。
- [audit.py](audit.py) 对照样场、工程文件、舞台清单、终帧和减闪差分。用 `python audit.py <样场> <游戏工程>`。会更新本制作目录的 Assets.sha256 和 Pairs.csv，重测前另存上次证据。原片无声音，演示中的文字、地面刻度和背景只用于测量。

## 画面取舍

制作前复查 [Guillermo Rossell 的拖尾分解](https://80.lv/articles/trail-impact-vfx-production)中 Building a Trail VFX 段落和[工作台的战斗特效复查](../../../../../knowledge/工作台/战斗特效复查.md)。本作角色原地出手，中间缺少肢体轨迹，改用两端定位的扭转胶片承担跨场形变。主材质用暗边和亮芯，下层拖痕先收，再让齿孔翻离。主形去掉高光仍可识别。未取用外部图片、模型、贴图、材质或动画。

## 角色与战场复查

[Location.cs](Location.cs) 从本项目其他美术岗的正式交付件取只读副本。保留 Assets/Tide/Art 下 Characters、Enemies、Environment 的相对路径与 .meta。Splice.Evidence 先断言主角在 Z = −2.5、单敌在 Z = +2.5，再运行 Bench、Project、Match。单独复查角色可直接调用 Splice.Match。确认控制台 6 行 SAMPLE 均含 ChengCheng，避免将缺模型时的估算误作实模对位。[onset.py](onset.py) 接收样场路径和图版副题，读取 42 个 test 截图生成战场图版。

Splice.Sequence 另导出 Trial 下 432 帧图，每镜 1.2 秒。按 60 fps 以 H.264、YUV420P 编码为 [Location.mp4](../Proof/Location.mp4)。依次检查售票亭弹反与红片、水族回廊回流与漏光、露天银幕重抽与闪浪。手工采样现成片段，未运行战斗逻辑、UI、音频、实际顿帧与镜头跟随。样片中双方原件仅供对位，不构成特效 Prefab 依赖。

