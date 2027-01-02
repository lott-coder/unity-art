# 第七课 · 金轮为什么会发暗

2026-12-29　[正面](证据/茶筒/near.png) · [右光](证据/茶筒/right.png) · [拉远](证据/茶筒/far.png) · [与 Blender 对位的方图](证据/茶筒/matched.png) · [可编辑工程](实件/) · [运行记录](证据/实测.txt)

把同一把盖钮、同一段金圈和三只飞鸟当作观察点。近看应先分清木盖、铜口与漆面，远看至少要认出金轮和前后山形。木纹、掐丝和飞鸟分别检查，不以轮廓可读代替细纹达标。

## 先修位置，再判断光泽

[初版](证据/茶筒/before.png)只在盖沿见到木纹，盖顶近乎一片平色。FBX 默认朝向在这个相机下还让主图案朝后，先把场景实例绕 Y 旋转 180°，两次都用这一面比较。换回修正顶面 UV 的[同条件复拍](证据/茶筒/aniso4.png)，双金圈、中心细圈和横向木纹一起出现。两次都用各向异性级别 4，三张贴图不动。盖顶 500 × 72 区域有 16,712 像素在至少一个通道相差超过 5，山景 480 × 370 区域逐像素一致。由此排除了整张底图重画的必要。本次只保留初版图和原交接指纹，初版 FBX 的 SHA-256 为 07f170264ab9fe8f7ab8a1a04034557cb01272edc58ebbcac2f68eb79e2aaec4。

[方图](证据/茶筒/matched.png)按源相机设 960 × 960、俯角 16°、目标高 0.084 m、垂直视场角 23.64298°。与离线图对位可查山峰、金轮、木盖纹理位置。Unity 的窗形倒影较暗，木盖右缘亮带较弱，投影更硬。两边光源、反射环境、显示变换不同，无法据此单独反推粗糙度误差。[侧面](证据/茶筒/side.png)和[背面](证据/茶筒/back.png)可看山形绕接、局部脱漆及内外金线走向。

## 哪一步改变了材质

| 只改一项 | 同机位实拍 | 观察与决定 |
| --- | --- | --- |
| 光滑度改读底色 Alpha | 四档曲面 [正接](证据/试片/near.png) / [误接](证据/试片/wrong.png)，茶筒 [左光误接](证据/茶筒/wrong.png) / [右光误接](证据/茶筒/wrong-right.png) | 试片的四条金带原本由清晰倒影逐渐变宽，误接后都映出硬边。茶筒的木盖也突然像亮漆，金轮上横跨一条明暗分界。底图只有 RGB，取不到设计的光滑度变化。保留金属图 Alpha，并核对实际关键字。 |
| 环境反射强度从 0.77 降为 0 | [左光关闭](证据/茶筒/no-reflect.png) / [右光关闭](证据/茶筒/no-reflect-right.png)，对照 [左光恢复](证据/茶筒/near.png) / [右光恢复](证据/茶筒/right.png) | 金轮大面积变暗，仍能看见主灯在上口移位。换灯无法补回原来的宽倒影。金轮局部平均绝对通道差为 62.95。先核对实际反射源、强度和有效范围，避免把金属改成漫反射来补亮。 |
| 法线强度从 1 降为 0 | [左光](证据/茶筒/no-normal.png) / [右光](证据/茶筒/no-normal-right.png) | 上口掉漆处的碎亮点与木孔变化比大面积山景更明显。两种光向下保留 1。此项只验法线强弱，不能单凭这两张判明绿通道方向。 |
| 最大可用 mip 从 0 限到 2 | [近](证据/茶筒/quarter.png) / [远](证据/茶筒/quarter-far.png)，对照 [原近景](证据/茶筒/near.png) / [原远景](证据/茶筒/far.png) | 近景小鸟发虚、金轮外弧阶梯化，下缘双排菱纹粘成宽带，420 × 70 区域平均绝对通道差 13.32。远景仍能读金轮和山形，飞鸟、双圈已不适合作远景识别依据。试片[近景降级](证据/试片/quarter.png)也丢失梳纹，对照[原远景](证据/试片/far.png)与[降级远景](证据/试片/quarter-far.png)，距离会改变降级损失。近看保留全级。 |
| MSAA 与各向异性分别复测 | [2×](证据/茶筒/msaa2.png) / [4×](证据/茶筒/msaa4.png) / [8×](证据/茶筒/near.png)，各向异性设 4 的 [近](证据/茶筒/aniso4.png) / [远](证据/茶筒/aniso4-far.png) | MSAA 差别集中于外轮廓及几何折边。各向异性设置由 4 到 16 后，近景仅 263 个像素任一通道相差超过 5，远景 8 个。保留 8× 和 16 作为本次单件观察条件。极斜视的顶圈仍有细微断续感，未将这些设置推荐为项目预算。 |

