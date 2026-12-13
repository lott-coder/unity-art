# 《逆晓列车》战斗、敌招、机关特效

原生 Unity 2021.3 内置管线。Prefab 统一放在 `Assets/Resources/DawnRail/VFX/<名称>.prefab`，可直接序列化引用或按 `Resources.Load<GameObject>("DawnRail/VFX/" + 名称)` 取用。依赖在 `Assets/DawnRail/Art/VFX`。

根节点自带 Animation，默认自动播放。一次性件用 `Play`，常驻件用 `Loop`。根节点按米定位，+Y 向上，+Z 朝向施放方向，XY 竖面件朝相机，地面件放在地表上方 0.035 m。池化复用先 Stop 再 Play 指定片段。单次片段保留尾帧，用片长或事件回收，暂停、取消、目标死亡时由调用方同步处理。减闪时关闭有此子节点的 `Accent`，复用时恢复。主要轮廓留在其他节点。不含灯光、屏幕全屏闪白或命中判定。

### 战斗

- `ArcTrail`、`SunTrail` 在挥击时播放于腰胸位置。只有命中事件叠加 `ArcHit`、`SunHit`，被挡只出 `Block`。另有 `Hurt`、`Break`、`Finish`、`Dissolve`。
- `Swallow` 回燕、`WindStep` 风梯、`Daybreak` 破晓、`Sunset` 落日、`Dawn` 天明。施放起点落在脚底，轨迹按 +Z。
- `Parry` 放在接触点，截断弧朝镜头。`PerfectDodge` 放在离开位置。`Pursuit` 从我方指向敌方，`Switch` 记录实际穿越路径，两者长度都为 1，根节点 localScale.z 设为两端距离。追光默认 1.5 秒，强化时把 Play 的 speed 设为 1.5 / 实际秒数。

### 敌方

- `Parryable` 金菱、`Danger` 洋红叉，挂在敌人头顶，XY 面朝镜头。与地形预警分开选取。
- `Dash`、`Raven`、`Fan`、`Landing`、`Ring`、`WindLanes`、`RailSeal` 分别是直冲、信鸦声波、扇区、落地、外扩环、三风道、封轨。直线型以近端中点为原点，扇区以顶点为原点，圆形以圆心为原点。
- 每件预警共用三个 Clip 名 `Tell`（默认）、`Lock`、`Active`。预告阶段跟随，锁向事件冻结朝向，生效切换 Active。用 AnimationState.speed = clip.length / 阶段时长，或按逻辑进度采样。打断时立即回收，安全区域无填色。地面形状只作显示，命中盒由敌方程序掌握。

### 关卡

- `SideWind` 侧风、`Pendulum` 钟摆扫带同样用 Tell、Lock、Active。翻转行进方向请旋转根节点。
- `Checkpoint` 站钟存点常驻、`Saved` 存点激活、`Ticket` 票据待拾取、`Pickup` 纪念票拾取、`Power` 轨道通电。由关卡程序在场景实例上配置挂点。

### 尺寸和驱动细节

| 资源 | 原点及缩放 | 采样说明 |
| --- | --- | --- |
| Dash | 近端中点，X 为全宽，Z 为冲程 | 位移按 Active 进度。两端半圆按宽 2 m、长 8 m 烘焙，短冲或贴墙时可由敌方程序把 NearCap、FarCap 的 localScale.z 设为 4 × 全宽 / 实际长度，长度接近零时收起。只缩放整件时两端为近似椭圆 |
| Raven | 近端中点，X 为 1.44，Z 为 13 | 声环与地面波前同步向前 |
| Fan | 顶点，X、Z 同为攻击半径 | 正前方 ±60° |
| Landing | 落地点，X、Z 同为判定半径 | 边界固定，冲击由内向外 |
| Ring | 圆心，X、Z 为 5.4 | Active 以归一化时间乘 5.4 m 为中心半径，内外沿约 ±0.48 m，内径下限接近 0 |
| WindLanes | 近端中点，X 为 1、Z 为 30 | 三条中心线位于 X = −5、0、5 m，各宽 2.24 m，错位重放时平移根节点 |
| RailSeal | 近端中点，X 为 1、Z 为 30 | 左右带在 ±2.7 到 ±13 m，中央 5.4 m 不铺色，可与另一套预警同时播放 |
| SideWind | 区域中心，默认缩放 | 5.3 × 19 m 风向 +X，预告 1.2 s、锁向 0.35 s、生效 1.6 s |
| Pendulum | 区域中心，默认缩放 | 5.4 × 6 m 全带持续有效，摆线指示运动方向，生效 1.1 s |
| Checkpoint、Saved、Power | 站钟、闸门、扳杆、光桥或车铃脚底 | Checkpoint 与 Saved 互斥。Power 播放 0.69 s 后回收 |
| Ticket、Pickup | SouvenirTicket 地面根，特效已自带票面高度 | Ticket 常驻，领取后换 Pickup 播放 0.63 s |

敌招以敌方时钟的归一化进度采样，锁向片段长 0.26 s。程序拉伸预告、生效段时不必重做曲线。回燕、风梯、破晓、落日、天明在各自有效段前约 55 ms 起播，片长包含前后余量。回燕 8.5 m 往返，风梯外缘 3.6 m，破晓正前 6 m，落日 4.65 m，天明正前约 11 m。弹反 0.355 s，受伤 0.235 s，格挡 0.255 s，破势 0.48 s，终结 0.66 s。Dissolve 从死亡敌人脚底上浮 0.91 s，可与角色死亡收势叠放，回收前留足片长。

### 维护

每件由可选中的分层 MeshRenderer 和根节点 Legacy Animation 构成。每层保留独立 Mesh，颜色与笔锋由顶点色和共用的 DawnBrush.png 决定。DawnInk.mat 使用内置 Sprites/Default，深度遮挡按场景处理。改动该材质或笔触图集会影响全套，改某件应先复制材质。曲线在同名目录下的 Clips/<名称>，对应网格在 Meshes。动画绑定子节点路径，请在改名后同步重绑。完整制作源在 Unity美术/项目/逆晓列车/VFX。

