# 驮春记 · 背上镇与满满

[工程实拍](预览/背上镇实机.jpg)　[眼睑近景](预览/World/Eyes.png)　[程序合景](预览/World/Gather.png)　[表演样片](预览/满满初醒.mp4)　[源模型](源件/Manman.blend)

## 接入

工程根为 `D:\やりたい放題\驮春记`，Unity 2021.3.53f1，内置管线，Linear。实例入口 `Assets/Resources/SpringTown/ManmanTown.prefab`，Resources 键 `SpringTown/ManmanTown`。保留 `Assets/SpringTown` 下 Mesh、Motion、Paint 和 EmbroideredSaddle 材质，共 98 个本地依赖，[逐文件校验](预览/Inventory.sha256)。模型、材质、碰撞和动画均已落盘。没有随资源发布制作代码、摄像机、主光或运行脚本。

根按单位缩放放在原点，Y 向上，+Z 朝出发台。可走面在 `Caravan/Lift/Town/Floor` 下，22 个 Walk 盒体顶面 Y 为 0。总计 65 个 BoxCollider。镇里经过树前绣垫分叉，从树后汇合，中轴贯穿耳间木台。小屋在西南。按约 0.34 m 半径、1.79 m 高的直立胶囊抽查。

### Town 下的挂点和回春

挂点在 `Caravan/Lift/Town/Marks`，以现场 Transform 为准。Spawn 在 (0, 0.032, -8.42)，Apricot 在 (0, 0.032, -1.91)，Map 在 (0, 0.032, 15.16)。LiPo、ALing、Shuo 分别留给茶摊、风筝铺和观星架的镇民。SpringSeed 为独立参考点，归种光粒挂在 Lift/Harvest。人物与信物沿用 SpringCast。

| 进度 | 在 Town 下打开 | 在 Town 下关闭 |
| --- | --- | --- |
| 杏溪埠 | Tea/Embers、Apricot/Blossom1 | Apricot/Hoar1 |
| 风筝垭 | Kites/Soar0、Kites/Soar1、Apricot/Blossom2 | Apricot/Hoar2 |
| 冻星台 | Stars/Asterism、Apricot/Blossom3 | Apricot/Hoar3 |

每次按三个地区的完成状态分别恢复，不撤掉前面的变化。工程现有 TownCast 负责切换。茶汽随灶火，另有高低两只风筝、旋动星光和三片独立花冠。

### 根 Animation

| 片段 | 秒 | 画面 |
| --- | --- | --- |
| Slumber | 6 循环 | 胸腹、鼻翼、耳根和云动，标题可借 Cues/Title |
| EndingTravel | 18 | 归种、开眼、抖雪、站起、三谷回暖，后段向 +Z 前进 12 m |
| EndingStay | 18 | 同样的前段，后段在原地低头回望 |
| SpringIdle | 6 循环 | 睁眼呼吸，镇面回到 Y=0，谷底和脚掌下调 5.6 m 保持站姿 |

两条结尾均以三地回暖为起态。剪辑约 1.43 秒眼睑启动，2.71 秒完全睁开，3.33 秒起分批落雪，4.67 秒压低蓄力，约 7.8 秒站稳。Horizon/Valley1 至 Valley3 的 Spring 按溪桥、风筝和星环顺序出现。Cues 中有 Iris、Lift、Valleys、Rest、Trail 等参考位置。程序实际镜头含归种前导、可选合景停留和独立的远行运镜，时长以 WorldEnding 为准。跳过和结束后由程序按战役重新装配。演出期间随镇的角色应在 Lift 层级内。

## 设定与制作源

- [路线和比例草图](预览/设定.png)、[第一张正式概念与眼睑](预览/01_初醒.jpg)、[正侧背与受力](预览/02_三视与背鞍.jpg)、[镇心构件设定](预览/03_镇心.jpg)。按本次要求在草图后重新细化了正式设计。对照工作台的[空间案例](../../../../knowledge/工作台/关卡空间复查.md)处理耳间框景，按[霁翎的实模对照](../../../../knowledge/工作台/霁翎建模复盘.md)核对额纹厚度、耳根、绒束、瓦口与木架。所有镇景、满满、贴图和三谷远景均为此次原创。
- [Manman.blend](源件/Manman.blend) 用 Blender 5.2.5 LTS 打开。三张贴图和三张设定已打包。背上镇、满满、三谷与云、镜位及设定分集合。为近景修改默认收起远景与设定。Unity 坐标 (x,y,z) 在源件中为 (x,z,y)。第 1 至 541 帧为远行分支的编辑参考，30 fps。眼睑、鼻吻、四肢的四级 Flex 可逐项修形。Unity 四条原生剪辑为正式时序，形变键间插值、灯光与 Blender 有别。
- [源件](源件/)中 paint.py 和 light.py 绘制笔触、法线与发光图。carve.py、manman.py、saddle.py、town.py、snow.py、dawn.py 由 all.py 调用，Python 3.12，Pillow 和 NumPy。离线暂存目录为系统临时目录下 TuoManman79f3。Curves.json 保存节点、盒体和动画采样。workshop.py 供空白 Blender 独立会话装入上述中间件，SRC 指向源件，STAGE 指向暂存目录。继续手改从 blend 或 Unity 正式件打开，勿覆盖手修。
- Kiln.cs 是同版隔离美术工程的离线导入和复查工具，工作目录为暂存目录，MM_PATH 指向源件，在独立库 Assets/Manman 下组装。正式交付另按项目分开放置 Prefab 和依赖。二次发布先核对旧 GUID 与主场景引用。trial.ps1 和 SaddleTest 为临时 PlayMode 检查源，结束移除测试件。

## 证据和边界

[灰模走查](预览/G组.jpg) · [三视叠合](预览/三视复核.jpg) · [原机位遮挡](预览/C_goBefore.png) · [调整后参考镜位](预览/C_go.png) · [冻镇与四阶段](预览/Step0.png) / [一](预览/Step1.png) / [二](预览/Step2.png) / [三](预览/Step3.png) · [茶摊近景](预览/BloomKitchen.png) · [出发台](预览/IceGate.png)

[路线与着地抽查](预览/Audit.txt)在独立同版 Unity 内完成，检查 720 个地面与胶囊采样点。逐帧检查四掌触地时相邻样本沿前进方向的差，按 30 Hz 抽样最大约 0.98 mm。仅代表直线演出和这组掌根采样，不等于所有碰撞与足底接触累计误差。两条待机中镇面位移均为零。

[PlayMode 单件](预览/PlayMode-jd_faxxc/results.xml)检查 Prefab、依赖、形变、进度、两种结尾、回镇及点位。[最终 World 测试](预览/PlayMode-ayvul60q/results.xml)在驮春记_clone_1 的 ParrelSync 副本完成 4 项，使用程序与人物岗位当时的版本。[World 实拍](预览/World/)来自测试镜头。表演样片是独立美术场景按 24 fps 采样的无声剪辑，依次放远行全段、安家后段和睡眠循环，省去青禾、镇民、程序前导与合景。室外三地在本件仅为远景，实玩关卡另行加载。

全件 90 个网格合计 1,331,830 三角面，含互斥和远景层，7 个带形变的渲染器。共享图集 4096，法线在 Unity 按 2048 导入。没有做分级网格，未测 Windows 发行版帧耗、主场景最终灯光及完整人工通关。
