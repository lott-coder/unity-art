# 弹道实件和验证源件

本目录是离线美术源件。目标工程只用 [清单](../验证/Inventory.tsv) 中的实体文件及原 .meta。不得把本目录放入正式工程，不含正式程序集、控制器或用户设置。成品以 [交接说明](../接入.md) 为准。

## 制作顺序

1. 准备独立的 Unity 2021.3.29f1 URP 12.1.12 后台样场，排除硬链接、联接和共享目录。DYTMP 环境变量设为该样场根，DYBALL 为本目录的父目录。只向样场复制 FPS 的 Packages、ProjectSettings、Assets/Daylight、Assets/Waterclock/Runtime、Assets/Game/Content 下 DYFX、DYCombatant、DYEnv 和相应 .meta。正式工程只读作输入。按 [输入清单](../验证/Inputs.tsv) 复核版本。
2. Python 3 配 NumPy、SciPy、Pillow 执行 coat.py，在样场烘焙底色与光滑度、尾盖遮罩和曳迹衰减。Unity 侧将本目录五个 .cs 文件放进样场 Assets/Editor，还需要 FPS 同版 CombatEvents.cs、EffectAssets.cs、ProjectileViews.cs 的只读副本，不加载其他游戏程序集。Sequence 中的 Combatant 和 ProjectileWorld 仅是固定样本适配器。
3. 独立批处理使用 -batchmode -force-d3d11 -projectPath 指向独立目录，分别 -executeMethod Foundry.Build 和 Foundry.SetFlight，使用 -quit 并各存 -logFile。前者离线建壳体、UV、法线和三点尾迹，保存 Mesh、材质和两个预制体，后者设定共用曳光色。正式交付保持原 GUID。原有 DYM_Flight 只同步 _BaseColor，避免把样场导入 URP 时的整份自动重序列化扩散至主工程。
4. 在样场根 encoder.txt 写 FFmpeg 可执行文件路径，并确认同目录验证输出独立。保持图形设备可用，逐次后台运行 Foundry.Sequence 与 Foundry.RangeMovie。LightBench 读取正式天光、角色和地形，按动作片段取姿。Sequence 检查分侧收放与破拆，Crossfire 检查沿街和横穿。Encode 将渲染帧编码为无声视频，无变速或补帧。生成位置为 DYBALL/验证，复现请使用单独输出目录，保留原证据。
5. audit.py 使用 imageio-ffmpeg、Pillow 和 NumPy，读取样场根 baseline.csv 的 Hash、Path 两列。它们来自调整前 82 个实际文件的 SHA-256 和原绝对路径，排除 .meta。可从 Inventory.tsv 的 Before_SHA256 和 File 恢复调整前数据。此脚本按美术工作区和相邻 FPS 的实际目录关系校验固有版本，不能用后续修改反证原版。对照 GUID、文件、网格、线空间、采样帧与视频解码，输出 Proof.txt、Inventory.tsv 和 Inputs.tsv。

[调整前三件](调整前三件.zip) 只含原 Tracer 预制体、Flight 贴图和 URP 材质。还原时保留原有 .meta。三件均逐项与调整前清单核验；它们不包含其他岗位的内容。
