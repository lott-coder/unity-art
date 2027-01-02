# 可编辑源件

| 文件 | 用途 |
| --- | --- |
| [刻稿](刻稿/) | 37 件独立 SVG。包括[标题](刻稿/Title.svg)、[徽记](刻稿/Crest.svg)、[满药壶](刻稿/Flask.svg)、[空药壶](刻稿/Drained.svg)、[断拱悬旗](刻稿/Standard.svg)、键帽和状态图。 |
| [forge.py](forge.py) | 原创路径和做旧母版。以 resvg_py 栅格化，用固定种子的铜面磨蚀、斜缘高光和深色外沿保留小图轮廓。另出 9 张渐隐底图。输出在[烘焙](烘焙/)。直接改完 SVG 后需同步回母版或仅导出改动件，整批执行会重写刻稿。 |
| [composition.py](composition.py) | 控件结构、锚点、文字、配对设备图和状态。向右、向下为正，以控件中点排版，换算为 Unity 锚定坐标。 |
| [uGUI.py](uGUI.py) | 离线导出原生 Prefab、字体描述和图片导入设置。按路径保留标识。重复导出前先用[清单](../复验/同版.sha256)核对所涉内容，遇到手调差异先合并。 |
| [字族取样](../复验/FontCheck.cs) | 用本机 Unity 的动态字体、其原生材质和配套 Texture2D 生成三个序列化描述。读[中文正文](../复验/CrownBody.txt)、[题字](../复验/CrownInscription.txt)与[数字](../复验/CrownFigure.txt)可核对字族优先级和空字体数据段。Windows 本机三组均能直接使用。 |

离线制作使用 Python 3、Pillow、NumPy、resvg_py。设计样片另用 imageio_ffmpeg。磁盘核验使用 PyYAML。游戏运行不依赖这些工具。工程外的 `python -B -X utf8 复验/probe.py Inspect Check` 通过现成的 Unity Pipeline 客户端在空闲副本检查资源，不把探针复制到共享 Assets。图片取样采用临时相机视图，仅临时实例改为 ScreenSpaceCamera。正式入口的 Overlay 装配与运行结果单独记录。

[接入](../接入.md) · [设计对照](../设计/记录.md)
