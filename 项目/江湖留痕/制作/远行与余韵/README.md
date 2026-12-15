# 江湖留痕 · 远行与余韵

[分段预览](预览.html) · [约 18 秒的动效样片](Preview/RiverMotion.mp4) · [页面接入](接入.md) · [动效接入](动效接入.md) · [本次交付](../../../../change/江湖留痕/界面/2026-12-15-远行与整套动效.md)

![远行图、赴灯会、搭配、余韵](Preview/Overview.jpg)

## 交接与来源

工程 D:/やりたい放題/HD2DTest。Assets/Resources/RiverAfterUI 下有三个独立的原生 UGUI 预制体与 19 张 Sprite。RiverMotion 下有 10 个无射线附加控件和 28 个可采样片段。依赖同层首案 RiverUI，保留原有字体、状态、笔触与图标引用。进入工程的文件只有原生预制体、动画、图片与 meta。验收副本与工程的输出逐文件一致。两组新增资源非 meta 约 6.54 MiB，新增贴图全部同时解码成无 mip RGBA32 理论约 14.39 MiB。未测整体帧率、实占和批次。

- 地图采用山岭左上、旧渡左下、水埠右岸的示意构图。山路抵达桥下水口，行舟不越山。余韵使用无字莲灯，环境的「归」字灯仍由环境表现。两张画面通过内置 imagegen 为本作生成，[提示与原件名](Source/imagegen.txt)对应工程 PNG。[矢量稿](Source/Vector/)与[离线出图工具](Source/glyphs.py)制作其余图标。字体沿用首案完整 OFL 版本与版权许可。未导入外部案例。
- 首案[原件与多方协作标杆](../水墨界面/README.md#从原件到复验)仍适用。重查 Martial 按钮的 m_Transition=2、Title 的选中图引用，目标 UGUI 1.0.0 的 Selectable.cs 哈希与[首查](../水墨界面/Preview/Reference.txt)一致。源码先判按下，再判导航选中和悬停，最终经 DoSpriteSwap 改变显示。采用首案 Button 的 SpriteSwap 及同一套焦点控制，青签另设节点，避免浏览覆盖装备态。参考[切页与返回](../../../../示例/夜巡电台.html)中保留当前进度反向的做法。未运行外部游戏。
- 源件以工程内原生资源为准。[原控件的独立装配副本](Source/OriginalControls.cs)与[新页](Source/After.cs)、[片段](Source/Motion.cs)保留在工作台。复做时使用同版独立后台副本和原始 RiverUI 引用。副本 work.txt 指向本目录，RiverMount.TryAfter 建页并跑排版，FinalMotion 制片并采样，Interrupt 做打断验证。更新已有人工修改时先保留当前 Prefab 和 meta，避免重装覆盖。代码不进入生产工程。
- [新页测试](Source/Screens.cs)、[片段采样](Source/Playback.cs)、[中断测试](Source/Interruptions.cs)和[离线检查](Source/verify_after.py)可复查样例。内容、时序触发和按钮去向由正式驱动决定。游戏实际使用页面和附加控件，不加载视频或这个预览页。

## 对照与返修

| 对照 | 观察 |
| --- | --- |
| [同一候选浏览](Preview/Loadout.jpg) / [真正换入乙位](Preview/Worn.jpg) | 浏览时长枪有焦点，刀仍有乙签。只切实际装备数据后乙签和右侧文字迁移。取消试验保留原乙位 |
| [地图原探路位置](Preview/Before/Probe.jpg) / [移出文字区](Preview/Probe.jpg) | 原涟漪绕过地名笔画，改在地名左侧。只有确认才[沿水行舟](Preview/RiverTrip.jpg) |
| [朱印原位置](Preview/Before/Verdict.jpg) / [移到行尾](Preview/Verdict.jpg) | 缩小印面并靠右上，避开后果文字。试探不落印，确认成功后才出现 |
| [势满原位置](Preview/Before/Charged.jpg) / [收在章外](Preview/Charged.jpg) | 原收束时碰兵器名，扩大最终半径。残痕仅按损失值区间挂载，反馈中间不占角色与落点 |

[Unity 环境](Preview/UnityVersion.txt) · [页面结果](Preview/Screens.txt) · [原速时间轴](Preview/MotionCheck.txt) · [片段索引](Preview/Clips.tsv) · [中断结果](Preview/Interruptions.txt) · [指纹](Preview/SHA256.txt) · [汇总](Preview/Validation.txt)。四种分辨率各验 7 组状态，共 184 个可见按钮中心点。片段按 30 fps 固定时间步采样 533 帧，视频约 17.77 秒，另查片段反向、快速跳读和末姿。背景用首案插画，地图与余韵用本次独立原画。未占用正式实例。界面设置、投影、按键、动画状态切换与实机光照同步由程序总装。

