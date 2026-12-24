# 拳风与刀光

2026-12-22　2D 特效独立练习　[10 秒样片](拳风与刀光.mp4)　[逐帧查看](逐帧查看.html)　[实时刀尖实录](验证/实时刀尖.mp4)　[Unity 包](InkArc.unitypackage)

![第 29 帧](拳风与刀光.png)

前 4 秒是 Unity Play 两轮，后 6 秒把第 12–101 帧放到四分之一速。无声。逐帧页用同目录的 PNG 离线合成，可以切换浅色底、单看特效、关掉星芒和显示刀尖。用左右键看第 27、29、37、77、78 帧。帧号从零起算，每秒 60 帧。

## 选用与装配

在 Unity 2021.3.53f1 Built-in、Gamma、16∶9 下导入包，打开 `Assets/InkArc/Showcase.unity` 后播放。场景使用正交相机、原生 SpriteRenderer 和 Animator。另一场景 `LiveTip.unity` 可看实时拖尾。导入前检查同路径的自有改动。所有资源位于 `Assets/InkArc/`，无运行脚本、外部包或全局后处理依赖。

| 需要的效果 | 入口 | 用法与范围 |
| --- | --- | --- |
| 拳风 | `Gale.prefab` | 两次挥拳，后层 Air 从袖口压到拳峰，前层 Curl 绕过腕部。拳停后气环继续前移并裂开。Fist 是演示手臂。Air 和 Curl 的时间及坐标与本段出拳成套，顺序分别为 0 和 20，手臂为 10 |
| 宽幅刀光 | `MoonCut.prefab` | 下劈、反挑与 Arc 透明帧由 TwinSlash 同步驱动。每个时间点从 Heel 取到 Tip，向前回查最多 12 帧。第 19、69 帧建立第一对点，第 20–34、70–84 帧有新弧。停发后余迹留在扫过的位置。固定根，换剑路或改长度需重新采样 |
| 跟随任意刀尖的细拖尾 | `TipWake.prefab` | 挂在实际刀尖，位置归零，局部 +X 指向刀尖，+Y 朝刀背一侧。主 TrailRenderer 直接跟刀尖，Wash 向刃根退 0.56 单位，偏移 Y 为 −0.048。短刀要调小内层偏移和带宽。用出刀窗口同时控制两条 Emitting，Glint 另控缩放。单独拖入默认常开 |
| 参考挂法 | `FreeCut.prefab` | 打开 `Saber/Tip/TipWake` 查看挂载，LiveSwing 示范用动画曲线控制。细线保留 0.165 秒，内层 0.122 秒。高速转弯可见折角，宽面用上面的 MoonCut。[上下对比](验证/刀尖对照.jpg)上排为烘焙宽弧，下排为实时细线 |

同一段里不要把已包含握点位移的整套演示挂到另一个运动的手上。角色根运动、换武器、瞬移、打断与对象池复用时，由接入方在最终姿势后处理窗口及清空旧轨迹。实时样例仅验证本次两条剑路与原速播放。

## 验证

- 1920 × 1080、正交高度 10.8、Intel UHD Graphics 730。空工程复导检查了[两场景的 197 项依赖](验证/Dependencies.txt)。包内 184 张 PNG 与外部文件逐一比对一致。整套按原尺寸 RGBA32 无 mip 约 330.5 MiB，含两次动作、背景与道具。为画质复查保留原尺寸，未做移动端压缩与实战预算验证。
- [初稿](验证/初稿.png)在蓄力端留有平头，拳风过于完整。改为按扫过时间收尖，先让气环局部断开，再退掉亮度。[退场](验证/Full037.png)和[反挑](验证/Full078.png)可看修订表现。初稿和终稿的背景也不同。
- [单变量对照](验证/错帧与同步.png)只让左图刀光晚一帧，两图均关星芒。第 27 帧相邻刀尖相距 106.37 px。右图保持同步。另看 Unity 第 27 帧[开弧](验证/Edge27.png)与[关弧](验证/Base27.png)，反挑第 77 帧[开弧](验证/Edge77.png)与[关弧](验证/Base77.png)。
- [定点 120 帧](验证/Seek.csv)和[原速 244 次更新](验证/Play.csv)按 Animator 实际相位核对 Air、Curl、Arc 和刀具挂点。换帧无错配，刀尖投影与源表最大差 0.000218 px。该数值只表示坐标同步。[关星芒后逐帧开关 Arc](验证/Edge.csv)，两次主挥的 30 帧在刀尖 14 px 内均有通道差大于 35 的像素，最少 159 个。第 46 和 95 帧右侧差异归零。停发初期刀尖附近仍能看见旧迹。
- [实时采样](验证/Tip.csv)在 244 次更新中有 64 次处于发射窗口。关闭发射后仍能读到 TrailRenderer 顶点，结合实际渲染确认回收没有新长弧。[暂停与跳转](验证/Results.txt)中第 29 帧定格、暂停 0.3 秒、跳走后回到此帧同图。第 54 帧开关弧同图。未接入具体游戏、角色混合动作或命中逻辑。

