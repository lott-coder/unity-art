# 逆晓列车 · 空中铁道和车站环境

交付版本为 Unity 2021.3.29f1 内置渲染管线。资产根目录是 `Assets/DawnRail/Art/Environment`，关卡装配从 `Prefabs/<名称>.prefab` 拖入。35 个 Prefab 使用原生 Transform、MeshRenderer、MeshFilter、BoxCollider 和可选 Animation。所有引用都是 Unity 序列化引用，不依赖运行时生成器、外部素材或个人目录。

## 坐标与组合

1 单位为 1 米，局部 +Z 沿路线前进、+Y 向上，默认等比 1。路面根节点在可走面中心，地面 Y = 0。以两个模块长度之和的一半作为相邻中心间距即可无缝对接，跳跃缺口在此基础上外加。沿 X 放置时绕 Y 转 90°。角色高约 1.7 米。

| 共用件 | 可走宽 × 长或尺寸 | 装配方式 |
| --- | --- | --- |
| TrainRoof | 6 × 16 m | 车厢与车顶分件。轨面比车顶低 4.8 m |
| Coupler | 4 × 2 m | 两端接车顶，低索在两侧 |
| Skywalk | 5 × 10 m | 平直栈桥，挡边另配 |
| ForkPad | 7 × 6 m | 两侧斜向引导，可搭风台、车票或站钟 |
| Arena | 20 × 20 m | 站台主战区，中心罗盘与四向出入口 |
| BossArena | 30 × 30 m | 日轮地绘与向下展开的外沿铜翼，外沿不计入走面 |
| Guardrail | 沿 Z 长 5 m | 自带 Railing 碰撞，沿边界摆放，不要横堵出口 |
| Rail | 沿 Z 长 10 m | 单段双轨，无行走碰撞 |
| Cab | 驾驶室 | 配 SkyHarbor，镜头局部 (0, 1.62, -2.2)，欧拉角 (6, 0, 0)，垂直视野 57°。Body、Console、Controls、Dispatcher 和 Pilot 分别管理室内、仪表、操纵轮、线路板和窗外车头 |

走面使用 Floor 子节点独立碰撞，彩绘、铆钉和灯带不额外挡脚。地标、天穹和互动件外观默认让出玩家和镜头的通道。由关卡程序控制玩家接近范围和机关逻辑。

## 六站地标与天穹

四个天穹均为内向球面，半径 328 m，使用 Unlit/Texture。置于关卡中点，建议远裁面 600 m 以上，正式镜头为 1000 m。每个视区只显示一套。太阳位于局部 +Z，主线终点的 SkyCorona 和 SkySunrise 共享位置与朝向。

| 车站 | 资产 | 视线与路径 |
| --- | --- | --- |
| 01 灯港始发 | SkyHarbor、NightMarket、HarborArch | 水面与灯市置于线路外下方，红漆门框主线，回看可见灯船和塔楼。Body、Arcades、Wharf 可分别调整 |
| 02 断桥折返 | BrokenRail、StagSignal | 折断的一端朝 +Z，鹿角信号塔立在桥头外侧，标出首领场入口 |
| 03 云腹货场 | SkyCloud、FreightRack、Suitcases | 高架货柜在场外，软箱沿车厢边摆放，风台指向货架侧支线 |
| 04 风眼高架 | WindVane、WindRail、SkyIsland、CloudBank | 叶轮横越两路之间的视线，风轨朝 +Z 延伸，浮岛灯塔和云层留在桥下远处 |
| 05 倒时回廊 | SkyCorona、ReverseDial、RibArch | 双面表盘向路线，肋拱对准光桥出口。表盘朝关卡主要观测侧作逆时针运动 |
| 06 零点天门 | SolarFurnace、HeavenGate、SkySunrise | 太阳炉在支线外侧。天门保持中央镂空，让列车铃与日轮对齐，日出时只切换天穹 |

## 机关与活动件

| Prefab | 可绑定节点与状态 |
| --- | --- |
| CheckpointClock | 根在脚底，站钟双面可读。触发区与复活位置由关卡定义 |
| SwitchLever | Handle 已在支轴上，绕局部 X 正转 65° 扳下 |
| ShutterGate | Left、Right 各向外平移 3 m。单独使用时两扇各带 Barrier。正式路线禁用两处子碰撞，由关卡根部统一控制通行 |
| SouvenirTicket | 根节点落地，票面中心高 1.18 m，正反两面均有印花，根可绕 Y 转动和小幅浮动 |
| WindPad | 叠放在已有走面，Rotor 绕局部 Y 转动。跳跃冲量由程序提供 |
| LightBridge | 可走宽 4 m，长 10 m。Span 同时承载网格和 Floor，关闭 Span 时关闭通行 |
| FinishBell | Bell 在悬点绕局部 X 摆动，正式驱动角 18° |
| StationLamp | On、Off 互斥，默认断电。通电切换灯罩和底环，不产生额外实时光源 |

**正式路线的旋转由 TrackSignals 统一驱动。** WindVane/Rotor、WindPad/Rotor、ReverseDial/Hands、ReverseDial/Escapement、SolarFurnace/Heliostats 各带一段独立可编辑的循环动画，默认关闭 Animation 组件和自动播放。单件预览可在 Animation 窗口选取 Motion 中同名剪辑。接入其它场景时只使用一种驱动。保留表针和齿环的原始局部旋转。WindVane/Arrow 可另绕局部 Y 调整风向。

## 依赖与验收

- Models 中 35 个 FBX 为几何源，运行时使用 Prefab 上绑定的独立材质。Materials 中 NX_Enamel 使用 Standard，引用 2048 × 2048 的 NX_Enamel 和 NX_Incandescence。另有四套 4096 × 2048 天穹。移动时保留 .meta 和子网格名称。
- 全部模型、纹样、车漆、云海、港城和天体图由本次美术离线原创。Blender 5.1.1 源文件、导出件、绘制参数、验收截图及复查工具存放在 `D:\Learning\Unity\Unity美术\项目\逆晓列车\Environment`。预警与技能特效由特效岗交付。
- Unity 2021.3.29f1 的 ParrelSync 副本 3DTest_clone_1 中，两项 Play Mode 用例均通过。加载本次 35 个 Prefab 和关卡程序的 6 个 Station 预制件，核对引用、尺寸、可走面、闸门、扳杆、亮灯、车票、光桥、车铃与旋转响应。用 1920 × 1080 镜头抽查驾驶室、六站、回看和日出。验收范围为环境及机关，未覆盖玩家完整战斗通关、所有自由镜头角度或整机性能。

