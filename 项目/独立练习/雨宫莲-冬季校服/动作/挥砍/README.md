# 夜棘 · 雨宫莲双手剑斜劈

[剑模展示](预览/Nightthorn.jpg)　·　[原速与半速](预览/Ren_Slash.mp4)　·　[逐帧查看](逐帧查看.html)　·　[关键姿势](预览/Keyframes.jpg)　·　[完整 Unity 包](交付/Ren_Slash.unitypackage)

## 双手剑

![夜棘正面、斜侧面和护手细节](预览/Nightthorn.jpg)

先制作剑模，再按握柄调整角色双手。夜棘采用银灰双刃、深色剑槽、黑钢护手与暗红交叉缠带。全长 1.371 米，护手跨度 0.334 米，轴心位于握柄中段。右手握点在轴心向剑尖 6 厘米处，左手在轴心向柄尾 6.7 厘米处。

- [独立 Blender 源件](夜棘/Nightthorn.blend)有按剑身、护手、嵌石、握柄等划分的顶点组，+Z 指向剑尖，+X 沿护手。[FBX](夜棘/Nightthorn.fbx)和 [GLB](夜棘/Nightthorn.glb)均为完整道具，6,444 个三角面，12 个分色材质，使用程序外制作的实际网格，无外部贴图依赖。基础 UV 有重叠，未作独占烘焙布局。[导回记录](验证/SwordCheck.json)
- [武器 Unity 包](夜棘/Nightthorn.unitypackage)含 `Assets/RenSlash/Nightthorn.prefab`、网格、材质及 Steel 着色器。内置管线使用顶点色和单材质呈现剑身分色，剑尖朝本地 +Y。完整角色包已包含同一把剑，无需重复导入。

## 挥砍练习

![持剑到收剑的八个姿势](预览/Keyframes.jpg)

按右手在前、左手在后的分握方式，从角色右肩上方斜劈到左侧。后腿承重，右脚上步落稳，躯干转向，双肘带剑出刃，再顺势收剑退回。一个完整循环 1.60 秒。视频在 0、3.2、6.4、8.0 秒分别切到右前方、左前方、斜后方和双手跟拍，9.6 秒起为半速侧前方复看。角色与剑由 Unity 编辑器按固定时间采样，地面、接触阴影与轨迹为离线合成。

离线页按空格播放，左右方向键逐帧。第 33 帧复查高位蓄势，第 37 帧看右脚落地，第 44 帧看双手带剑穿过身前。三个固定机位可显示剑尖轨迹，标记覆盖第 30–60 帧。跟拍用于查看握姿。以上帧号按 60 fps 从 0 算起，未配置伤害事件。

| 用途 | 文件和依赖 |
| --- | --- |
| Unity 播放 | [完整包](交付/Ren_Slash.unitypackage)适用 Unity 2021.3.53f1 内置管线。将 `Assets/RenSlash/Ren_Slash.prefab` 拖进有相机、方向光的场景。Generic 单状态控制器循环播放，关闭 Apply Root Motion。右脚上步后退回，根节点保持原位。 |
| 单独取片 | [Ren_Slash.anim](交付/Ren_Slash.anim)与包内相同，以 120 Hz 烘焙。需要配套骨架、手指、衣摆校正和右手挂剑。单独的片段不包含模型。请保留本版外套形态键，旧走路版在大幅移重时可能露出裤腿。 |
| 修改动作 | [Blender 源件](交付/Ren_Slash.blend)使用 5.2.5，内嵌四张角色贴图，时间线 60 fps，每半帧设键。第 1–96 帧播放，第 97 帧是重复闭合姿势。开启叠加显示，选 Rig 编辑。剑固定在 Hand.R 骨上，左手已烘焙，手动修改剑路后须同步复查左手。 |
| 通用查看 | [持剑动作 GLB](交付/Ren_Slash.glb)内嵌武器和基础材质，保留 58 根骨、23 个形态键及单段动作。[挂点记录](验证/socket.json)为 glTF 的 Hand.R 局部坐标与 xyzw 四元数。Unity 的坐标转换已在预制体中处理。 |

## 返修和验证

第一轮随挥时左肘抬得过高，已调整肘部方向与向前伸展的距离。重排手指，避免拇指与中指交叉。加大左侧衣摆横向余量。按每秒 240 次采样，关键帧加密前左手握点在第 41.5 帧最大偏移约 1.78 毫米，加密后最大 0.44 毫米。握点表示各自手骨上的固定局部参考点，允许手指接触缠带。

- [握点与接地](验证/Contact.json)及[逐时刻明细](验证/Swing.csv)覆盖含闭合点的 385 次采样。鞋底最低约低于地面 0.135 毫米，剑尖最低约高于地面 0.52 米。表中位置为 Blender 米制世界坐标，握点误差用毫米。所查手指非相邻面、双袖之间、外套与裤腿、剑与头脸及衣身、护手和柄尾与手部未检出交叉。未将剑柄和手指的贴合当作无接触要求，衣物内层及袖窿原有叠面仍保留。
- [Blender 与 GLB 回读](验证/Readback.json)逐点检查 193 个姿势。完整包已在空工程复导，[Unity 记录](验证/Unity.txt)含控制器三圈及[单片两圈](验证/Unity.csv)的骨骼和剑尖对照。仅验证这次单人空挥，未验证敌方受力、命中停顿、战斗切换、Humanoid 重定向或游戏内实机帧率。

## 参考与使用范围

核查 0 A.D. 提交 `61a3b9507d974084e6badb88a0826bd89a6d5b8b` 的 [Maur 长剑](https://github.com/0ad/0ad/blob/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/meshes/props/maur_long_sword.dae)、[Celt 宽剑](https://github.com/0ad/0ad/blob/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/meshes/props/broadsword_celt.dae)、[三段双手剑动作](https://github.com/0ad/0ad/tree/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/animation/biped/infantry/swordsman)和[播放配置](https://github.com/0ad/0ad/blob/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/variants/biped/base_swordsman_2hand_ready.xml)。[原件哈希](验证/参考哈希.txt)对应本次只读分析。三段 DAE 原片时长约 1.25、1.67、3.13 秒，XML 事件均标在 0.5。只比较武器比例与动作节奏，未移植网格、曲线或事件。镜头与角色比例不同，缺少针对同风格近景双手分握的多人评审依据，未判定质量对标通过。

角色沿用[用户立绘](../../设计/01_用户提供.png)、[R11 角色](../../R11/README.md)与[走路 R02 绑定源件](../走路/R02/README.md)。剑与动作是本次新作。角色和立绘权利归原权利人，组合成品仅供个人训练，不附商用或公开分发许可。