[读数](证据/读数.tsv)为原始 PNG 左上为零的像素矩形，宽高不含右下边界。平均绝对通道差取 8 位 RGB 全通道，不代表线性亮度或审美评分。全帧计数包含地面，关闭环境反射也影响台面。恢复条件后[末帧](证据/茶筒/final.png)与近景每通道差最多 1。另开无缓存副本重新导入、打包、运行，18 个相同条件逐一复拍，[逐图差值](证据/复测.tsv)最大 1/255。取图试跑时曾有新尺寸第一帧全黑，改为显式创建渲染目标、按尺寸预热并检查实际像素，剔除了空帧。

## 对标的边界

器物收口与材质分区沿用[外部原件核验](../对标/外部核验.md)第 28～29 行 JB 与 JR。铜罐盖、身分网格并有共享图源，铜面的连续大形仍能跨过局部斑驳阅读。本件需要多读一层木盖，保留铜口的亮暗双线，在[远景右光](证据/茶筒/far-right.png)复核木盖不与筒身并成一片。原作整件评价没有覆盖本次换灯、贴图降级或 Windows 管线，单件品质不能靠这份记录签收。

为复查**环境反射缺失**，另选 [Microsoft 的 WaterBottle 原件](https://github.com/KhronosGroup/glTF-Sample-Assets/blob/6927e3f720516e33929f0361d564a2c075f4b3d2/Models/WaterBottle/glTF/WaterBottle.gltf#L104-L138)和 [OpenUSD #1174 的复核](https://github.com/PixarAnimationStudios/OpenUSD/issues/1174#issuecomment-620958648)。mistafunk 报告接入金属后变暗，JoshuaSenouf 与 spiffmon 分别从反射内容和灯光选项核对。旧库和本次锁定版 glTF、网格、底色、ORM、自发光逐文件哈希相同，法线不同，未用旧版反馈评价法线细节。[原件与许可](https://github.com/KhronosGroup/glTF-Sample-Assets/blob/6927e3f720516e33929f0361d564a2c075f4b3d2/Models/WaterBottle/README.md#legal)为 Microsoft、2017、CC0。仅在单独研究副本转换并渲染，保留[出处与文件哈希](证据/水瓶/出处.tsv)和本次实拍。工程不含水瓶资产。

原件 2,549 顶点、4,510 三角面。按三角形中心 UV 抽查 400 个瓶身金色区样本（局部 Y 为 0 至 0.06 m），ORM 中位数分别为 255、88、255。对照 [Khronos 图 14b～14e](https://github.com/KhronosGroup/glTF-Tutorials/blob/main/gltfTutorial/gltfTutorial_014_AdvancedMaterial.md)，读取原图与 UV 后将 R、G、B、A 依次打包为金属、遮蔽、粗糙度、1 减粗糙度，统一到下述 Standard。原网格按节点旋转、翻转 V、统一高度到 0.18 m，切线由导入器重算。比较 [左灯](证据/水瓶/near.png) / [关反射](证据/水瓶/no-reflect.png)、[右灯](证据/水瓶/right.png) / [关反射](证据/水瓶/no-reflect-right.png)，瓶肩小亮点仍在，瓶身宽亮带消失。与茶筒观察一致。[远景](证据/水瓶/far.png)只对照大面积分区。此技术样例只验证反射路径，未替代成熟器物的品质对标。

## 如何复看

- 复制[实件](实件/)到独立、无目录联接的工作目录，用 [Unity 2022.3.52f1c1](实件/ProjectSettings/ProjectVersion.txt) 打开 [Tide](实件/Assets/Scenes/Tide.unity) 或 [Swatch](实件/Assets/Scenes/Swatch.unity)。这是独立练习工程，无 ParrelSync、无共享 Assets 或 ProjectSettings。两个场景的材质、引用、相机、灯、反射环境均已保存，不依赖脚本运行。只读查看可直接使用本页图片。默认构建入口为 Tide。
- [茶筒](实件/Assets/Surface/Tide.fbx)沿用[交接](../交接/)的 1 个网格、1 个材质槽。导入后 8,975 顶点、15,316 三角面，宽深 0.1367 m、高 0.1747 m。三张 2048²，12 级 mip，三线性、无压缩。底色为 sRGB，金属光滑图为线性数据，法线以 Normal Map 导入，不翻绿。按 Player 报告的 RGB24、两张 RGBA32 加完整 mip 理论约 58.67 MiB，显存对齐及驱动占用未测。旧实验日志的 memory=0 是未取得读数。
- 核对[材质](实件/Assets/Surface/Tide.mat)第 15～16、28、48、52、70、77 行。Standard 的 _METALLICGLOSSMAP 生效，_SMOOTHNESS_TEXTURE_ALBEDO_CHANNEL_A 关闭，R 决定金属，A 乘光滑度比例。本机 Editor/Data/CGIncludes/UnityStandardInput.cginc 第 151～171 行有切换分支，UnityStandardCore.cginc 第 226～235、438～440 行接入反射与直接光。[版本和哈希](证据/校验.tsv)列出原文件。[Unity Metallic 手册](https://docs.unity3d.com/2022.3/Documentation/Manual/StandardShaderMaterialParameterMetallic.html)用于核对含义。不同管线需重新读实际 Shader。
- [实测摘录](证据/实测.txt)第 82～115 行记录 Windows x64 后台 Player、RTX 4060 Laptop、D3D11、内置 Forward、Linear、Ultra、无 HDR 后处理。相机直出 1920 × 1080、sRGB、8× MSAA、无动态缩放。主灯欧拉角 (29°, ±43°, 0°)，反射使用自制 [Softbox](实件/Assets/Surface/Softbox.hdr) 卷积成 512 六面图。阴影 Very High、4 级、距离 1.95 m，分割为 0.25、0.40、0.65。相机始终看向 (0, 0.091, 0)，视场角 24°，机位随距离见摘录。第 139 行起为重开复测。记录中的原日志路径用于追溯临时实验，不影响工程复现。
- 自动复测仅在副本中进行。将[检查工具](复测/CheckPlayer.cs)放入副本 Assets/Editor，[取图工具](复测/ExposureTest.cs)放入副本 Assets，另把复测目录的 Diagnostic.mat 和同名 .meta 放入副本 Assets/Resources。使用后台命令参数 -batchmode -force-d3d11 -projectPath 副本绝对路径 -executeMethod CheckPlayer.Verify -quit。默认验茶筒，环境变量 LAB_SWATCH 设为 1 验试片。隐藏运行副本同级 build/SurfaceTest.exe，加 -batchmode -force-d3d11 -screen-fullscreen 0 -screen-width 1920 -screen-height 1080，约每 12 帧采一张到同级 record。复测组之间另存上次出口。检查工具只读场景和构建，取图工具在 Player 中切换已有材质与观测条件，读回相机渲染纹理。用 Python、Pillow 和 NumPy 运行[读数脚本](复测/measure.py)可复算本页的差异并比对四份交接源件。
- 本课覆盖本机独立样场的自动静帧复验。正式游戏工程、不同管线、平台压缩、运动连续性、真人辨识与性能预算均未验。

[顶圈复验](顶圈复验/README.md)另查线宽与间距同时增大后的近景、远景和低斜视表现。
