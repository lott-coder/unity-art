# 四个外部工程里的角色、材质与环境

2026-12-14　[交互对照](对照.html) · [下一件资产怎样用](../../../knowledge/工作台/外部工程拆解.md) · [75 份源文件与 SHA-256](来源.json) · [复算读数](读数.json)

## 取样依据

| 工程 | 为什么选它 | 能证明什么 |
| --- | --- | --- |
| [0 A.D. Alpha 26](https://play0ad.com/new-release-0-a-d-alpha-26-zhuangzi/) | 发行版本含一个动物在两种意图下的行走原件。使用历史镜像 A26 标签 | 可以对齐同一骨架的两份表演，查变体引用。镜像已迁移，不推定新版仍采用它 |
| [The Battle for Wesnoth 1.18.0](https://wesnoth.itch.io/battle-for-wesnoth/devlog/701817/wesnoth-118-draconic-invasions-update) | 团队发布的稳定版。取 1.18.0 标签中的水面、水草和地形规则 | 可以对读成套帧图和拼接规则。未复现引擎遮罩和调度 |
| [Unity Open Project #1 · Chop Chop](https://github.com/UnityTechnologies/open-project-1) | 社区共制的 Unity 2020.3.17f1 游戏演示，保留了[实际投稿与评审](https://github.com/UnityTechnologies/open-project-1/pull/437) | 查控制器、曲线、材质、菜单母版和实例。评审来自另一只角色，不能当作本次主角的运行结果 |
| [GDQuest 3D Characters](https://github.com/gdquest-demos/godot-4-3D-Characters) | 公开教学资产库，有角色源数据、装配、调用和[用户实例化反馈](https://github.com/gdquest-demos/godot-4-3D-Characters/issues/4) | 适合做结构试验。反馈针对 Gobot，和下面的 GDBot、Sophia 分开看。没有把教学资产标作发行游戏 |

两个发行标签和两个固定提交均已逐文件核对。社区使用和评审记录帮助选样，不保证每个实现都合适。只在临时目录读取原件，未运行第三方工程代码。这里保存自己编写的分析、数值和指向原作者的链接。尤其注意 [GDQuest 代码和美术的许可不同](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/LICENSE#L1-L4)。各项目仍按自己的原创、复用与授权约定执行。

## 1　同一只鹿，怎样让人看出它在找吃的

[鹿的配置](https://github.com/0ad/0ad/blob/0562a8c13982ee979f852004756dd3f16453acc7/binaries/data/mods/public/art/actors/fauna/deer.xml#L5-L56)第 10 行是普通行走，第 51 至 54 行是觅食变体。两行的 speed 分别为 25、20。对齐[普通走](https://github.com/0ad/0ad/blob/0562a8c13982ee979f852004756dd3f16453acc7/binaries/data/mods/public/art/animation/quadraped/deer_walk_01.dae#L268-L302)和[觅食走](https://github.com/0ad/0ad/blob/0562a8c13982ee979f852004756dd3f16453acc7/binaries/data/mods/public/art/animation/quadraped/deer_walk_02.dae#L268-L302)的 32 个同时间戳样本，沿节点层级累乘局部矩阵，逐样本减掉各自骨盆位置。

| 比较对象 | 两段之间的最大位置差，DAE 原坐标单位 |
| --- | ---: |
| 左右前肢 Finger0 和后肢 Toe0 四点中最大者 | 0.0003123 |
| 颈根 Neck | 0.0005791 |
| 上颈 Neck1 | 0.7270980 |
| 头 Head | 1.8003178 |

**动作的区别沿上颈放大。** 普通走的头在骨盆上方约 0.61 至 0.65 单位，觅食时降到骨盆下方约 1.07 至 1.15 单位。四个点是骨骼标记，不能代替蹄底接触。只比较同一相位的造型，配置倍率不同，也未验证游戏中进入觅食的时机。

造型变化另有一条路径。[主体网格](https://github.com/0ad/0ad/blob/0562a8c13982ee979f852004756dd3f16453acc7/binaries/data/mods/public/art/meshes/skeletal/deer_mesh.dae#L150-L155)为 306 个三角面，头下有 [prop-antler](https://github.com/0ad/0ad/blob/0562a8c13982ee979f852004756dd3f16453acc7/binaries/data/mods/public/art/meshes/skeletal/deer_mesh.dae#L214-L233)。[角的独立配置](https://github.com/0ad/0ad/blob/0562a8c13982ee979f852004756dd3f16453acc7/binaries/data/mods/public/art/actors/props/fauna/deer_antlers.xml#L4-L12)指向[另一个 66 三角面的网格](https://github.com/0ad/0ad/blob/0562a8c13982ee979f852004756dd3f16453acc7/binaries/data/mods/public/art/meshes/props/deer_antlers.dae#L150-L155)。做动物变体时，先看头颈的折线能否读出意图，再让改变外轮廓的独立件跟着俯仰。低头比站直更容易暴露角尖与地面、前肢的冲突。

## 2　转向、脚步和落地各看什么

**转向。** [Sophia 的动作树](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_sophia/sophia_skin.tscn#L20-L42)把 Run 与左右倾斜接到 Add3。[源 GLB](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_sophia/model/sophia.glb)里 Run 为 0.60 秒，两个 RunTilt 各约 0.033 秒。比较两份倾斜片段首样，头部 DEF-spine.006 的 X 从约 +0.118 到 −0.118，左手 Y 从 0.575 到 0.831，左脚 X 都约 0.078。手和头能让倾斜在小尺寸下被认出。这里比较输入片段，未求值引擎的叠加结果。读数中 tilts 按左右片段排列，每组依次为头、左手、左脚和右脚的全局 XYZ。

**脚步。** [GDBot 动作树](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_gdbot/gdbot_skin.tscn#L2597-L2625)的 StepTimeScale 连在独立 Step 支路上。[驱动](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_gdbot/gdbot_skin.gd#L15-L31)用走跑片长比调它。[事件轨](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_gdbot/custom_animations/step.res)在该版二进制偏移 0x1DD 有 0.8 秒周期，0x272 起为 0.1、0.5 秒两次 stepped 的时间。读[原始 GLB](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_gdbot/model/gdbot.glb)的 hips 节点，按各自首样为零比较纯走与纯跑。

| 片段 | 周期 | 推算脚步时刻 | 髋低点采样 |
| --- | ---: | --- | --- |
| walk | 800 ms | 100、500 ms | 100、500 ms |
| run | 666.67 ms | 83.33、416.67 ms | 66.67、400 ms |

时间差只有半个 30 fps 帧间隔，不能据此判断音效早晚。原始网格按足骨权重至少 0.95 筛选，线性蒙皮得到的最低点也会低于原点。未确定场景地平面或实际混合结果，不能拿它直接当接地判据。

**落地。** 从[主角 Prefab](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Prefabs/Characters/PigChef.prefab#L159)经 GUID 对到 [Land 状态](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Art/Characters/PigChef/Animation/PigChef.controller#L227-L243)。[片段](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Art/Characters/PigChef/Animation/Land.anim#L10256-L10262)为 0.6333 秒，状态倍率 1.5。从片头播放且不中断时，完整片段约 422.22 毫秒。[落地与脚步事件](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Art/Characters/PigChef/Animation/Land.anim#L52151-L52161)分别对应 0 和 44.44 毫秒。[Root/Hips 的局部 Y 位置键](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Art/Characters/PigChef/Animation/Land.anim#L3533-L3630)最低一键约在 111.11 毫秒。制作时可把初触、脚步声、身体压低和衣物收住分开安排，按表演需要决定哪些同拍。这里取最低离散键，未求连续曲线极值。空中另有[循环片段](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Art/Characters/PigChef/Animation/InAir.anim#L9230-L9236)和[独立倍率](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Art/Characters/PigChef/Animation/PigChef.controller#L1862-L1877)。

## 3　模型的眼睛为什么值得保留弧度

先看原作者的 [Sophia 全身](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/screenshots/sophia.png)和 [GDBot 全身](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/screenshots/gdbot.png)。前者用头顶蓝色发束的空隙和鞋头的少量粉红分出上下方向，眉眼和脸颊共用一段弧度。后者把亮色像素表情放在暗面罩里，白色外壳包住轮廓。两者都把表情和主体分开制作，承载表情的表面仍有体积。

- Sophia 的左右眼片各 118 三角面，嘴部 152。两个眼部槽[引用同一覆盖材质](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_sophia/sophia_skin.tscn#L241-L243)。[材质](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_sophia/model/materials/eye_mat_override.tres#L6-L14)缩半 V 方向，[脚本](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_sophia/sophia_skin.gd#L20-L37)切换[睁眼和闭眼两格](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_sophia/model/textures/eyes_diffuse_map.png)。测试多实例时要额外看一人眨眼会不会连带其他人。
- GDBot 的 FaceMat 为 512 三角面。[256 方形子视口](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_gdbot/gdbot_skin.tscn#L2772-L2778)提供表情。[场景材质](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_gdbot/gdbot_skin.tscn#L11-L24)将格数设为 32，覆盖[着色器](https://github.com/gdquest-demos/godot-4-3D-Characters/blob/e825f67326ee3b26fdd10becb04514548755a0fc/src/addons/gdquest_models_shared/shaders/screen_shader.gdshader#L11-L40)的 20。要改面罩表现时，先分辨表情图、格子采样和发光强度。

**几何试验。** 对 Sophia 槽 1 上 78 个顶点拟合平面。以 256 × 512 眼图每格内每 3 像素取样，保留 alpha ≥ 128 且落入 UV 三角形的点。重心坐标插值得睁眼 1,793 点、闭眼 813 点。绕 Y 轴从 +Z 转动，正交检测到相机的射线是否被槽 0 阻断。把主体当作双面不透明，以主体绑定高度折算 360 像素。位置差取所有样点相对原曲面的屏幕距离第 95 百分位。

| 睁眼，−45° | 未被挡住 | 位置差 P95 |
| --- | ---: | ---: |
| 参考曲面 | 91.97% | 0 px |
| 压到拟合平面 | 33.41% | 3.242 px |
| 平面沿法线推至最外顶点 | 91.80% | 5.270 px |
| 按 UV 划 4 × 4 格，每格两三角面，最小二乘拟合三维位置 | 79.53% | 0.731 px |
| 拟合后沿平面法线补一段间隙 | 91.80% | 1.332 px |

最后一步用原顶点相对拟合面的法向残差第 95 百分位，约 0.003228 原单位。平面外推为 0.021042。两种方案露出的比例一样，位置偏差相差近四倍。换到闭眼，同角下两者分别偏 5.193、1.440 像素。**留出缝隙之前先把弧度做对。** 数学拟合只测试位置。未制作可交付替代网格，未测法线、描边、背面剔除、眼片自遮挡和透明排序。近景能否接受仍看目标角色。

## 4　材质与菜单要追到实例

[团队的明暗设计说明](https://github.com/UnityTechnologies/open-project-1/wiki/Shading-model)把动态角色的明暗分界做得更硬，把静态景物的过渡放柔。下次遇到角色和布景混成一片，先同机位去色看脸与背景的明暗分区，再决定是否增加描边。

沿[材质引用](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Prefabs/Characters/PigChef.prefab#L2558)查 [PigChef.mat](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Art/Characters/PigChef/PigChef.mat#L10-L60)、[Toon](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Shaders/Toon.shadergraph#L1761-L1796)、[ToonShading](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Shaders/SubGraphs/ToonShading.shadersubgraph#L1101-L1130)、[ToonLightingModel](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Shaders/SubGraphs/ToonLightingModel.shadersubgraph#L5840-L5877)至[光照函数](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Shaders/CustomHLSL/CustomLighting.hlsl#L43-L54)。图预览分支的直接高光输出为零。[高光图](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Art/Characters/PigChef/Pig_Specular.png)中全黑与纯白像素占 55.637% 和 3.003%。含未用 UV 区域，不能当作画面中的高光面积。未在 Unity 中编译或复刻光照。

[按钮母版](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Prefabs/UI/MainMenu/ButtonMenu.prefab#L342-L417)的颜色目标回指 [TMP 文字](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Prefabs/UI/MainMenu/ButtonMenu.prefab#L78-L138)。选中和取消选中分别开关[独立图形](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Prefabs/UI/MainMenu/ButtonMenu.prefab#L3-L20)，对应 [uGUI 事件 9、10](https://github.com/Unity-Technologies/uGUI/blob/102ffcfa7d7b0afae74f5a9fbfe837d373e025cc/com.unity.ugui/Runtime/UGUI/EventSystem/EventTriggerType.cs#L59-L64)。[主菜单面板](https://github.com/UnityTechnologies/open-project-1/blob/608eac98df29cd97821a6115cd52dfb9027345b1/UOP1_Project/Assets/Prefabs/UI/MainMenu/MainMenu_Panel.prefab#L465-L1350)引用同一按钮母版五次，其中 Continue 的可交互状态被覆盖为关。要分别试文字变色、选中图形、不可用实例和再次进入，不能从母版推断当前存档状态。

## 5　水面与水草为什么用不同的循环

[水面配置](https://github.com/wesnoth/wesnoth/blob/8ba2b3ebd33f6850c2dc4fe7c6478c7e4f9fc3fd/data/core/terrain-graphics.cfg#L656-L665)用 17 帧，每帧 125 毫秒。[裁窗定义](https://github.com/wesnoth/wesnoth/blob/8ba2b3ebd33f6850c2dc4fe7c6478c7e4f9fc3fd/data/core/terrain-graphics/new-macros.cfg#L4944-L4955)从同一批 342 × 180 [图像](https://github.com/wesnoth/wesnoth/blob/8ba2b3ebd33f6850c2dc4fe7c6478c7e4f9fc3fd/data/core/images/terrain/water/water01.png)取多个位置。取左上角为 (0,0) 与 (54,36) 的 72 方窗，按两窗的共同原图坐标对齐 18 × 36 区域，逐帧比较 RGB 平均绝对差。匹配为 0，故意把第二窗换到左上角为 6.396，时间循环错开一张为 1.795。这是对源图坐标与时间的排错试验，未测实际地图接缝。

[水草配置](https://github.com/wesnoth/wesnoth/blob/8ba2b3ebd33f6850c2dc4fe7c6478c7e4f9fc3fd/data/core/terrain-graphics.cfg#L218)用四张图走六拍 1、2、3、4、3、2，每拍 700 毫秒。[第一张](https://github.com/wesnoth/wesnoth/blob/8ba2b3ebd33f6850c2dc4fe7c6478c7e4f9fc3fd/data/core/images/terrain/water/seaweed/kelp-1.png)到[第四张](https://github.com/wesnoth/wesnoth/blob/8ba2b3ebd33f6850c2dc4fe7c6478c7e4f9fc3fd/data/core/images/terrain/water/seaweed/kelp-4.png)之间相邻帧的预乘 RGB 平均绝对差依次为 0.488、0.118、0.160。若从第四张直接跳回第一张为 0.534。首尾差只能定位要看的帧，不能取代叶尖方向和停顿的判断。

## 6　把方法带回鸣夏的支撑腿

[旧记录](../../../knowledge/逆晓列车/鸣夏跑步复盘.md)估算了给定移速下的前后偏移。这次另问一个问题。即使首尾位移完全对上，中途能否稳住？

[鸣夏原稿](../../逆晓列车/Mingxia/Mingxia.blend)在操作前后 SHA-256 均为 `E8A3A427930028A0DF866F5CE1F6E68539ABD7BC872353E278C88F8E69DFD04A`。Blender 独立副本报告 5.1.1，30 帧/秒。[原始回读](mingxia.csv)覆盖 ArcWalk 和 ArcRun。按左右 Foot 权重大于 0.99、绑定时离地小于 0.2 毫米筛出每靴 48 点。固定前后各 12 点，沿 −Y 测前后，Z 测高度。

[支撑试验](support.csv)只取 ArcRun 第 1 至 6 帧。原稿左前掌回撤 0.506017 米，除以 5/30 秒得到 3.0361 米/秒。B 版暂存独立动作，保留躯干、横向位置、脚的朝向和支撑首尾。每 1/4 帧按匀速回撤前掌，把鞋底上下极值的中点放回地面，按原屈膝侧解两段腿长。两版均按每 1/8 帧求值，含 20 个设键间隙的中点。

| 41 个样点 | 原稿 | 试验 |
| --- | ---: | ---: |
| 前掌相对地面最大绝对偏移 | 58.8875 mm | 0.07988 mm |
| 鞋底最大下穿 | 4.77902 mm | 0.29009 mm |
| 相对原膝位置的最大三维变化 | 0 | 36.10475 mm |

髋部高度差为零。原稿第 5、6 帧都贴地，5.5 帧却下穿。B 同时改了目标轨迹和采样密度，无法把改善只归因于其中之一。第 5 帧膝位置变化最大，接下来若做正式返工，要在玩家背面和侧面查看膝线、离地前后的速度和双腿换重。试验没有改变项目移速，也没有验证 6.8 米/秒、完整动作的观感或 Unity 接入。

## 复现

在本目录运行，外部复算使用 Python 3.14、NumPy 2.4.4、SciPy 1.17.1 和 Pillow 12.3.0。脚本按这批文件的格式编写，其他版本需重新校对结构和偏移。

```powershell
python -B -X utf8 复测.py
python -B -X utf8 校对页面.py
```

[复测](复测.py)按[清单](来源.json)下载到自动清理的临时目录，分析前后核对哈希，输出 JSON。另可传本地目录，按清单的分组键、prefix 与相对文件名只读访问。[角色](角色.py)计算 GLB 骨架和足部，[眼部](眼部.py)只返回遮挡和位置统计。两次外部复算结果一致。

本地练习用独立 Blender 副本打开上述原稿，依次执行[原稿采样](采样鸣夏.py)与[支撑试验](支撑试验.py)。结果写入该会话的 exports。试验结束恢复原动作和帧，删除临时动作。核对导出的两张表后可用[页面校对](校对页面.py)检查当前内嵌数据。仅在有意更新对照时加 `--update` 并复查文字。页面无需联网。
