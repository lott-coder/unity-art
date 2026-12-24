# 焰锋 · 剑身附魔与斜劈

2026-12-22　[10 秒样片](焰锋.mp4) · [逐帧查看](逐帧查看.html) · [空工程 Play 连播两圈](验证/Play.mp4) · [Unity 包](Cinder.unitypackage) · [可编辑源件](源件/)

先看[正侧第 45 帧](验证/Key45.png)。在逐帧页切到「仅挥砍」，打开「标出剑根和剑尖」，按左右键退到第 37 帧再向前看。青色两点是挂点的相机投影。第 52 帧之后，剑继续走，上一刀的弧留在经过的地方消散。斜上方视角可查前后关系。样片依次为附魔近景、正侧原速、斜上方原速、主劈段四分之一速、去附魔的单独挥砍。无声。主片与网页按 Unity 精确取帧，独立的 Play 视频记录实际 Animator 连播。

![附魔与拖尾](验证/Key45.png)

## 使用

Unity 2021.3.53f1，URP 12.1.16，Linear，HDR，D3D11。将包导入使用对应管线的工程，打开 `Assets/Cinder/Study.unity` 后 Play。场景自带相机、SMAA、Bloom 和 ACES。管线资产不随包覆盖项目设置。新 URP 工程需有可用的 Renderer 与后处理资源。正式资源没有自定义 C# 脚本，全部在 `Assets/Cinder/`。同路径或 GUID 已有改动时先保留自己的版本。

| 入口 | 用途 | 换件条件 |
| --- | --- | --- |
| `Kindle.prefab` | 独立剑火。Fire 体积随剑，Ash 和 Sparks 两套 Shuriken 余烬脱离后在世界空间运动 | 挂在握点，局部 +Y 指向剑尖，+X 指向切入刃。剑根 0.167 m、剑尖 1.160 m。火焰材质按这把剑的局部截面近似避让剑脊。异形武器需改包围体、遮挡和发射范围 |
| `EmberEdge.prefab` | 带火的完整剑，含 Steel、Heel、Tip、Kindle | 关火时停用 Kindle 并把独立材质的 Blade heat 归零。场景中共享材质改值会影响其他实例 |
| `Slash.prefab` | 两种效果和剑合用。Cut 控制器播放 Downcut，Wake 单独控制拖尾 | 放在固定的样场根节点。禁用 Wake 渲染器可单看附魔。该片已包含握点位移，不能再整体挂到运动的手上重复驱动 |
| `Downcut.anim`、`Ribbon.asset`、`Wake.mat` | 同一片段控制剑、历史骨骼和材质帧。材质 Gain 调亮度，Width 调向剑尖收束的宽度 | 只对应这段斜劈。修改剑路、武器尺寸或根运动后要重新采样。不能直接套到任意混合动作 |

**如何同步。** 第一排网格权重 100% 给实际剑节点。其后 36 排按 1/240 秒间隔取剑的历史位置与朝向，每排 13 个顶点沿剑根至剑尖排布。网格保留真实纵深。动作时间取自同一条 Animator 曲线，材质按各排对应的出刀时刻裁去窗口外部分，越旧的弧越细、越碎。第 36–52 帧是本次美术练习选定的出刀窗口，最长余迹 9 帧。这里按 60 fps、0 起算。动作变速时余迹在真实时间中的长度跟随变速。火舌与粒子保留自己的时间。

固定根且已知路径时可把世界轨迹烘到根空间。若游戏里会移动、翻身、混招或被打断，需要由接入岗在最终姿势求出后，按同一攻击窗口采集两个挂点的世界历史。退出时停止添加，取消、瞬移、换武器和重新使用时按规则截断或清空前一次历史。若改用动画事件，还要验证是否跨过起始事件、重复播入和从片段中部进入。附魔跟随剑身与挥砍留痕分开处理。

## 实测

