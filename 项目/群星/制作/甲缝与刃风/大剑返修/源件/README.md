# 大剑接触与随刃复验

本目录仅供美术离线工作。所有产物在主工程原生可编辑，不依赖采样工具。资源根在 D:/Learning/Unity/群星/Assets/Game/Content/MeleeFX。旧 21 件来自[首版](../../源件/README.md)，本轮只添加[十个事件及依赖](../复验/大剑新增.json)。接入按[十件选取表](../接入.md)。若主工程另有新版本，先复查日期、源件指纹及相应岗位的验收结论。

## 复做单件

1. 只用独立工作副本，沿用首版 2021.3.29f1、URP 12.1.12、Gamma、Ultra 和原有 Forge 系列离线工具。对照主工程的原目录和 .meta 复制 MeleeFX。原生 Prefab 即可继续编辑。程序的驱动、对象池、共享场景不在此范围。
2. 需按制作稿重建时，运行 [score.py](score.py)，参数为副本 Assets/Game/Content/MeleeFX/Masks。Python 3、NumPy、SciPy、Pillow。两张 512 × 512 线性 RGB 分别保留石板切槽、撕裂草根，R 为受力材料，G 为翻起的边，B 为遮光。沿用原着色器。
3. [Anvil.cs](Anvil.cs) 接在首版 Forge 后，只在上述隔离副本的 Editor 中使用。制作试验为 Forge.WedgeTrials，重做十件为 Forge.Wedge。保留原 .meta。用 [Bench.cs](Bench.cs) 和 [Review.cs](Review.cs) 场景读回米制剑、同版高原、天幕与光照，执行 Bench.Review 复验，无需重做产品。将该版 Runtime/World/HighlandPaving.cs 复制到副本 Editor 配合验材。重建会改独立副本，严禁在主工程或联接副本执行这些方法。
4. [deliver.py](deliver.py) 无参数只核对已交旧 107 文件和新增 42 个文件、GUID、地址及枚举。只在首装时传入独立副本根，拒绝覆盖已有不同内容。旧的 publish.py 仅对首版有效。[check_clone.py](check_clone.py) 通过程序组租约选定空闲后台副本，核对共享 Assets、ProjectSettings，内存执行 [Inspect.cs.txt](Inspect.cs.txt) 作导入检查。不会启动主编辑器或运行游戏。

## 复做随刃检查

1. 主工程的公共装配以 Runtime/Combat/Resources/DuelCast.asset 为准。取[同版清单](../复验/同版清单.sha256)中的文件。确认当前动作岗[主段](../../../剑士动作/交付/Invested/)及[补段](../../../剑士动作/补段/Invested/)一致。运行 [source_check.py](随刃/source_check.py)，参数为离线副本根，要求该根下已有 strike 目录。它写出关节读回对照流、各段哈希、剑尖相对坐标，程序不读取这些文件。
2. [to_lab.py](随刃/to_lab.py) 只把已导入的本项目模型、表面、动作、DuelCast 和地表检测只读副本复制到指定的独立工作区，不接管其他 Unity 实例。目录有显式保护。将前述三个 C# 制作和单件取景工具，以及起穗试验.cs一并放入这个离线副本 Assets/Editor。
3. 用 -batchmode -force-d3d11 -forgetProjectPath -executeMethod Bench.AllTests，保留图形设备且不加 -quit。先复拍十个独立件，再在离线样场使用 Play 原生拖尾。[ReadBack.cs](随刃/ReadBack.cs) 检查 40 + 22 段动作索引及剑士 38 段每帧的关节值。[TakeReview.cs](随刃/TakeReview.cs) 用已交局部姿势、直进距离、实剑插槽和真实地表按 60 Hz 取样，未接入战斗、输入、双人压迫、血量或反应。点按与连击按各段完整动作展示。中途松手及满蓄从释放段播放。材质对照、取点与校样不构成运行逻辑。
4. [reel.py](随刃/reel.py) 读取离线副本根下的 strike/Takes/journal.csv，核对出刀、踩地、触地和离地次序。首参为副本根，附加 encode 时导出 1920 × 1080、60 帧每秒、无声 H.264 及逐帧表，需 imageio-ffmpeg。采集和封装仅用于复看，无任何数据写入动作、角色、驱动或场景。

## 受击材质复查

- 可另在以上离线副本运行 Bench.Hill 或 Bench.GuardReview。前者先做[试验](起穗试验.cs)对照，取两种草高、两档重斩和原参数及加速试样。试验仅在临时实例中，随后回到主工程同版参数重拍整段。起穗试验源文件也应放在独立副本的 Editor 目录。
- [GuardReview.cs](随刃/GuardReview.cs) 读公共库，固定 Guard 第 0 帧，以蒙皮三角形求得同一观察点。主火星、反弹火星和甲片在固定种子下按切向分解。肩甲遮挡和朝向分开看。运行中不加载此脚本或任何校样姿势。按 2026-12-29 的实件记录，若角色、动作导入或地貌已有变化，按该版重新选择实测点。
- [collect.py](collect.py) 首参为独立副本根。读取本次复验路径，保留哈希、日志行号和项目程序岗原始截图，不改动主工程或原始日志。

- 最终实机接触证据由[接触复查.py](接触复查.py)整理。首参为独立工作副本根，次参为本批次的 PlayMode-_tmvtsve。需对应原始日志和 28 项结果。在主工程目录只读取了原岗已交截图和记录。原先的实机图单列为历史对照。[audit.py](audit.py) 核对本次文件、日志、动作源、录像与[页面索引](check_page.cjs)，需 Node.js 和 Python 3.11 以上。
