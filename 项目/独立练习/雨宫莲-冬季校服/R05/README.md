# 雨宫莲 · 秀尽学园冬季校服 R05

2026-12-20　修复鼻孔和嘴线悬空。基于用户提供的角色设定和 R04 源件，保留 T Pose 和自然站姿。

[离线查看模型](查看模型.html)　·　[同机位修复对照](预览/00_Fit.png)　·　[全身](预览/01_TPose.png)　·　[正侧脸](预览/02_Side.png)　·　[正脸](预览/03_Face.png)　·　[斜侧脸](预览/04_Angle.png)　·　[自然站姿](预览/05_Standing.png)　·　[肖像](预览/06_Portrait.png)

## 怎样检查

在查看器里选择「鼻唇」直达 90° 近景。水平拖动，检查远侧鼻孔是否被鼻尖遮住、嘴线能否始终收在唇部轮廓内。「原色」查看贴图，「线框」查看实际导出三角面。也可切换姿势、摘戴眼镜、改变主光方向和开关投影。查看器内嵌两份 GLB。没有 WebGL 2 时仅提供全身、面部和摘戴眼镜的静帧。

R04 的鼻孔与嘴线是独立面片。[顶点到面部的最近距离](预览/gap4.json)分别为 1.19～1.52 毫米与 1.50～1.83 毫米。本轮将原正面线形投到脸部连续的 UV 区域，使用原有 2048 图集上方的空白区。删除原先 20 个四边面。原有脸部形状、眼镜和灯光保留。可看[反侧](预览/R05-back.png)与[越过正侧后的轮廓](预览/R05-past.png)。

## 文件与编辑

| 用途 | Blender 源件 | GLB | FBX |
| --- | --- | --- | --- |
| 中立姿势 | [Ren_TPose.blend](交付/Ren_TPose.blend) | [内嵌贴图](交付/Ren_TPose.glb) | [外置贴图](交付/Ren_TPose.fbx) |
| 自然站姿 | [Ren_Standing.blend](交付/Ren_Standing.blend) | [内嵌贴图](交付/Ren_Standing.glb) | [外置贴图](交付/Ren_Standing.fbx) |

- Blender 5.2.5 LTS，每份源件有 31 个网格、11 个相机，贴图已打包。用相机 `11 Nose and lips` 检查正侧面。选 `Face | sculpt`，在 [Ren_Tailoring](交付/Textures/Ren_Tailoring.png) 上方编辑鼻孔和嘴线。白模和未显示贴图的视图里看不到这三条线。
- F12 渲染使用 Cycles。旋转 `Key | Sun` 调整主光。关闭 `R | 02 Eyewear` 的视口和渲染开关可摘镜。初始视口隐藏透明镜片，渲染保留。
- FBX 与同级 [Textures](交付/Textures/) 一起移动。请用 R05 的贴图，旧图集没有鼻孔与嘴线。GLB 和 FBX 按主体、镜框、镜片分件。引擎端需配置灯光、卡通材质、双面薄片和透明镜片。图集外另有 [虹膜](交付/Textures/Ren_Iris.png)和 [格纹](交付/Textures/Ren_Tartan.png)。

## 复查结果

每版含镜 38,376 三角面，摘镜 36,548。源件和两种导出格式都检查了鼻孔两点、嘴线五点的 UV 与对应颜色。在两份源件中逐一比对保留网格的顶点和面连接，结果与 R04 一致。

| 姿势 | 数据 | 回读近景 |
| --- | --- | --- |
| T Pose | [面数](预览/P-count.json) · [手部与灯光](预览/P-check.json) · [UV 与回读](预览/P-audit.json) | [GLB 正侧面](预览/P-profile_glb.png) · [FBX 正侧面](预览/P-profile_fbx.png) · [GLB 正面](预览/P-front_glb.png) · [FBX 正面](预览/P-front_fbx.png) |
| 自然站姿 | [面数](预览/S-count.json) · [手部与灯光](预览/S-check.json) · [UV 与回读](预览/S-audit.json) | [GLB 正侧面](预览/S-profile_glb.png) · [FBX 正侧面](预览/S-profile_fbx.png) · [GLB 正面](预览/S-front_glb.png) · [FBX 正面](预览/S-front_fbx.png) |

本练习为静态闭口造型，无口腔、骨骼、蒙皮和表情形态键。眼眉等其他分件未调整。未接入 Unity 或验证说话、张嘴等动态表情。角色设计归原权利人，本练习不附带商用或公开再分发授权。