| 检查 | 结果 |
| --- | --- |
| [近景](验证/Jewel.png)与[旧火焰](验证/FireV1.png) | 旧版亮芯盖住剑脊，镜头也太近。新版收窄体积、拉开内外焰明度、留出护手和尖端空间。两张用于观察整体修订，不能分离单参数贡献 |
| [蒙皮读回](验证/Rig.csv)与[投影位置](验证/Projection.csv) | 每 1/4 帧采一次，共 384 个姿势。BakeMesh 首排两端与当前挂点的最大距离均小于 0.001 mm。所有窗口内顶点与源表插值参考的最大偏差 1.914 mm，含历史插值。挂点与首排同属剑节点，另查了屏幕差异 |
| [逐帧开关](验证/Pixels.csv) | 1920 × 1080，逐帧比同一姿势开关 Wake 的两张 JPEG。前 37 张相同。第 37–52 帧，剑尖投影 15 px 内每帧都有通道差大于 45 的像素。第 53 帧起该范围无此强差。第 60 帧仅两像素差超过 12，峰值 13。第 61 帧完全相同。其后只有第 92 帧有 22 个像素相差 1 级，未见弧光。阈值只用来定位本镜头的亮边 |
| [变速](验证/Speed.csv)与[复位](验证/Compare.csv) | 0.5、1、1.75 倍逐步推进 Animator，材质帧与预计姿势差不超过 0.00003 帧。固定粒子和火焰时钟，45→72 跳转后开关 Wake 同图，回 45 恢复原图。Animator 暂停 0.2 秒姿势未动。仅模拟跳转，未测试游戏的取消逻辑 |
| [空工程复导](验证/Unity.txt)与[Play 记录](验证/Live.csv) | 空白 URP 工程复导后，检查 [29 项场景依赖](验证/Dependencies.txt)，第 45 帧 PNG 与打包前哈希相同。Play 设捕获步长 1/60 秒，记录 196 次更新，视频取前 192 帧。首帧已在姿势 1.2，故按实际相位复查两次出刀。[斜上方](验证/Angle.png)另验纵深 |
| 开销和范围 | 剑 3,072 三角面，拖尾 864，体积外壳 12。火焰每像素至多 56 次步进，粒子上限合计 200。512² RGBA 线性扰动图含 mip 约 1.33 MiB。未测移动端性能、多人叠放、角色遮挡、实际命中、对象池和正式游戏事件 |

### 同一个第 45 帧

[错误](验证/Stale45.png)与[修正](验证/Recalc45.png)使用相同的第一版资源、相机和时间。两次 CPU 读回相同，画面不同。在同一编辑器回调里反复换姿势和 Camera.Render，单独打开 SkinnedMeshRenderer.forceMatrixRecalculationPerRender 后对齐。另有[第 42 帧错误](验证/Stale42.png)及[第 42 帧修正](验证/Recalc42.png)。这是编辑器抓帧条件下的复现。正式包没有依赖此强制选项，另在正常逐帧 Play 中验证。过去其他项目的错误原因尚未据此确认。

## 参考筛选与来源

目标是在风格化三维空挥中读出剑火和剑尖刚走过的弧，停发后不暗示回收又砍了一次。外部原件只读研究，未复制其资产或代码。见[原件摘要哈希](验证/Refs.sha256)。

