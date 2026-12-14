# 星汐 · 一次接触，六种特效技术

2026-12-14　[分屏与逐帧对照](对照.html) · [11.6 秒字幕样片](星汐.mp4) · [原速单轮](Proof/Once.mp4) · [复查方法](../../../knowledge/工作台/战斗特效复查.md)

先看金色星点落在哪里，再看两瓣青色浪弧怎样展开。主光退去时，弧面先断，粒子和烟羽稍留。固定正交镜头，向下 32°，1152 × 648。独立 Unity 样场逐时点采样，无声。单轮 96 帧，0 起算，第 24 帧接触。在浏览器打开对照页，按左右按钮看全图，切到连续播放检查衔接。

![接触后 133 毫秒的样场](Proof/T8.png)

## 实验与原件

| 技术 | 试法和结果 | 原件 |
| --- | --- | --- |
| Shuriken | 来星、闪光、金屑、青点、烟羽分成 5 组。42 粒金屑带重力与限速，82 粒青点晚 32 ms 起动，受噪声和向上速度影响。关掉两组后仍能读到星点与主弧。 | [粒子与曲线](Source/Study.cs#L47-L85) · [隐藏两组](Proof/NoSparks.png) |
| Shader Graph 与 HLSL | 极坐标半径作环，角度经正弦与平滑阈值形成 16 个断口，再乘顶点 Alpha。自写透明着色器单独负责弧面和粒子。 | [可编辑节点图](Source/Dial.shadergraph) · [单环](Proof/Dial.png) · [粒子材质](Source/Dust.shader) |
| UV、噪声与溶解 | 两组噪声在角向和径向坐标中平移，局部偏移弧边，末段用阈值拆开薄面。扭曲只作用于自身纹理。 | [弧面着色器](Source/Crest.shader#L25-L56) · [噪声](Proof/Flow.png) · [固定阈值](Proof/NoErosion.png)与[推进阈值](Proof/T25.png) |
| 拖尾、点光与 Bloom | 世界空间拖尾沿长度收尖。点光照亮 Lit 地面，Bloom 扩散高亮。分别关掉检查地面暖色和亮边。[强泛光组](Proof/StrongBloom.png)同时降低阈值、增大强度，只看极端情况。 | [无拖尾](Proof/NoTrails.png) · [无点光](Proof/NoLight.png) · [无 Bloom](Proof/NoBloom.png) |
| 逐格与流体 | 逐帧设计 8 格星芒轮廓，用坐标和多边形离线绘制。另做二维热烟速度场，反向追踪、频域压力投影、浮力和涡量补偿。先以 116² 试运动，再用 256² 单格烘焙 24 格。由 Texture Sheet Animation 播放。 | [手定轮廓](Source/ink.py#L70-L78) · [星芒](Proof/Flare.png) · [低分辨率试样](Proof/Low.png) · [烟羽](Proof/Plume.png) · [求解](Source/ink.py#L12-L65) |
| VFX Graph | 另开 960 × 540 镜头。沿用安装包基础图结构，改速率、速度区间、寿命、颜色、大小、边界与容量。两组之间只改容量。 | [建图](Source/graphs.py) · [采样](Source/Probes.cs#L42-L64) · [小容量](Proof/Mist512_160.png)与[大容量](Proof/Mist32768_160.png) |

## 修正与复验

- [第一轮](Proof/Before.png)左右弧边同时出现直切口。保留深度测试，让弧面平行地面，在这台正交机位按俯角补偿纵向尺度。用同版粒子与光效重建[穿地条件](Proof/Clipped.png)，对比[修正后](Proof/T16.png)。变动机位、斜坡及透视镜头需重验。
- [第一版来星](Proof/Early.png)还没抵达就亮了。调整来星起点与尺寸曲线，把主弧与主闪启用点移到接触时。复查[接触前一帧](Proof/T-1.png)和[接触帧](Proof/T0.png)。时间为预设，未接角色判定。
- [GPU 读数](Proof/GPU.txt)中 step 为编辑器回调序号。8 到 67 每次推进 1/60 秒，之后保持暂停。每秒 24,000 粒，寿命 0.8 秒，估算稳态约 19,200 粒。容量 32,768 的组在回调 67 和 78 返回 800，120 和 160 返回 19,200。容量 512 的组后两次都为 512。复测时等读数稳定，不照搬等待次数。
- [像素差表](Proof/Checks.csv)基于编码前 RGB。记录最大通道差大于 8 的像素数、最大差、平均绝对差和原始 PNG 哈希。第 32 帧与同时间独立采样一致。重新采样时最大差 2，开关恢复后最大差 0。第 95 帧及接触后 1.2 秒的额外采样均与空场相同。[样场记录](Proof/Study.txt)。
- 这次未做数位板逐张手绘、三维燃烧、屏幕空间折射、实战叠放与对象池测试。GPU 练习与主镜头分开。视频 60 fps 是采样率，未测整机性能。

## 复做条件

Unity 2021.3.53f1，URP、Shader Graph、Visual Effect Graph 12.1.16，Linear，D3D11，Intel UHD Graphics 730。离线工具用 Python 3.12、NumPy、SciPy、Pillow、imageio-ffmpeg 和微软雅黑。以下 LAB 指空白独立练习工程，PACK 指编辑器的 Editor/Data/Resources/PackageManager/BuiltInPackages。

1. [初始化](Source/Pipe.cs)会改管线与色彩空间，只用于空白练习工程。创建 LAB/Frames、Assets/Star、Assets/Editor 和 Packages。将[依赖清单](Source/manifest.json)用于 LAB/Packages/manifest.json，Pipe.cs 放在 LAB/Assets/Editor。用 Unity 的 `-batchmode -force-d3d11 -projectPath LAB -executeMethod Pipe.Configure -quit` 初始化。
2. 在 [Source](Source/) 下依次执行 `python graphs.py LAB PACK`、`python ink.py LAB/Assets/Star 256` 和 `python floor_art.py LAB/Assets/Star`，替换路径并给带空格的路径加引号。前者读取安装包的节点默认值和 SimpleParticleSystem 模板，创建 Dial.shadergraph 与两份测试图。另存的 Dial 无需重复复制。
3. 两个 .shader 放到 LAB/Assets/Star，Study.cs 和 Probes.cs 放到 LAB/Assets/Editor。用第 1 步的后台参数依次执行 Study.All 和 Probes.Test。后者去掉 `-quit`，等采样自行退出。用 `-logFile` 分别指定 LAB/all.log 和 LAB/last_gpu.log。保留图形设备。
4. 在练习资料的副本内执行 `python review.py LAB`，重建同名截图、统计与样片。早期修正图只作历史参照。练习脚本没有交入游戏工程。

## 学习依据

[Guillermo Rossell 的拖尾分解](https://80.lv/articles/trail-impact-vfx-production)中 Building a Trail VFX 一节用于检查起势、纹理流动和末段消退。[GPU Gems 第 38 章](https://developer.nvidia.com/gpugems/gpugems/part-vi-beyond-triangles/chapter-38-fast-fluid-dynamics-simulation-gpu)提供输运与压力投影思路，本次用 CPU 数组与频域求解。外部图像只作研究。

Unity 2021.3 手册参见 [Trails](https://docs.unity3d.com/2021.3/Documentation/Manual/PartSysTrailsModule.html)、[Noise](https://docs.unity3d.com/2021.3/Documentation/Manual/PartSysNoiseModule.html)、[Texture Sheet Animation](https://docs.unity3d.com/2021.3/Documentation/Manual/PartSysTexSheetAnimModule.html)。包文档参见 [Flipbook 行方向](https://docs.unity3d.com/Packages/com.unity.shadergraph@12.1/manual/Flipbook-Node.html)、[URP Bloom](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@12.1/manual/post-processing-bloom.html)、[Visual Effect Graph](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@12.1/manual/index.html)和[包围盒](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@12.1/manual/visual-effect-bounds.html)。
