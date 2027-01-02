# 复做和复拍

目标原件可直接编辑，在 D:/Learning/Unity/群星/Assets/Game/Content/MeleeFX。两个 QXFX_Blood 事件只含 Transform、ParticleSystem、ParticleSystemRenderer。液体截面用四件网格，三件材质用同一份 QXM_Claret 着色器。显示保留深度，同一相机不依赖特定画面位置。程序使用原生件，本文的所有脚本只在美术隔离副本中使用。

## 原件结构

[Claret.cs](Claret.cs) 在[首版离线工坊](../../源件/README.md)基础上使用原来的 Forge，重新绘制厚边、细支和前滴截面。Ribbon 为不对称厚边，Fillet 为偏斜的细颈，Bud 为带尾液滴，Round 为脱离后的圆滴。局部 +X 顺刃，主形朝 +Z 侧分开。各层重力、拖曳、寿命和尺寸曲线使先端比伤面附近的液体更早飞远。四件网格均有自己的三角面和 UV，不从外部复制流体图。

[QXM_Claret.shader](QXM_Claret.shader) 是原件中的湿润表面着色器。UV 第一坐标给湿边颜色，第二坐标存截面在断裂时可保留的程度。主形和支流的颜色渐变蓝通道只驱动细颈的断开进度。厚液、薄边和圆滴分别由 Pool、Film、Pearl 调色。先在遮挡板和裸地看各层，再恢复同场的甲屑、头肩受力、铠甲与裂日照明。实际顺序、亮度和遮挡以[锁定画面](../刃上余红.html)为准。

## 隔离副本

1. 使用独立的 Unity 2021.3.29f1 工具项目，URP 12.1.12、Gamma、Ultra、Windows D3D11。保留首版离线工坊和[大剑试场](../../大剑返修/源件/README.md)的 Editor 工具。核实未联接主工程。命令中的第一参数为本次独立工作副本根。Python 工具要求 3.11 以上。
2. [stage.py](stage.py) 从主工程读取高原、天幕、角色、公共动作和原特效指纹。只复制进指定离线副本。另按[同版组件](../复验/组件.sha256)取程序岗的 DuelCamera、ImpactPose、ImpactProfile 作为私有工具的只读依赖，置于该副本 Assets/Editor。角色含 40 段剑士、22 段老将。校样读取五种真实接触姿势记录，复用公共动作原件。
3. 副本的原 MeleeFX 目录内保留所有同版 .meta。[新材质着色器](QXM_Claret.shader)放同级。本文三个 C# 文件只放在这个副本的 Editor 目录。使用 -batchmode -force-d3d11 -forgetProjectPath -quit。重建原件时调用 Forge.Spill。只读回成品调用 Bench.RubyFinal。不能在主工程或共享副本执行这些制作方法。
4. [Ruby.cs](Ruby.cs) 以同一段挥刀接近位置的刃上点求过刃方向，对照实测伤面位置。侧面、后视与露天裸形在 red/Proof。[ReadMotion.cs](ReadMotion.cs) 使用锁定相机、停刃时间及受力源片，按 60 Hz 逐帧取样到 red/Locked。用 1195、503、9467 三组固定种子。风场的检查时刻设为 12.5 秒，另拍一遍只标记液体渲染器的临时绿通道遮罩。结合只关血迹和完整表现的像素差计数。临时标记不写回成品。第一次仅做帧差的结果混入云影，不作依据。
5. [proof.py](proof.py) 附加第二参数 encode，用 imageio-ffmpeg 封装 145 帧无声录像，不补帧。每组第 1 帧是触点初始状态，逐帧表中的同一编号用于两组对照。侧面裸形、固定拍摄和真实战斗的时钟分开。脚本只作姿势与材料校样，不控制输入、伤害和战斗状态。
6. [deliver.py](deliver.py) 核对 149 个原文件和新增 20 个含 .meta 文件。无第二参数只检查，附加 install 时只复制本次十件，变动前核对清单及保留 GUID。原大剑返修的地址检查针对当时 31 件，新增后用本目录现行检查。[check_clone.py](check_clone.py) 通过既有租约选取空闲 ParrelSync 副本，用 [Inspect.cs.txt](Inspect.cs.txt) 在内存检查 33 件依赖、材质、组件、一次性播放和消散。项目不装入任何美术测试脚本。
7. [check_page.cjs](check_page.cjs) 用 Node 核对校样页的本地资源与时间索引，不打开浏览器。

## 实战复验与版本核对

[实战封装](live.py)和[状态筛选](states.py)第二参数均为 PlayMode-mt2x53mh，实战封装再加 encode。读取程序岗 Logs/MeleeFX/Blood 下的同版日志、正式镜头和测试结果。约定的原始证据保持只读。全长实战片的时间线和独立样场短片分开。[最终核验](audit.py)传入第一参数即可复查同版资源、事件地址、日志位置、原帧哈希、影片、网页分段与链接。源文件升级后按最新实物复查，不沿用旧校样作为新版结论。

试形文件夹保留第一版支股受挡、第二稿受力对照、定稿后更换部分人物盔甲之前的样片，另保留 1280 × 720 首轮实战记录。最终展示使用更新后的 1920 × 1080 实战原速。末次样场取件与主工程有 404 份源文件指纹相同，另核对锁定、受力和运行组件。
