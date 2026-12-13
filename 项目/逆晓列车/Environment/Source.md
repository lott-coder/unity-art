# 逆晓列车 · 环境源件

优先打开 `NX_Environment.blend`。已打包 6 张贴图，六组分类含 35 个可单独追加的 Blender 资产集合。展开分类即可编辑网格，或通过资产浏览器整组拖放。Place 根轴在各件的放置原点。模型在总览中按网格间隔排开，保留部件轴心。四种内向天穹在 Firmament 组默认关闭，查看时单独开启需要的一组并进入球体内部。Blender 使用 +Y 前、+Z 上，Unity 对应 +Z 前、+Y 上。

- `Models` 与 `Paint` 保存本次导出的 FBX 和 PNG。正式游戏依赖随 Prefab 放在目标工程的 `Assets/DawnRail/Art/Environment`，接入细节见 [Assembly.md](Assembly.md)。
- `catalog.json` 包含部件名、Unity 坐标系下的轴点、局部包围盒、三角面数及碰撞参数。形状或轴心变更后重新核对。
- `livery.py` 和 `sky.py` 是本批次离线绘制源，使用 NumPy、Pillow 和 OpenCV。后者可按 Harbor、Cloud、Corona、Sunrise 单独重绘。相对目录以本文件所在文件夹为准。
- `railway.py`、`line.py`、`devices.py`、`harbor.py`、`freight.py`、`corona.py`、`cab.py` 是原始 Blender 构造源。只在空白的独立工作副本内按以上顺序载入，共用命名空间，BASE 为本文件所在目录。首先加载的 railway.py 会清空当前场景。调用 export_set() 导出到本次 Blender 会话的 //exports，再用 shelf.py 将编辑集合分组。手改模型时直接从 .blend 续作，避免重新构造覆盖修改。
- `Depot.cs` 和 `studio.py` 是独立 Unity 美术工程的装配记录。默认模式为本地制作，只有在核对现有 GUID 与嵌套覆盖后才重新发布。Unity 的旋转轴适配、原生 Animation 剪辑、碰撞体和活动状态以交付的 Prefab 为准。
- `StationArtChecks.cs`、同名 asmdef 与 `check.ps1` 是本次临时验收的源文件，脚本只在运行时将测试程序集加入美术子目录，调用工程原有副本测试运行器并在结束时清理。正式资源目录没有测试或生成代码。

## 验收证据

[六站实景](Review/六站实景.html) · [Play Mode 结果](Review/PlayMode-61gu8bnp/results.xml) · [六站逐项计数](Review/PlayChecks.txt) · [导入核对记录](Review/Check-NXStationArt-01a26f6e-1c4e.txt)

Play_ 开头的图来自目标副本。六站图以实际 Station 预制件装配，按第三人称镜头偏移、视野与遮挡检测抽查。驾驶室按选关机位拍摄，日出使用结局镜头首尾参数。画面单独展示环境，未录制玩家战斗。其余图是同版本独立美术工程的选件试摆与细节图。
