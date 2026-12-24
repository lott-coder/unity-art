# 青釉 · PBR 与 NPR 的材质对照

[交互对照](对照.html) · [Blender 源件](TeaStudy.blend) · [测量脚本](measure.py) · [数值结果](核验/读数.txt) · [原件位置、版本与校验值](核验/出处.tsv)

2026-12-24　独立渲染研究。这里用同一把壶区分表面如何反射光、画师如何控制明暗形状，以及两种做法如何共存。壶、花枝装饰与布光均在本次实验中制作。外部实现只读，下面的数值仅描述相应公式、文件或镜头。没有将练习用作质量标杆。

## 一、先看三张图

| [01　物理材质](图/Porcelain.png) | [05　两色分区](图/Cut.png) | [08　分区叠加反射](图/Hybrid.png) |
| --- | --- | --- |
| ![光面釉](图/Porcelain.png) | ![分阶](图/Cut.png) | ![混合](图/Hybrid.png) |
| 壶肩映出灯箱，腹部随入射方向渐暗 | 壶腹压成两色，灯箱形状消失 | 分界仍在，壶肩重新映出灯箱 |

PBR（Physically Based Rendering）以光传输和材质散射模型约束受光。NPR（Non-Photorealistic Rendering）让作者控制哪些形状、明暗、边线和笔触进入画面。Cycles 负责计算光路，实际表现取决于材质节点和射线参与方式。上面三张均为 Cycles 渲染。只改青釉壶身、盖与嘴的表面，黄铜件、藤把、花枝、背景和相机保持一致。

01 与 05 用于整体比较，底色和反光同时发生变化。判断具体作用时用下文每次只改一个输入的对照。

## 二、PBR 如何分配一次反射

### 反射方向、颜色与能量

