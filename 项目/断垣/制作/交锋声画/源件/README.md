# 交锋声画源件

工程原件位于 `D:\Learning\Unity\FPS\Assets\Game\Content\DYFX`。美术源件仅在离线工作区使用。游戏直接取 Unity 预制体及单声道音频，不导入这些工具。复核时优先复制正式 DYFX（含 .meta）到另一个空白工程，保持已有 GUID，避免改写正式件。

## 制作与复核

1. Unity 2021.3.29f1 空白样场使用内置管线、Gamma、Direct3D 11，启用 animation、audio、particlesystem、physics、imageconversion 内置模块。环境变量 DY_TEMP 指到此独立工程，DY_WORK 指到本目录上级。批处理使用 -batchmode -force-d3d11 -quit，调用 -executeMethod 入口。所有画面用独立相机和 RenderTexture 输出，不用桌面采集。
2. 在样场 Assets 建 DYFX 子目录及 Audio、FX、Materials、Meshes、Textures。Python 3.14 加 numpy、scipy、Pillow、imageio-ffmpeg。运行 [Braid.py](Braid.py) 会调用 [Embers.py](Embers.py) 先写烟尘、火花及侧喷，随后以正式绞丝与立体碎料纹理覆盖早期贴片。单独跑 Embers 会得到中间件，最终应以 Braid 输出为准。[Foundry.py](Foundry.py) 生成音频及代表片段。三者使用固定随机种子，无外部样本。
3. 将本目录 .cs（下述可选的 DriverProbe.cs 除外）复制到该独立样场 Assets/Editor。Waterclock.Make 使用 [Assembly.cs](Assembly.cs)、[Metal.cs](Metal.cs)、[Waterclock.cs](Waterclock.cs) 导出原生资产。可接着在副本内编辑独立实件。不要在 FPS 正式工程执行导出。
4. 复核时同版 DYCombatant 和 DYEnv 的副本（含 .meta）放到该独立样场 Assets 下。Waterclock.UpdateProof 从现有实件执行 [Check.cs](Check.cs)、[Tension.cs](Tension.cs)、[Reel.cs](Reel.cs) 与 [Optics.cs](Optics.cs) 的导回、挂点、透视和时序复查。未设置 DY_STILLS 时全帧。每次在同一个批处理帧内采样 Legacy 多个姿势，用当前姿势烘焙一次蒙皮供样场相机读取。测试墙体、破口、摆动和同场声音仅为复现实件用，均未复制到正式工程。
5. [Mix.py](Mix.py) 从 FPS 实际地址读取 WAV，按固定声像合听并合成两段 60 fps 视频。[Verify.py](Verify.py) 对比独立样场和正式资产的哈希、GUID、互引与命名。动作或环境更新时核对 TestInputs.txt，重验受影响镜头。

工具把早期单变量比较和最后一次联查分开。成片由最后一次联查生成。只读检查见[本岗接入](../接入.md)。

额外的[显示驱动探针](DriverProbe.cs)只在独立样场使用。将 FPS 的 Assets/Game/Runtime/Effects/EffectAssets.cs 和 HookView.cs 两份原文复制到独立样场 Assets/Editor，和本文件共同编译，执行 Waterclock.DriverProbe。该探针提供机动输入样本，使用真实的资源查找和绳线显示代码，未运行实际机动、命中或场地逻辑。不能把测试输入类型或离线工具放入游戏。

[倍率复查](PortProbe.cs)使用 Waterclock.PortProbe 从已导回的最终 MuzzleSelf 读取 Ports 局部缩放，再在测试实例上临时切换为原始继承缩放，固定 0.36 根倍率对照。正式资源仅保留局部侧喷修订。
