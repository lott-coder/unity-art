# 江湖留痕 · 灯照归人 · 栖灯渡与半沉客船

[程序接入](接入.md) · [美术规格](../../../../spec/江湖留痕/首案环境.md) · [核验与文件哈希](复核.json) · [16 秒水面](预览/RiverLight.mp4)

![灯影引向渡口](预览/Harbour.png)

## 从一盏灯到一座镇

镜头从带莲瓣托的[漂灯](预览/Light.png)开始，水纹横向打断金色倒影。抬眼可沿桥两端的灯辨路，看到纸上写有自己名字的[沈照](预览/Hang.png)。西边柳岸晒鱼，东边鼓架和擂旗，沿街往北，布棚上方有三盏带翼引路灯。屋后高楼偏西，把最亮的金灯让给追逐目标。暗渡尽头桅杆向外折，烟熏木板、破帆和斜沉的尾舱框住干净的交战区。船上没有额外碰撞或事件。

| 检查对象 | 同条件画面 |
| --- | --- |
| 在街上认地标 | [昼](预览/Day.png) · [夜](预览/Start.png) · [人物取帧](预览/NightCast.png) |
| 连跃与滩头 | [屋脊](预览/Rooftops.png) · [追第二灯](预览/Jump.png) · [西岸](预览/Shore.png) |
| 地面交战 | [昼擂台](预览/SparDay.png) · [夜擂台](预览/Arena.png) |
| 去程与回访 | [码头](预览/Landing.png) · [留舟](预览/Skiff.png) · [认亲灯](预览/Reunion.png) |
| 倾斜船身与可读战区 | [全船](预览/Boat.png) · [夜甲板](预览/Deck.png) · [昼甲板](预览/DeckDay.png) · [多人合景](预览/Fight.png) |

## 原件与复验

[平面剖面和两种主次](预览/plan.png) → Blender 灰模 [码头](预览/GreyPier.png)、[三灯](预览/GreyRidge.png)、[甲板](预览/GreyBoat.png) → 匹配 Unity 版本的[初验](预览/初验/)和上表成品。第一轮船舱挡水灯、鼓面与擂台纹被填实、挂灯柱贴人物位置。返修时拆开沉船显隐，水灯移到无杂光水域，圈纹改描边，挂杆移到右侧，缩小山岩覆盖，增加遮挡时的局部淡出。单变量对照见[水面和屋后](../../../../knowledge/江湖留痕/孤灯与屋檐.md)。

目标工程为 D:/やりたい放題/HD2DTest，开始时没有同类成品。随后复核 Assets/River 下 Journey.cs 第 95–134 行、Stage.cs 第 44、53、70–101、179 行和 Chapter.cs 第 20–27 行。验收时 Stage 仍有临时 Harbour。美术独立件没有替换该入口。[复核记录](复核.json)保存当时源文件和成品哈希。预览使用 Unity 2021.3.53f1、D3D11、Intel UHD Graphics 730，16∶9，正交 35.6°，普通行走半高 7.75。城镇与全船总览为 1920×1080，常用镜头为 1280×720。人物图集由本项目人物岗原创，仅在副本中按原切片、原轴心、28 PPU 对照，未打入环境包。

实件在 Assets/Resources/RiverEnvironment，5 个 Prefab、34 个 Mesh、4 张贴图、5 个材质、2 个采样 Shader。Unity 读回总根 33 个网格含未激活分支，110322 三角，另有行舟 808 三角。默认夜镇约 94807 三角，含全部远景，未扣视锥裁剪。1024² 图集带 mip，256² 水纹，昼夜各 1536² 水色图，按 RGBA32 上界约 23.6 MiB。没有整机性能结论。临时空工程由本会话独建，未登记 Hub，使用后已关闭并移入回收站。未用主实例或其他岗的副本。

## 接续制作

- [Blender 可编辑布局](源件/RiverEnvironment.blend) 内分镇、船、可选状态与水面，贴图内嵌。Blender 坐标 (X,Y,Z) 对应 Unity (X,Z,Y)，Moon、Sun 为两套顶点色，默认看夜色。编辑用静态材质不包括 Unity 中的水纹、局部遮挡和柔光。修改模型需同步下面的制作源并重烘，避免下一次覆盖。
- 制作原件以 [world.py](源件/world.py)、[paint.py](源件/paint.py) 及 [图集与贴图](源件/Paint/) 为准。源件目录运行 Python 3.12，依赖 numpy、Pillow、scipy、moderngl 和可用的 OpenGL 3.3。按 paint.py、bake.py 的顺序生成像素画材、遮蔽、日照、局部光与倒影，JD_BAKE 指定临时 Mesh 目录。plan.py 仅画工作图。layout_blender.py 仅供新建的独立 Blender 副本从 bake_dir 和 art_dir 重建可编辑快照。
- [离线转换及取帧](源件/ImportRiver.cs) 只用于有 .art-owner 标记的独立空白临时工程，临时 Mesh 和 Shots 为其同级目录。Paint 下放 png 及两个 shader，WaterOnly.png 在临时 Assets 根，TrialActors 可选。ImportRiver.Run 导入现成顶点、材质和层级，退出后再运行 ImportRiver.ReadBack 核对落盘版本。再次制作先携带原环境目录和 .meta，核对 GUID 与嵌套覆盖。严禁将转换器放进目标工程。[审核脚本](源件/audit.py) 依赖当次临时原件、镜头帧和本地环境变量，清理后用 [复核结果](复核.json) 查询。
- 本次所有可见环境网格、纹样、文字笔画与光色由本岗原创。外部游戏只读分析，未移植代码、美术或字体。独立拍摄没有镜头后处理、UI、控制器或玩法计时，整章实机验收待程序总装。