## 源件与复做

- [拳套与手臂](源件/Fist.svg)、[弯刀](源件/Saber.svg)、[特效笔触与动作曲线](源件/paint.py)、[山景与题字排版](源件/stage.py)为本练习制作。题字用 [Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng)，按 [OFL 1.1](https://github.com/google/fonts/blob/main/ofl/mashanzheng/OFL.txt)使用，成片和背景只有栅格字形。外部游戏素材与实现均未移入。
- [透明帧](透明帧/)内的 Air 与 Curl 各 64 张，Arc 共 51 张，另有星芒、刀、拳、画面底图和实时拖尾笔刷。裁切 PNG 须按 [Sprites.csv](透明帧/Sprites.csv) 恢复，left 和 top 从各自 960 × 1080 半屏左上角算，Unity 支点从裁切图左下角算。[Poses.csv](透明帧/Poses.csv)的角度顺时针为正，最后一行为循环闭合。
- 离线环境为 Python 3.12、Pillow、NumPy、SciPy、skia-python、resvg-py、imageio-ffmpeg。重做时在新副本运行 `stage.py 字体文件路径`、`paint.py export` 和 `viewer.py`。仅改笔触时沿用已交付 Stage.png。生成工具留在源件目录。
- 仅在独立临时工程制包。将两个 CSV 放在工程父目录，同级另建 Frames。采用[模块清单](源件/manifest.json)，将 [InkImport](源件/InkImport.cs) 和 [InkBake](源件/InkBake.cs) 放进该空工程 Assets/Editor，再按原目录复制 PNG 到 Assets/InkArc/Art，执行 `InkBake.Build`。导入包后在验证副本单独放入 [InkReview](源件/InkReview.cs)，依次分进程运行 `InkReview.Check`、`InkReview.Tip` 和 `InkReview.Showcase`。后两项自行结束进程。用 [measure.py](源件/measure.py) 和 [reel.py](源件/reel.py) 读取 Frames 路径复算和编码。包内只含已装配成品。

## 参考筛选

[原件摘要](验证/Refs.sha256)按本次读取内容计算。技术研究与练习结果分开记录。

- Veloren 合入版本 31062c37 的 [alpha.rs](https://github.com/veloren/veloren/blob/31062c3761a0f37c4501abf998b8d86f9097acf9/voxygen/anim/src/character/alpha.rs#L50-L58)、[武器两端](https://github.com/veloren/veloren/blob/31062c3761a0f37c4501abf998b8d86f9097acf9/voxygen/src/scene/figure/mod.rs#L6446-L6472)、[旧段收窄](https://github.com/veloren/veloren/blob/31062c3761a0f37c4501abf998b8d86f9097acf9/voxygen/src/scene/trail.rs#L78-L123)对应出刀、世界点与历史收尾。复核了 [Imbris 评审](https://gitlab.com/veloren/veloren/-/merge_requests/3143#note_856296847)和[作者修正](https://gitlab.com/veloren/veloren/-/merge_requests/3143#note_859490602)，覆盖三维遮挡。另查 [tModLoader 的挥砍样例](https://github.com/tModLoader/tModLoader/blob/1.4.4/ExampleMod/Content/Projectiles/ExampleSwingingEnergySwordProjectile.cs#L69-L72)中按方向和时间旋转的做法，缺实际弯刀两端与本画风的评审。
- 《破碎的像素地牢》f04c9b09 的 [Shockwave](https://github.com/00-Evan/shattered-pixel-dungeon/blob/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/actors/hero/abilities/warrior/Shockwave.java#L91-L107)和 [FORCE_CONE](https://github.com/00-Evan/shattered-pixel-dungeon/blob/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/effects/MagicMissile.java#L232-L235)从扇面分发粒子。俯视像素冲击与本次横视包裹拳风有别。两项均缺同条件画风和多人评审证据，保留为实现研究，未判定整体画质对标通过。
