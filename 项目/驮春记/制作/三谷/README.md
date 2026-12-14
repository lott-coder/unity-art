# 驮春记 · 三谷行脚

[场景巡览，47 秒](预览/行过三谷.mp4) · [三处近景](预览/近景.jpg) · [第一座桥的 Play 截图](预览/Play/Bloom.png) · [三件信物实机前后对照](预览/信物实机.jpg) · [俯视与纵剖](预览/行脚图.png) · [交接清单](工程清单.sha256)

工程为 `D:\やりたい放題\驮春记`，Unity 2021.3.53f1，内置渲染、线性空间。成品目录为 `Assets/Resources/Valleys/` 和 `Assets/ApricotValleys/`。由项目世界系统加载，原点放置、单位缩放，+Z 为前。各地图覆盖同一个起始坐标区域，单独加载。

| 地域与正式设定 | Prefab | 行进、绕行与回望 |
| --- | --- | --- |
| [杏溪埠](预览/Xingxibu_Guide.jpg) | Xingxibu.prefab | 冰封渡口先过 8 m 必经花桥。左侧水车下方有湿木栈台，离开第一场后右岸纤绳引到缺口碗，沿滩头回接。清霜后轮斗转动、解冰见流。 |
| [风筝垭](预览/Fengzhengya_Guide.jpg) | Fengzhengya.prefab | 作坊内侧可见搁下的纸、线和剪子。坡道两度改向，垂落的筝尾把视线引向左边燕尾筝。放飞台上方为断线鸢留空，清霜后可回望悬筝。 |
| [冻星台](预览/Dongxingtai_Guide.jpg) | Dongxingtai.prefab | 石阶分段攀升，右侧倒悬杏枝后是铜星盘。过高脊、茶亭再上顶，老根包住四圈错缝石阶。春枝倒影由池内手工投影形与涟漪表现，不随视角实时重算。 |

## 接入与归属

- `Anchors` 下保留 Spawn、Encounter1、Fork、Encounter2、Tea、Boss 和 Retry1–3。沿路中心的 Z 依次为 0、34、58、89、114、143 米。实际位置以 Transform 为准。遭遇场半径 8.5 m，守主场 10.5 m，均采用项目程序的当前数值。环境道具沿外围排布。
- `Terrain/Main*`、`Terrain/Return0`、水车栈台 MillWalk 和星池 PoolWalk 提供走面。收束段从侧路下到主路，末端落差约 0.59 m。WorldMap 负责地面约束、启闭、进度与回接限制。全图走面可见，Deck、MillWalk、PoolWalk 为贴合木板和石面的独立碰撞件。
- 杏溪埠有 MainRoot、MainBridge，全部地图有 SideRoot、SideBridge。开桥后保留桥体，Woven 原点在近岸，程序按本地 +Z 展开并同步 Deck。主桥与支桥通行面宽 3.04 m。侧桥长分别为 7、8、7 m。信物位置为 Anchors/Token，单位缩放，拾取后程序关闭信物及 KeepsakeStand/Beacon。
- 入口 ReturnBell、茶亭 TeaHouse 与 TeaBell、春脉台 SpringFont 已配齐。Spring、SpringRill、Thawed 与 Winter、WinterRill、Frozen 由程序按进度互换。轮轴、水沫、悬筝、云带、涟漪和春脉使用原生 Animation 与已保存的片段。水车静止轮和动轮共享网格，旋转枢轴在轮心，轴座保持静止。
- `Assets/ApricotValleys/Modules` 下十个嵌套模块，Forms 保存 Mesh，Motion 保存 31 个片段，Art 保存 9 张贴图及 8 个材质。美术件为本项目原创，无外部素材授权或附加包。没有生成器进入游戏工程。
- 正式信物由[人物岗](../人物与信物/README.md)提供，战斗角色见[六灵](../霜灵与守主/README.md)。[背上镇与满满](../背上镇/README.md)提供尾声远谷，三地近景和远谷以红拱花桥、三面悬筝和交叠铜环对应。[实际远望画面](预览/Play/Horizon.png)来自项目测试。世界代码、主场景、灯光与雾由程序总装。

## 继续制作

[三谷构件.glb](三谷构件.glb) 为十个静态模块的可编辑交换稿，分组保存，含 60 个网格，冬春形态分节点同存，进 DCC 后可分别显隐。内嵌缩小的底色、法线与金属粗糙度贴图。只核对了 GLB 结构、索引范围、法线和嵌入资源，未做第三方 DCC 回导。精确状态、全分辨率贴图、地形、碰撞及动画以 Unity 工程成品为准。

[造型图源](draw.py)和[路线数据](survey.py)控制尺寸。构件从 [mill.py](mill.py)、[loom.py](loom.py)、[stars.py](stars.py)、[fixtures.py](fixtures.py) 编辑。地形及远近景从 [valley.py](valley.py)、[trim.py](trim.py)、[hillside.py](hillside.py)、[walk.py](walk.py) 编辑。材质与画地分别见 [paint.py](paint.py)、[ground.py](ground.py)。

本批采用离线几何与手绘图案、Unity 原生 Mesh 管线。Python 3.12、NumPy、Pillow、SciPy。依次运行 paint、ground、fixtures、walk、sample，数据落在本机临时目录 tcValleyBuild。修改稿在同版独立 Unity 制作工程里用 Pipeline 的 eval_file 执行 [KilnValley.cs](KilnValley.cs) 维护引用，工程目录名为 tcValleyBuild/ValleyAtelier。batch.txt 逐行列模块名，再列地图名。仅重绘贴图时加 Paint。复用正式资源及原 .meta，复查后同步成品。所有离线文件只在美术工作台使用。

## 实测与边界

[正交比对](预览/正交比对.jpg) · [沿路镜头](预览/走查对照.jpg) · [目标副本检查](预览/副本检查.txt) · [五项 PlayMode 结果](预览/Play/results.xml) · [回查依据](预览/依据核对.txt)

在目标 ParrelSync 副本对 27,059 个地面采样点逐点测走面，包括三地主路往返、三条支路回接及九个场区，四桥另测关闭与展开的桥心。对各动画采样完整一周并核对接缝。影片是目标副本独立预览场景中的清霜态镜头采样，960 × 540、24 fps，配独立灯光，无角色和声音。Play 子目录来自项目正式测试相机，含角色与运行逻辑。

五项世界 PlayMode 测试覆盖开桥与收种后通行、找齐三件旧物、两场交锋和守主的推进、茶亭补给、重试、归镇、重访、挑战及尾声。首战另有实战输入用例。整程用例加快敌人扣血，未完整打完每位守主的正常攻防。巡览与自动测试都不代表 Windows 包体帧率验收。单图计入隐藏态和复用实例约 105 万至 122 万三角面，后续性能核查应分别观察水车、作坊和开花后的近景。
