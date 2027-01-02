# 首战特效的离线工作副本

首选可直接编辑的 Unity 原件，位于目标工程 `Assets/Game/Content/MeleeFX/`。热边与吸收遮罩是线性 RGB，独立的 Tuff、Iron、Rivet 材质给实心崩片。两份 ShaderLab 源文件随材质保存在同一目录。贴图均由本项目字段生成，形体来自自绘片型轮廓，未取用第三方图包。这里的源文件只供离线工作，禁止复制到正式工程中作为依赖。

- [masks.py](masks.py) 输出 10 张通道图，Python 3、NumPy、SciPy、Pillow。传入隔离工程 `Assets/Game/Content/MeleeFX/Masks` 路径。
- [Forge.cs](Forge.cs) 写出材质、粒子、金属片和不规则石块。[Footwork.cs](Footwork.cs) 提供脚步、尾鐏和刃落地。[Rhythm.cs](Rhythm.cs) 提供沿刃反光、气流、拖刃、剑士受击与药液。使用固定的同版 Unity 工具副本，先拷入现有 MeleeFX 含 .meta 保住引用。保持 `Assets/Settings`、URP 全局资产、ProjectSettings 及包版本与目标工程一致。
- 样场在独占空项目，所有 .cs 作为该副本的 Editor 工具。按[试模指纹](../复验/试模版本.txt)取程序组同版五个文件的只读副本，另按[补验指纹](../复验/补验版本.txt)取 Effects 下 RehearsalPlate.cs，也只放在该工具程序集。桩只提供状态与相机远裁剪值。主项目或共享目录不得加入这些工具。批处理用 `-batchmode -forgetProjectPath`，保留图形设备，工作目录为离线工程。执行 `Forge.Make` 可重建原生实件。执行 `Rehearsal.Full` 在这个工作副本启动 Play，完成后自动退出，不加 `-quit`。检查 `check/timeline.csv`、`check/Film/` 及日志中的 QX_MARK，保持角色事件相对当前动作一致。执行 Rehearsal.PlateView 用同版试模胸甲求交，输出后可直接退出。早期 Probe 与 Trial 是调试工具，仅用于局部对照。
- [reel.py](reel.py) 读取样场逐帧输出，原速封装画面，加注字幕与本项目声音岗的拟音和室外底声。复做时先核对事件帧、音频清单及哈希。需要 imageio-ffmpeg、NumPy、SciPy 和系统微软雅黑。输入参数为离线项目根。声画校样不模拟实际混音路由、监听距离、遮挡或程序触发。
- [publish.py](publish.py) 不带参数只读核对已交版本。带离线根参数只用于空目录首次安装或同版校验，拒绝覆盖改动。返修按实际影响单独更新，保留旧 GUID。
- [check_clone.py](check_clone.py) 使用目标工程自带的空闲副本租约及本机 Unity Pipeline。确认共享路径与实例归属后在内存执行 [Inspect.cs.txt](Inspect.cs.txt) 的只读导入检查。它不接管已有 Play，也不向工程安装测试包。验证报告仅覆盖相应副本与版本。
