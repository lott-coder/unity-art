# 驮春记 · 霜灵与守主

2026-12-14　[Unity 六灵近景](校验/春山六灵.jpg) · [动作样片](校验/Fauna.mp4) · [Play 实战帧](校验/Battle.jpg) · [同机位返修](校验/Compare.jpg) · [源稿](源件/SpringFauna.blend)

Unity 工程在 `D:\やりたい放題\驮春记`。入口为 `Assets/Resources/SpringFauna/<资源名>.prefab`。各自的蒙皮网格与动作在 `Assets/SpringFauna/<资源名>/`，全套共用 `Hearth.mat`、`Hearth.png` 和 `Finish.png`。贴图均为 2048 方图。Hearth 存颜色，Finish 的红通道为金属度、Alpha 为光滑度。使用内置 Standard。无第三方模型、代码组件、着色器包或源稿依赖。

|编号与精设|资源名|霜壳|招式前缀|片段|全分件三角面 / 骨骼|
|---|---|---:|---|---:|---|
|1 [寒团](设定/Hantuan.jpg)|Hantuan|0|Pounce|9|22458 / 13|
|2 [雪雀](设定/Xueque.jpg)|Xueque|0|Ice|9|21894 / 11|
|3 [壳獾](设定/Keguan.jpg)|Keguan|1|Charge|12|43462 / 25|
|4 [石背狛](设定/Shibei.jpg)|Shibei|2|Charge、Shock|17|101398 / 25|
|5 [断线鸢](设定/Duanxian.jpg)|Duanxian|3|Ice1、Ice2、Ice3、Dive|25|72066 / 12|
|6 [霜冠鹿](设定/Shuangguan.jpg)|Shuangguan|4|Charge、Shock、Pounce1、Pounce2、FrostRing|30|125488 / 25|

面数统计包含互斥分件。三位守主保留了近景分件，本批未制作多级 LOD。每只可独立拖入 Unity 播放。按米制作，根缩放 1，Unity +Z 向前，+Y 向上，飞行类根取地面投影。逻辑根控制朝向和水平位移，片内表现跳高与身体惯性。受击、施法挂点分别为 `Impact/Pivot/Body/FX_Hit` 和 `Impact/Pivot/Body/Head/FX_Cast`。地面落点、作用范围和时间由战斗数据决定。

## 按当前战斗驱动取片

- 根组件为 Legacy Animation，默认循环 Idle。程序按当前 `FaunaActor` 的方式停自动播放，依照进度采样。Move 表现接近。30 fps，从 0 帧开始，[各片时长](校验/Final.csv)取 frames 除以 30。壳獾 18 帧走 1.05 米、狛 24 帧走 1.96 米、鹿 26 帧走约 2.123 米。标称 1.75、2.45、2.45 米每秒。寒团为 18 帧小跳。转身、推挤和遇阻时仍需看真实位移。
- 每招依次接 `_Track`、`_Lock`、`_Strike`、`_Recover`。锁定后不再追身。震圈在锁定末段砸掌，落冰在锁定末段压翼。沿用逻辑的 Striking 入口判定，片上无伤害事件。鸢三拍和鹿两扑均按 Beat 加 1 取片。多拍招式上一拍直接由 Strike 接下一拍 Track，最后一拍结束才收势。
- 使用 `Shell_1` 至 `Shell_N` 显示剩余层数。同一角色中前 N 组有效。带壳受击叠加 Flinch，只写 Impact，片末归零。Hit 是独立全身受击，保留给允许替换主动作的场合。击破时切 Break，接 Exposed 循环，露出结束接 Wake。Break 及 Exposed 隐去壳，Wake 重新显壳。中断时由程序取消剩余攻击与预警。
- 鹿以 Crack 转段，原 `AntlerFrost` 切至 `Cracked`，两组均与春枝本体分离。破壳保留当前角相，净化时去掉冰角。半血与破壳同时发生时以程序实际阶段为准。
- 小霜灵以 Dissolve 收缩消散。三位守主以 Purify 抬身、放开尾绸或舒展花枝，显出 Spring，并在 Free 中保持。当前战斗代码在 Purify 结束时销毁现有实例。如需要在胜利场景持续停留，可单独挂同一 Prefab 播放 Free。重用同一实例时恢复壳层、初始角相、隐藏 Spring 和复位 Impact。

## 续作和验证

[精设与近景](设定/)由离线曲线、材质分层和投影绘制，比例草图已由六份精设取代。[粗模叠图](校验/block.jpg)和[实模多视角](校验/final.jpg)用同组视图。Blender 5.2.5 LTS 的 [SpringFauna.blend](源件/SpringFauna.blend) 打包了 18 张正侧背图、两张材质图。每只独立集合，Guides 默认隐藏。每套骨架有一条带命名姿势标记的动作库，分段留有间隔，选对应标记编辑。Blender 以 +Y 为前，+Z 为上。显隐分件的切换在 Unity 动作和驱动中实现，Blender 内用集合中的分件单独对照。角色采用分件刚性权重、关节叠合和独立足骨。离线曲线与批处理在[工序](工序/)，不放进目标项目。人工修改 .blend 后应同步维护导出数据，勿从初始曲线直接覆盖修订稿。

[Unity 单件](校验/Unity/)包含观察角、侧视、局部、游戏视距和还春对照。样片为逐帧 BakeMesh 后制作的原地动作对照，时间按单片标称帧率，只示意片间切换。实战帧来自同版本隔离样场内的项目战斗组件，玩家和预警为采样时的工程状态。详见[交付记录](../../../../change/驮春记/霜灵与守主/2026-12-14-六灵模型与动作.md)。