- Veloren [武器拖尾合并请求 3143](https://gitlab.com/veloren/veloren/-/merge_requests/3143) 的 [Imbris 深度评审](https://gitlab.com/veloren/veloren/-/merge_requests/3143#note_856296847)及[修正](https://gitlab.com/veloren/veloren/-/merge_requests/3143#note_859490602)覆盖遮挡。合入版本 31062c37 的 [alpha.rs](https://github.com/veloren/veloren/blob/31062c3761a0f37c4501abf998b8d86f9097acf9/voxygen/anim/src/character/alpha.rs#L50-L58) 按阶段开关，[mod.rs](https://github.com/veloren/veloren/blob/31062c3761a0f37c4501abf998b8d86f9097acf9/voxygen/src/scene/figure/mod.rs#L6446-L6472)将两端变到世界并连接前后采样，[trail.rs](https://github.com/veloren/veloren/blob/31062c3761a0f37c4501abf998b8d86f9097acf9/voxygen/src/scene/trail.rs#L78-L123)收窄旧段，[深度状态](https://github.com/veloren/veloren/blob/31062c3761a0f37c4501abf998b8d86f9097acf9/voxygen/src/render/pipelines/trail.rs#L96-L100)只测不写。原作采用浅蓝透明带，本练习改用火色分层及固定动作烘焙。评审不能证明本次火痕的观感。
- Veloren [火杖 5301](https://gitlab.com/veloren/veloren/-/merge_requests/5301) 的 [冲刺发射](https://gitlab.com/veloren/veloren/-/blob/f3a1f8680594384e025f2954751c9a4ec6091712/voxygen/src/scene/particle.rs#L2343)和[火衣粒子](https://gitlab.com/veloren/veloren/-/blob/f3a1f8680594384e025f2954751c9a4ec6091712/assets/voxygen/shaders/particle-vert.glsl#L1284)分别对应蓄势中的位移和全身环绕，范围与剑身附魔不同。另查 [Twi-Finisher 分解](https://80.lv/articles/trail-impact-vfx-production)，缺可复查的同版工程和对应多人验证。以上仅供技术研究，火焰与拖尾整体画质未取得同条件外部评审依据。
- Unity 2021.3 的 [Trail Renderer](https://docs.unity3d.com/2021.3/Documentation/Manual/class-TrailRenderer.html)、[emitting](https://docs.unity3d.com/2021.3/Documentation/ScriptReference/TrailRenderer-emitting.html) 和 [Skinned Mesh Renderer](https://docs.unity3d.com/2021.3/Documentation/Manual/class-SkinnedMeshRenderer.html)用于确认单路径、停发与骨骼变形。单条中心路径加宽不能保证两端始终命中剑上两个独立的挂点。
- 仅取工作区[斜劈 R02 的剑姿采样](../雨宫莲-冬季校服/动作/挥砍/R02/验证/AxisUnity.csv)，哈希 0A3E8F4AF62FA61107947869E141AAF54654A2CCB87221F7955301CC9C9BCD27。原件前 193 行数据覆盖一圈，120 Hz。未引入角色模型、纹理或原武器。剑模、火焰、拖尾、材质和样场为本次原创。含该动作数据的练习包沿用[个人训练范围](../雨宫莲-冬季校服/动作/挥砍/R02/README.md)，无商用或公开再分发授权。

## 离线复做

普通查看只需导入包。以下离线工具不随包进入游戏。

1. Python 3.12，NumPy、SciPy、Pillow、imageio-ffmpeg。运行[造型与扰动场源稿](源件/forge.py)可重建 [OBJ](源件/Ember.obj) 与 [Flux](源件/Flux.png)。OBJ 的 vt 用作材质区号和细节数据，按 [CinderBake](源件/CinderBake.cs) 读取。火焰、剑材质、火痕分别见 [Kindle](源件/Kindle.shader)、[Alloy](源件/Alloy.shader)、[Wake](源件/Wake.shader)。
2. 只在空白临时工程中装配。设父目录为 WORK，在其下建 Frames 与工程 Lab。将 [manifest](源件/manifest.json) 放入 Lab/Packages，把 [Pipe](源件/Pipe.cs)、CinderBake.cs 和 [Review](源件/Review.cs) 放入 Lab/Assets/Editor。复制 5 个 shader 和 Flux.png 到 Lab/Assets/Cinder。Ember.obj 与 [AxisUnity.csv](源件/AxisUnity.csv) 置于 WORK。
3. 使用 Unity 2021.3.53f1 后台参数 `-batchmode -force-d3d11 -projectPath Lab绝对路径 -executeMethod 方法名 -quit`，分次执行 Pipe.Configure、CinderBake.Build、Review.Finish。需要复现旧截图时，用 [R1 火焰](源件/Kindle.R1.txt)替代 Kindle.shader、停用相机 SMAA、恢复旧粒子档，再对 Review.Preview 中的重算开关做单变量比较。旧图作为历史对照保留。
4. 在另一空白同管线工程通过 `-importPackage 包绝对路径 -quit` 单独导入。使用相同 Editor 复验工具，执行 Review.Verify。再执行 Review.Live，去掉 -quit，脚本记录播放后自行退出。用 [reel.py](源件/reel.py) 传入 WORK，另一次追加 play 参数，再用 [checks.py](源件/checks.py) 传入 WORK。保留成品与记录后清理本次临时工程。
