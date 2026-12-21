# 雨宫莲 · 秀尽学园冬季校服 R04

2026-12-20　根据用户提供的正侧面设定制作的个人建模练习。主文件为 T Pose，另保留自然站姿供对照。两份均为静态模型，各自可编辑，未绑定骨架。

[打开离线查看器](查看模型.html)　·　[光照对照](预览/00_Light.png)　·　[T Pose 正面](预览/01_TPose.png)　·　[斜侧](预览/02_TAngle.png)　·　[背面](预览/03_TBack.png)　·　[手腕](预览/04_Wrist.png)　·　[站姿](预览/05_Standing.png)　·　[肖像](预览/06_Portrait.png)

## 判断阴影从哪里来

1. 在查看器中选择「面部」，左右拖动「主光方向」。从镜框下缘看脸颊投影换边，再看刘海、鼻尖与下颌。
2. 关闭「投影」，遮挡投下的影子会消失。转向光源的脸颊依然比背光的一侧亮，这是表面受光的变化。
3. 选择「原色」关闭光照。眉眼、鼻孔、口线、发束分色和衣料纹理保留。切换「摘下眼镜」可以单独检查眼周。
4. 拖动旋转，滚轮缩放，按住 Shift 拖动平移。切换姿势会重新居中到当前部位。线框显示导出三角面。查看器内嵌两份 GLB，无需联网。浏览器缺少 WebGL 2 时仅能查看 T Pose 的全身和面部静帧，支持摘戴眼镜。

本轮移除鼻侧、下巴与颈下等处模拟阴影的面片，移除部分衣褶暗条和旧的固定顶点明暗。保留脸部线条与衣物结构细节。Blender 中由 Cycles 主光计算投影，正面补光不投影，材质控制分色和高光。光照对照图锁定正面机位，左右主光方位各 34°、仰角 19°，中间仅显示基础色。查看器使用独立的 WebGL 实时阴影与分色，和 Cycles、引擎中的亮度边缘会有差异。

## 选择文件

| 用途 | Blender 源件 | GLB | FBX |
| --- | --- | --- | --- |
| 中立姿势，检查对称和后续绑定准备 | [Ren_TPose.blend](交付/Ren_TPose.blend) | [内嵌贴图](交付/Ren_TPose.glb) | [外置贴图](交付/Ren_TPose.fbx) |
| 角色展示，核对原画轮廓 | [Ren_Standing.blend](交付/Ren_Standing.blend) | [内嵌贴图](交付/Ren_Standing.glb) | [外置贴图](交付/Ren_Standing.fbx) |

- **Blender 5.2.5 LTS**　源件各有 32 个网格、10 个检查机位，3 张贴图已打包。按 F12 看灯光效果，旋转 `Key | Sun` 再渲染可改变受光方向。初始实体视口用工作室照明，透明镜片在视口隐藏，渲染保留。在大纲中同时关闭 `R | 02 Eyewear` 集合的视口和渲染可摘镜。
- **交换格式**　导出后为角色、镜框与镜片三个网格。一起开关 `Ren_Wellington_acetate` 和 `Ren_Wellington_clear_lenses`，两者共用鼻桥原点。使用基础色、法线与 UV。GLB 无固定顶点光色或无光照扩展。FBX 请与同级 [Textures](交付/Textures/) 一同移动。引擎端需按目标光照设置卡通材质、双面薄片和透明镜片，镜片基础透明度约 0.036。贴图为 [2048 图集](交付/Textures/Ren_Tailoring.png)、[512 虹膜](交付/Textures/Ren_Iris.png)和 [512 格纹](交付/Textures/Ren_Tartan.png)，格纹重复平铺，色块 UV 允许复用。
- **姿势**　T Pose 版双臂水平、掌心向下、指间分开、双脚朝前。自然站姿单独保留。两份没有可供切换姿势的共用骨架。[Unity Humanoid 的 Avatar 配置](https://docs.unity3d.com/6000.0/Documentation/Manual/ConfiguringtheAvatar.html)要求 T Pose，已绑定的其他姿势可在配置时校正。[Epic 的动画重定向示例](https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine)也展示了 A Pose 和 T Pose 之间的对应关系。

## 验证范围

各版含发梢高约 1.797 米，含镜 38,416 三角面，摘镜 36,588，较 R03 含镜减少 1,168。Blender 中脚底位于 Z=0，面朝 −Y。源件各有 20,165 个网格顶点，导回 GLB 后因属性拆分各有 25,797 个。两种格式分别回读，面数和尺寸一致，未发现零面积三角面、松散顶点或退化 UV 三角形。

| 版本 | 分件与读数 | 导回画面 |
| --- | --- | --- |
| T Pose | [面数](预览/P-count.json) · [手部与对称性](预览/P-check.json) · [回读](预览/P-audit.json) | [GLB](预览/P-import_glb.png) · [FBX](预览/P-import_fbx.png) · [GLB 脸部](预览/P-head_glb.png) · [FBX 脸部](预览/P-head_fbx.png) |
| 自然站姿 | [面数](预览/S-count.json) · [手部与光照](预览/S-check.json) · [回读](预览/S-audit.json) | [GLB](预览/S-import_glb.png) · [FBX](预览/S-import_fbx.png) · [GLB 脸部](预览/S-head_glb.png) · [FBX 脸部](预览/S-head_fbx.png) |

正侧面造型沿用前轮练习。五官线条、头发和服装仍为分件，表情固定，无口腔、蒙皮或表情形态键。未验证肩肘抬放、手指弯曲等动态变形，未接入 Unity 或测试实机性能。角色设计归原权利人，本练习不附带商用或公开再分发授权。
