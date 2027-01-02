# 刃上余红 · 喷溅原件与证据

## 原件

美术工具以 Unity 2021.3.29f1 在本岗隔离项目 D:/tmp/QX_CombatFX_01a2bfd1 中使用。原始可编辑游戏件位于 D:/Learning/Unity/群星/Assets/Game/Content/MeleeFX。运行工程只使用预制体、网格、材质与着色器。其余代码存放在美术工作区。

- [首轮工坊说明](../../源件/README.md)的 Forge、Bench 及其依赖仍适用。将本目录 [Claret.cs](Claret.cs)、[Ruby.cs](Ruby.cs)、[ReadMotion.cs](ReadMotion.cs)放入隔离副本的 Assets/Editor。不得放进游戏工程或共享副本。将 [QXM_Claret.shader](QXM_Claret.shader) 放在隔离项目相同资源路径。液体片有正背两面与卷边，UV 第一坐标控制色差，第二坐标保留厚度与断裂阈值。小滴是独立网格粒子，颜色蓝通道控制薄片的消退时刻。
- [stage.py](stage.py)只从主工程向本岗隔离副本读取同版角色、天空、高原、公共动作和原甲屑。代码首个命令行参数均为上述隔离项目根，使用 Python 3.11 或以上，参数 -B -X utf8。此次[样场清单](../复验/拍摄清单.sha256)保留当时的 40 与 22 段人物数据。后续动作已切换，当前实战信息看[新动作清单](../复验/新动作/原件.sha256)。
- 只在隔离副本中调用 Forge.Spill 来保存原件。Bench.RubyFinal 可以只读回既有件。另取同版 DuelCamera、ImpactPose、ImpactProfile 作为独立试场工具依赖。独立试场按原先抽样姿势看遮挡和离体，不替代新动作运行验证。[deliver.py](deliver.py) 默认核对主工程，最后一个参数 install 才按当前目录授权清单替换。多岗并行时须先核对指纹，不能覆盖后续改动。
- [check_clone.py](check_clone.py) 经主工程原有的空闲副本锁和 Pipeline CLI 运行 [Inspect.cs.txt](Inspect.cs.txt)。先核实 Assets、ProjectSettings 与主工程联接。只检查既有资产和实际渲染，不修改游戏、包、场景或主实例。

## 实战

后台副本用主工程已有的 Starter.Tests.MeleeFXTests.LockedCutsThrowOnceAlongTheActualEdgeAtNormalSpeed，设置 MELEE_BLOOD_RECORD=1 后由原测试逐帧读取真实相机。使用 UnityTools.ps1 的 unity-test、Starter.PlayMode，最终批次筛选 Starter.Tests.MeleeFXTests 全组。录制时将输出路径指定到隔离项目根下的 wake/各次目录，置于 Assets 以外。保持一次战斗步只读取一次画面。录像未添加外部作品片段或配音。

1. [record.py](record.py) 按末参数 Baseline、Revision、FinalMotion 记录用于比较的 239 个输入文件的 SHA-256，重复执行相同参数为核对。
2. [compare.py](compare.py) 参数为隔离根、After、Revision、encode。只在每侧锁定用例都通过、真实接触对应、录帧齐全时制作同帧片。BeforeMatched 和 After 对照组动作相同。独立暂停用例的一次旧假设失败保留在[原报告](../复验/实战/改后记录.txt)，最新复验见下一项。
3. [final.py](final.py) 输入隔离根、实际 PlayMode 目录、FinalMotion、encode，校验新动作版本及所有用例，通过后保留颗粒前移、暂停、伤害、选件与接触记录，并复算[时序差](../复验/新动作/接触时序.csv)。两种录制均使用 imageio-ffmpeg 自带的 FFmpeg 编码 H.264、60 Hz、无声。原帧存本岗隔离目录，抽取的实拍图保持原 JPG。
4. [check_page.cjs](check_page.cjs) 在 Node 中逐项核对本地链接、取帧、切换和播放状态，不调用桌面界面。[audit.py](audit.py) 复查当前交付、历史原件、样场、日志、原帧和成片。若临时日志、后台副本或逐帧缓存已清理，先核对本目录留存的 SHA-256 与摘录。

[后续核对](pressure.py)的首个参数是本岗隔离根，第二个参数为程序岗的 PlayMode-jdqppikh 完整输出目录。只读测试输出，核对八次伤敌、暂停中粒子身份和各次试验的结果，保留证据哈希。样场试形时隔离副本内的材质把风动画时刻固定到 12.5，试形结束后已按拍摄清单复原这 12 份隔离材质，主工程气候与高原未动。