从相机方向 V 看到的反射，是各入射方向 L 的辐亮度乘表面响应与入射余弦后，在上半球积分的结果。直接光与间接光都可贡献入射辐亮度。对微表面镜面项，[glTF 附录 B](https://github.com/KhronosGroup/glTF/blob/748284ce8a88a147e7369ac404963d561a80b44f/specification/2.0/Specification.adoc#L4143-L4204)给出 GGX 分布、相关 Smith 遮蔽和可见性项。合入 Fresnel 后，反射半球内的常用写法为

    H = normalize(L + V)
    f_spec = D(H) · F(V,H) · G(L,V) / [4 (N·L)(N·V)]

- **D** 决定有多少微表面能将光反射到观察方向。按该附录的参数化，感知粗糙度 r 先变为 α = r²，GGX 分布内部还会出现 α²。漏掉或重复一次平方都会改变亮斑。
- **F** 决定界面反射比例。光从空气垂直进入折射率为 η 的平滑、非吸收电介质时，F₀ = ((η−1)/(η+1))²。η 为 1.50 时约 4%，1.333 时约 2.04%。清水也是有反射的电介质。掠射角与正视的反射强度不同。
- **G** 计入微表面的入射遮蔽与出射遮挡。它描述同一表面的微观可见性，不能代替物体投到邻物上的阴影。

[URP 的金属工作流](https://github.com/Unity-Technologies/Graphics/blob/09e812d2cbd497aa507fe67c07319cd9e384388c/Packages/com.unity.render-pipelines.universal/ShaderLibrary/BRDF.hlsl#L67-L84)在该版本中使用 F₀ = lerp(0.04, baseColor, metallic)，漫反射色为 baseColor × 0.96 × (1−metallic)。切到全金属时，原来的底色改为给镜面反射着色，漫反射归零。这里[glTF 的参考实现](https://github.com/KhronosGroup/glTF/blob/748284ce8a88a147e7369ac404963d561a80b44f/specification/2.0/Specification.adoc#L4294-L4316)、URP 快速近似与 Blender Principled 分别有自己的实现，下面并未把三者当成同一个着色器。

### 一次只改一个参数

| 取图 | 唯一改变 | 高光中心 | 高光邻区 | 壶腹亮面 |
| --- | --- | ---: | ---: | ---: |
| [01](图/Porcelain.png) → [02](图/Satin.png) | 粗糙度 0.22 → 0.56 | 203.1 → 154.7 | 127.2 → 142.9 | 101.5 → 110.2 |
| [01](图/Porcelain.png) → [03](图/Conductor.png) | 金属度 0 → 1 | 203.1 → 233.6 | 127.2 → 42.1 | 101.5 → 24.3 |
| [02](图/Satin.png) → [04](图/Varnish.png) | 涂层权重 0 → 1 | 154.7 → 212.7 | 142.9 → 141.9 | 110.2 → 109.5 |

第一行高光中心变暗、周围变亮。第二行青绿色仍填在同一底色输入，但物体大部分区域显著变暗。第三行底材粗糙度仍是 0.56，只打开粗糙度 0.095 的外层，窄亮斑重新出现。青绿色金属是控制变量，未使用金属实测光谱。这个实验也说明，单张图上的窄高光无法唯一确定底材粗糙度。

涂层还会改变底层透出的份额。[KHR_materials_clearcoat 的示例](https://github.com/KhronosGroup/glTF/blob/748284ce8a88a147e7369ac404963d561a80b44f/extensions/2.0/Khronos/KHR_materials_clearcoat/README.md#L109-L129)采用五次方 Fresnel 近似。[URP 直接光](https://github.com/Unity-Technologies/Graphics/blob/09e812d2cbd497aa507fe67c07319cd9e384388c/Packages/com.unity.render-pipelines.universal/ShaderLibrary/Lighting.hlsl#L86-L96)与[环境项](https://github.com/Unity-Technologies/Graphics/blob/09e812d2cbd497aa507fe67c07319cd9e384388c/Packages/com.unity.render-pipelines.universal/ShaderLibrary/GlobalIllumination.hlsl#L667-L689)的这一版采用四次方来衰减底层。取 F₀ = 0.04、N·V = 0.5，两种近似的系数分别为 0.07 与 0.10。这是系数比较，不能直接当成最终画面亮度差。

### 白炉实验

将上半球各方向的入射辐亮度都设为 1，视线沿法线，取无漫反射、F = 1 的理想反射体。只算 glTF 附录 B 的 GGX 单次散射项。以入射余弦 μ 做一次积分，再对投影 GGX 分布采样半向量重算。两种方法各取 524,288 个中点。

| 感知粗糙度 | 0.22 | 0.40 | 0.56 | 0.80 | 1.00 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 正视出射辐亮度 | 0.99747 | 0.96770 | 0.86594 | 0.55517 | 0.30685 |

两种算法的最大绝对差小于 1.4 × 10⁻⁸。当 r = 1，D = 1/π，G = 2μ/(1+μ)，积分化为 ∫₀¹ μ/(1+μ) dμ = 1−ln 2，与数值结果相符。即便没有吸收，只追踪一次微表面反射也会漏掉随后再次反弹的能量。这个损失不能解释成材质本身吸收了同样比例的光。[PBRT 第四版 §9.6](https://www.pbr-book.org/4ed/Reflection_Models/Roughness_Using_Microfacet_Theory)解释了这个限制。表格是独立公式实验，不是对 Cycles 或 URP 渲染结果的测量。

## 三、NPR 怎样改变明暗形状

### 位置、过渡和线条分别控制

本实验把几何节点提供的世界空间着色法线 N，与固定方向 L = normalize(−3.6, −4.6, 4.5) 点乘。L 取自主灯中心相对壶身参考点的方向，直接写在材质里。采用截断到 0–1 的线性插值，s 为偏移，w 为正半宽。

    x = N·L
    u = clamp((x + s + w) / (2w), 0, 1)
    color = mix(shadowColor, litColor, u)

阴影色和亮色为线性 RGB (0.010, 0.059, 0.079) 与 (0.055, 0.350, 0.274)。数学中点在 x = −s。这里没有乘投影可见性，因此黄铜和花枝有几何形体，分色底层不会接收它们投下的阴影。只在壶面朝相机的射线上启用该分支。环境和间接射线保留物理材质。

| 取图 | s | w | 第一次低于 92 的行 | 从低于 129 到低于 55 的行差 |
| --- | ---: | ---: | ---: | ---: |
| [05　基准](图/Cut.png) | −0.28 | 0.018 | 716 | 4 px |
| [06　偏移](图/Shift.png) | +0.09 | 0.018 | 744 | 2 px |
| [07　过渡](图/Feather.png) | −0.28 | 0.220 | 722 | 44 px |

改变 s 时分界移动 28 px。单独放大 w 后，点积中点没变，显示图的 92 阈值却移了 6 px。着色参数、法线分布和显示结果应分别读数。这里的 92 是显示图明暗两端之间的近似中值，不是线性 RGB 的中点。

线条另有独立机制。[UTS 外轮廓实现](https://github.com/Unity-Technologies/com.unity.toonshader/blob/a04621d8ea682de3a0ae760c12e150d76430992d/com.unity.toonshader/Runtime/Shaders/URP/UniversalToonOutline.hlsl#L41-L64)把距离与宽度控制应用于几何外扩。[早先的远景实验](../README.md)里，整体外扩加倍时嘴周内线也变重。这次为了隔离分色影响，青釉壶没有添加描边。

### MToon 和 Unity Toon Shader 能否对齐

在 [MToon 1.0 的示例](https://github.com/vrm-c/vrm-specification/blob/94e82dd346fa6cf0337c4421728640e5252dd38e/specification/VRMC_materials_mtoon-1.0/README.md#L282-L310)中，令偏移纹理贡献为零，s = shadingShiftFactor，w = 1−shadingToonyFactor。在 [UTS 的 DoubleShadeWithFeather](https://github.com/Unity-Technologies/com.unity.toonshader/blob/a04621d8ea682de3a0ae760c12e150d76430992d/com.unity.toonshader/Runtime/Shaders/URP/UniversalToonBodyDoubleShadeWithFeather.hlsl#L14-L36) 中，只取第一层亮色权重。使用相同单位法线和光向、关闭系统阴影影响、位置图红通道为 1，令 h = (x+1)/2，第一层过渡区间为 [step−feather, step]。两端对齐可得

    feather = w
    step = (1 − s + w) / 2

三组输入对应的 step 分别是 0.649、0.464、0.750。逐组遍历 20,001 个点积值，双精度下最大绝对差小于 10⁻¹²。只将 UTS 位置图红通道改为 0.5，最大差就达到 0.5。这个换算仅适用于上述第一层权重与有效参数范围。它不等同于两套成品材质、阴影、描边或特效的匹配。

### 两种已经发表的取舍

[Valve 的技术论文，第 4–5 页图 6–7](https://cdn.akamai.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf)将半兰伯特输入送入一维颜色映射，保留亮暗两侧渐变，在交界处加入较暖窄带，另算高光和边缘光。这说明 NPR 还能保留连续的法线变化。[Blender Studio 的环境制作记录](https://studio.blender.org/blog/shading-and-rendering-of-wing-it/)公开说明了轮廓生成与简化投影替身的做法。面部影色、轮廓线和场景投影都可独立处理。资料仅用于核对作者披露的方法，未复刻作品或引入其素材。

## 四、混合渲染怎样组合

[05](图/Cut.png) 到 [08](图/Hybrid.png) 保留同一双色计算。在主射线上用 IOR 1.5 的 Fresnel 权重，在双色自发光和白色 GGX Glossy 之间混合。高光中心由 139.0 上升到 199.9，壶腹测线低于 92 的位置从 716 行变为 717 行。再把反射粗糙度从 0.22 提到 0.56 得到 [09](图/Haze.png)，高光降至 163.0，分界仍在 717 行。

这把壶可以独立控制明暗分区和反射清晰度。混合分支含固定色自发光，按相机射线分流，不能据此宣称整个材质物理守恒。此处的 Fresnel 混合也不同于 Principled 内置涂层。

## 五、两份实际场景用到了什么

从活跃材质输出回溯上游连接，统计网格实际材质槽使用的不同材质。保留[庭院节点记录](核验/Study_HY.json)与[街道节点记录](核验/Study_SS.json)。计数代表节点连接，不是每个像素中的贡献占比。

- **篁影小庭**　59 个材质中 46 个直接输出 Principled，12 个将其与 Translucent 混合，另 1 个用于体积散射。36 个材质接有 Bump。Slab0 使用纹理控制粗糙度，涂层权重 0.30。Jade pool 的 IOR 是 1.333，但金属度 0.33、透射权重 0、涂层权重 0.59，属于反射外观近似。真实清水不能据此取金属度。
- **汐见坂**　425 个材质中，280 个由 Emission 加 Diffuse BSDF 输出，145 个直接由 Emission 输出。Paint·241d2a 的发光强度接 Is Camera Ray。场景借助自发光色与受光漫反射控制明暗，不能概括成整场景都用阈值色带。两个场景均用 Cycles，街道用 Standard，庭院用 AgX。不同场景不能直接拿显示像素判断材质强弱。

## 六、复现实验

用 Blender 5.2.5 LTS 打开 TeaStudy.blend，默认第 8 帧。直接输入 1–9 并按 F12。每帧是一个独立预设。材质“01 / Glaze”左侧七个绿色数值节点依次控制分色、叠加反射、粗糙度、金属度、偏移、过渡半宽及涂层。节点关键帧使用常量插值。无外链、付费插件或生成脚本依赖。桌面看图可打开“对照.html”，选择项目、拖动分界或切换整幅。

固定 1280 × 960，Cycles CPU，32 采样，种子 51，降噪开启，AgX Medium High Contrast，曝光 0。壶身线性底色 (0.029, 0.195, 0.165)，摄影机 69 mm。左前暖色柔光箱、侧面冷光、背光和背景灯均固定。

用 Python 3、NumPy 和 Pillow 运行 `python measure.py`。以左上为原点，右下界不含。8 位 PNG 显示明度用 0.2126 R + 0.7152 G + 0.0722 B。高光中心、邻区与壶腹依次取 [566,585)×[536,555)、[504,533)×[509,529)、[522,544)×[605,625)。测线在 x = 605–611 上逐行取均值，y = 610–746。PNG 读数只用来比较显示效果。白炉积分与分色函数直接用浮点数运算。全程离线，未运行 Unity。

[来源与 SHA256](核验/出处.tsv)记录公开资料及历史源件的位置。打包副本保留两份材质记录，历史场景文件仍归各自项目。
