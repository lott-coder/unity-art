# 王陵界面原件与复验

正式件在目标工程 `D:/やりたい放題/类魂游戏/Assets/Procession/Resources/Procession/UI`。继续制作直接复制成品和对应 .meta 到隔离工坊，保留序列化引用。[接入表](../接入.md) · [验收](../Proof/Checks.txt) · [依赖与旧对象核对](../Proof/Inspection.txt) · [成品和源件哈希](../Proof/SHA256.txt)。

## 原件

- [LastBell.cjs](LastBell.cjs) 自绘矢量路径与明暗层。Node 配合 @resvg/resvg-js 2.6.2，参数给独立输出目录。LastCity 和 LastSea 为两幅 2 倍图，LastHigh、LastLow、LastDry、LastCrash 和 LastEnemyStar 为状态图。单钟 LastBell 为早期备选，成品没有使用，未送入工程。字体、画像、按钮与九切来自[同项目首章](../../Source/README.md)。修改后的 Procession Serif 和原 SIL OFL 授权保留在 UI/Type。
- [ParishBefore.prefab.txt](ParishBefore.prefab.txt) 为本次修改前逐字节备份。已有页面保留旧标识。[Toll.cs](Toll.cs) 是只在隔离工坊使用的增量装配原件，引用首章 Bind.cs 的原生 uGUI 组件和动画函数。AddToll 仅用于从首章干净副本首次装配。ConstrainCaptions 为本轮局部复修。制作脚本和检查脚本均不随正式工程分发。

## 复验

1. Unity 2021.3.53f1、Built-in、Gamma、uGUI 1.0。独立工坊下把正式 UI 连同 .meta 放在 Assets/Resources/Procession/UI，复制首章 Bind.cs、Sample.cs、Readability.cs 与本目录 Toll.cs、[TollTests.cs](TollTests.cs) 至工坊 Assets/Editor。Notes.json 取自工程 Tables/Pall/Generated/Json/tbinscription.json，置于工坊根。只在隔离工坊测试。
2. PALL_BG 指向环境岗墓河与日棺/Review/River_23.jpg。同目录另用 02、12、14、15、18、21、25、27。PALL_OUT 指向空白证据目录。正常复验不设 PALL_CAP。PALL_REEL 为 1 时另在工坊同级 BellReel 输出 420 张采样帧。以后台 batchmode 和 forgetProjectPath 执行 Bind.VerifyToll，保留图形设备。采样使用等效 Expand 的世界空间画布，原生组件渲染后再验命中。底图为环境岗渲染，未包含战斗驱动。
3. 按每秒 30 帧将 B%03d.jpg 编成 H.264 yuv420p、CRF 16 的 LastBell.mp4。提供同级 Proof 目录，[Review.cjs](Review.cjs) 接收帧目录，用 playwright-core 与无头 Edge 作接触印样和静音原速回读。片长 14 秒，演示比较、留钟取消、送海确认、跳过、回游页与重开取消。没有播放完整正片。[正式件重采与原片校验](../Proof/Readback.txt)。
4. [Inspect.py](Inspect.py) 接收目标工程根目录，使用 fontTools 和项目原有 uGUI 包检查哈希、引用、字体、层级路径和原标识。用首章 Proof/SHA256.txt 作基线。哈希清单按验收时的版本生成，后续合法更新需换对应基线。程序与环境原件快照在[来源表](../Proof/Sources.txt)。
