# 驮春记 · 青禾与三位镇民

**青禾倒地已返修**　[修订视频](复核/倒地返修/Down.mp4) · [落地前后对照](复核/倒地返修/落地对照.jpg) · [复验记录](复核/倒地返修/Readback.txt) · [变动哈希](复核/倒地返修/Manifest.json)。下方 45.63 秒合集保留首版，Down 以修订视频及工程文件为准。

[四人实模](预览/final38.png) · [归还春种近景](预览/handover.png) · [Unity 原速采样 45.63 秒](预览/SpringCast.mp4) · [Unity 信物与镇民](预览/镇民与信物.jpg) · [Unity 交种和两态](预览/交种.jpg) · [探索与战斗](预览/探索与战斗.jpg)

## Unity 入口

工程 `D:\やりたい放題\驮春记`，Unity 2021.3.53f1 内置管线、线性空间。以下条目均在 `Assets/Resources/SpringCast/`，从 Resources 取时用 `SpringCast/名称`，保留大小写。另有 `Assets/SpringCast/` 的 7 份 FBX、4 个 Animator Controller、30 个可编辑 .anim、1 张 2048² BC7 色彩图和 4 个 Standard 材质。依赖与 .meta 需一起保留。无外部下载资源或运行时绘图依赖。

| 名称 | 用途 | 造型与绑定 |
| --- | --- | --- |
| Qinghe | 23 岁守种人，脚底原点，前向 +Z | 46 根骨骼。手指两级、腕、眉、下唇、背匣与围巾有独立控制。短袄层叠，深色空槽留杏花钉，带种时可见嫩黄杏核及两叶。 |
| Lipo | 梨婆 | 44 骨，暖灰银髻、笑眼、偏宽腰身、磨痕围裙和叠盏。UseBowl 托住旧碗拭洗。 |
| Aling | 阿绫 | 44 骨，双髻、线轴和交叉竹篾。UseKite 抬起燕尾筝试风。 |
| Shuo | 朔 | 44 骨，高个、星帽、铜镜框、卷图。UseAstrolabe 双手转盘读星。 |
| ChippedBowl / SwallowKite / BrassAstrolabe | 缺口碗、燕尾筝、铜星盘 | 独立物件根节点旋转归零、缩放 1，轴向修正在 Keepsake 子节点。缺口直接改变碗沿轮廓。镇民演出使用同造型的手持网格，不用再挂一件。 |

## 动作与交接

根级 Generic Animator，关闭根运动。控制器 Base Layer 的状态名如下，默认进 Idle。程序按名选片和决定移动、归一化进度、混合、判定与中断。无自动连招和强制回站。足底、视线和指腹都是表演参照。花枝、命中、破壳和地面花田归特效，控件和数值均不在本交付范围。

| 角色 | 状态 |
| --- | --- |
| 四人 | Idle、Talk 循环 |
| 仅青禾 · 探索 | Walk、Run 循环，TurnL、TurnR、PickUp、Plant |
| 青禾 · 拂花 | Brush1 右掌试探、Brush2 换侧横拂、Brush3 双掌舒展。重心和张幅区分末段，均不含壳裂演出。视觉发力约在归一化 0.31。 |
| 青禾 · 战斗 | DropSeed、Recall、Dodge、DodgeL、DodgeR、Drink、Hit、Down、Victory |
| 青禾 · 结局 | ReturnSeed，3.2 秒。第 24 帧背种切到手持，第 92 帧掌中种消失，末段停在交付姿势。此片只供结局实例。 |
| 梨婆、阿绫、朔 | UseBowl、UseKite、UseAstrolabe 各自 2.8 秒循环 |

- 战斗角色根下的 `SeedCarried` 是可见种子与叶子。随身显，落地隐。切换后 `Casket` 始终保留。按现行 CombatView 先采样角色，再按战斗状态设显隐。结局片有独立的收种曲线。复用结局实例回普通流程时需重置此节点。
- `Qinghe_Rig/Root/Hips/Chest/Arm.R/Fore.R/Hand.R` 下可找到 PalmBud 和 Tea。右掌芽体 Sprout 用于 Plant、DropSeed、Recall、Victory，HandProp 是饮茶碗，Offering 是最后一颗种，FinalSeed 骨位于 Chest 下。其余片段都显式收起这三类手持件。镇民 HandProp 节点带 Blender 数字后缀，由自己的 Use 片段控制。
- [源片时基](源件/Acting.json)按 30 fps，源帧从 1 开始，Unity 单片相对帧从 0 开始。原片 Walk 1 秒，Run 14 个帧间隔。直线参考为 1.32 与 6.2 米每秒。拂花三段 10、10、16 个帧间隔，短闪 9 个，回春 12 个。程序用归一化时间重采样，实际出招 0.34、0.34、0.52 秒和短闪 0.28 秒不等于原片长度。
- 交付时读到 CombatActor 用 Run 和 Idle 处理自由移动，生命耗尽直接取 Down 约 99% 的姿势。World/TownCast 按交付状态切换 Use 片和交谈，结局创建青禾播放 ReturnSeed。当前驱动未必覆盖 Walk、Turn、PickUp、Victory 及完整跌倒过程。这里仅描述读到的入口，未修改程序。

## 源件与证据

[SpringCast.blend](源件/SpringCast.blend) 使用 Blender 5.2.5 LTS。分角色集合、材质和可编辑骨架，+Z 向上、−Y 朝前。双击角色动作按 [Acting.json](源件/Acting.json) 区间编辑，青禾时间线有片段标记。图集已打包，另附[独立原图](源件/MountainDyes.png)。信物独立集合摆在前排。动作按帧烘焙，手持件另有源稿显隐曲线。FBX 回写后要保留原 .meta、材质映射、控制器与独立 .anim 的显隐曲线。

初期轮廓稿仅作比例试验。收到精细度反馈后，以已完成的局部试模为底，重做[青禾](定稿/01_Qinghe.png)、[梨婆](定稿/02_Lipo.png)、[阿绫](定稿/03_Aling.png)、[朔](定稿/04_Shuo.png)和[归种细部](定稿/05_归种.png)设定，再按图修袖子、手指、围巾、衣褶、背带和扣舌。[正侧背对照](复核/多视图对照.jpg)中设定展臂和成品落肩待机的差异属姿势调整。

[副本动画记录](复核/动画采样.txt) · [装配记录](复核/Audit.txt) · [走跑与中断](../../../../knowledge/驮春记/青禾动作复核.md) · [工程资产清单](复核/Manifest.json)

视频为编辑器内实际 Prefab 的 Animator 逐帧采样，采样顶点来自动画驱动后的蒙皮。短闪背影和归种近景换过机位，按原片帧率编码，不包含程序控制位移和实战特效。角色总三角面统计包含可隐藏手持件，青禾 135652，梨婆 103374，阿绫 118958，朔 119738。近景优先，无 LOD 或整机性能结论。嘴部表演为眉眼和下唇配合头身节奏，未做逐字口型。修订后倒地 99% 与末帧最低点距基准面约 0.34 毫米，斜坡待实景复验。
