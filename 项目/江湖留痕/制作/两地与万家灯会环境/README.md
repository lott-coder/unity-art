# 江湖留痕 · 山风递信、听潮对歌与万家灯会

[走面与状态](接入.md) · [美术规格](../../../../spec/江湖留痕/两地与万家灯会环境.md) · [复核清单](复核.json) · [沈照翻灯 1.8 秒](预览/翻灯.mp4) · [可编辑布局](源件/RiverBeyond.blend)

![听潮埠，桅楼对戏船](预览/PortNight.png)

## 两条普通路和各自的近道

雁回岭从秋林里磨白的石板起步，沿崖边栏杆到完好的上桥。断桥两岸各悬四条乳名布，桥下的青色溪水通向旧石阶。夜里三处青花落点引向高处的铜铃。驿前横向石坪接山道，驿字牌下有七个手写乳名，纸封从赭色待送变成空架，或夹着朱印回信。

听潮埠用「武」圈和花钿标记隔水的两片浮台。西南入场，走窄桥到东台，沿斜板上戏船。西台背后的两层桅楼挂红帆，起跳口朝船头。晚上红幕边的灯串亮起，对歌人物站在扇面下方。南面浅水绕过浮台，回访可加两艘晚归的乌篷舟。

| 同机位或相邻状态 | Unity 实件取帧 |
| --- | --- |
| 雁回岭 | [昼](预览/RidgeDay.png) · [夜](预览/RidgeNight.png) · [护送](预览/Escort.png) · [断桥与上桥](预览/Crossing.png) |
| 山道与身法 | [借风过缺口](预览/Gap.png) · [掠溪](预览/Creek.png) · [铃塔](预览/Bell.png) · [顶阶落点](预览/BellLanding.png) |
| 废驿 | [交锋](预览/PostWarn.png) · [乳名布](预览/Names.png) · [待送](预览/Waiting.png) · [送空](预览/Empty.png) · [回信](预览/Reply.png) |
| 听潮埠 | [昼](预览/PortDay.png) · [夜](预览/PortNight.png) · [击鼓比试](预览/DayMatch.png) · [对歌](预览/Song.png) |
| 浮台与身法 | [两台之间](预览/BridgeWarn.png) · [飞越船头](预览/OverWater.png) · [浅水](预览/Shallows.png) · [晚归](预览/Late.png) |
| 灯会增量与首案合景 | [总览](预览/Festival.png) · [街上](预览/Street.png) · [屋檐](预览/Eaves.png) · [渡口鱼灯](预览/Pier.png) |
| 灯街预警 | [贴地挂点](预览/RushFloor.png) · [仅将预警前移](预览/RushFront.png) · [复查条件](../../../../knowledge/江湖留痕/灯街与山溪.md) |
| 万家灯会的两种余韵 | [檐下回信](预览/Letters.png) · [江上答灯](预览/Answers.png) · [远望](预览/WideAnswers.png) |
| 沈照转灯 | [伸手](预览/Shen03.png) · [侧立](预览/Shen06.png) · [放手](预览/Shen10.png) · [归](预览/Home.png) |

![雁回岭完整山道和断桥](预览/RidgeDay.png)
![渡口翻灯后](预览/Home.png)

## 原件、交付与复验

- 委托为本项目原创环境增量，按[首案原件与运行研究](../../../../knowledge/江湖留痕/孤灯与屋檐.md)沿用已经核实的 0 A.D. 海湾地图、倒影和水纹实现，限只读对标。未取用商业游戏工程。栖灯渡的构件做法和画材由本岗沿用，新增像素图样、汉字笔画、网格、烘焙光色、动画全部自制。工作图使用本机微软雅黑，字体没有打入游戏。首案成品只读共用两份 Shader 和一张水纹。
- 目标 D:/やりたい放題/HD2DTest，Assets/Resources/RiverBeyond 内 3 个预制体、33 个网格、4 个材质、5 张贴图和 1 个动画片段。没有脚本、碰撞、导航或场景。ArtHandoff/RiverBeyond.md 为程序用的同版接入表。复核时程序已接首案，Stage.cs 第 28、61、84 行为相机，Harbour.cs 第 43–48、59 行控制市场、挂灯、三灯和水面。两地的坐标来自美术实件，供程序接入。不得改动首案实例的共享材质。
- [路线工作图](预览/Routes.png) → Blender 灰模 [岭](预览/RidgeStudy.png) 和 [埠](预览/PortStudy.png) → [初验](预览/初验/) → 上表成品。初验后收回驿边山岩，压下过亮水色，补入台架、岸石、草木与栏杆，鱼灯横杆退出沈照脚下。双面灯按人物岗的 12 帧和 1.8 秒对齐，站位改为手碰框左侧，字面完整露出。
- Unity 2021.3.53f1 独立空白工程，Built-in Gamma、D3D11、Intel UHD Graphics 730。退出并重开后从磁盘读回三份预制体。含全部显隐分支分别为雁回岭 61,101、听潮埠 75,185、灯会 29,614 三角。1024² 图集带 mip，四张 1536² 水色图。静态倒影支持固定正交角度下的平移和缩放。正交 35.6°，16∶9，移动半高 7.75，总览 1920×1080，普通取帧 1280×720，转灯合拍 960×540，灯体 640×360。合景只读本项目 QiduActors、QiduAfter 原切片与脚点，以及 RiverVFX、RiverPassVFX 原片段，预制体不引用这些演员或特效。57 张回读帧和对应哈希留在本目录。
- 网格坐标、索引、三套 UV 数据与原件入库路径核对见[审核脚本](源件/audit.py)和[复核结果](复核.json)。按三角形投影插值检查走面 2,397 次，最大高度差 0.0000002。桥板逐块量宽，板缝约 0.011，实际通行使用整座浮桥的走面。未验证玩家碰撞、预警在所有坡向上的覆盖、剧情时序、镜头后处理、存档和帧率。临时工程已经关闭并移入回收站，未登记 Hub，未使用主工程或他人副本进行试跑。

## 接续制作

1. [源件](源件/) 内使用 Python 3.12、numpy、scipy、Pillow、moderngl 和支持 OpenGL 3.3 的环境。先执行 patterns.py 写像素图集，再以 YanHuiRidge、TingChaoPort、LanternFinale 分别作为 shine.py 的参数。JD_BAKE 设为提前创建的临时 Mesh 目录。regions.py 和 kit.py 为布局与造型，shine.py 烘日照、灯晕、遮蔽和水色。design.py 只画路线工作图。
2. Blender 5.2.5 LTS 快照分三个场景，29 个造型网格、三张内嵌贴图，OldLampTurn 有枢轴与转灯关键帧，各自 Optional 集合下可开关分支。Blender XYZ 对应 Unity XZY，Moon、Sun 为两套顶点色，默认夜色。灯会场景只保存叠加件，编辑材质不含独立灯晕、动态水纹和局部遮挡，正式视觉看 Unity。layout_blender.py 以 bake_dir 和 art_dir 指定临时 Mesh 与源件目录，只在独立 Blender 副本中构建。模型改动同步回制作源后再烘。
3. Transfer.cs 只用于带 .art-owner 的隔离空工程，Mesh 与 Shots 为其同级目录。Assets/Resources 下放本次 RiverBeyond 及首案 RiverEnvironment、两批人物，对照用两批特效放在原相对路径，均保留 .meta。更新 Paint 里的 png 后，先在临时工程用 FarReview.Run 转写已经烘好的资源，退出重开执行 FarReview.Reload 回读拍摄。审查时 JD_TEMP 指定临时工程的上级目录，JD_TARGET 指定目标工程。制作工具均不进游戏。
