# 雨宫莲 · 秀尽学园冬季校服 R03

2026-12-20　静态角色建模练习。沿用用户提供的正侧面设计，保留眼镜和上一版的正面五官比例。本轮重做侧脸、颈肩、两只手与站姿。

[打开离线 3D 对比](查看模型.html)　·　[侧脸与正面对比](预览/00_Profile.png)　·　[手部对比](预览/00_Hands.png)　·　[全身对比](预览/00_Body.png)

浏览器打开查看页后，选择「侧脸」「左手」或「右手」，用左上角的 R02、R03 切换版本。拖动旋转，Shift 加拖动平移，滚轮缩放。切换版本保留旋转角度、缩放及眼镜状态。手部视图随姿势重新居中。线框显示导出三角面，查看编辑用的四边面请打开 Blender 源件。页面嵌入两份 GLB，无需联网。没有 WebGL 2 时提供新版全身、面部、摘戴眼镜的静帧。

## 造型与复查

- **侧脸**　对照[官方全身正侧面](https://p5a.jp/assets/img/character/stand_ren.png)、[多角度头部设定](https://p5a.jp/assets/img/character/up_ren.png)与[第 1 集侧面剧照](https://p5a.jp/assets/img/story/01/03.jpg)。分别处理眉骨到鼻根的深度、鼻尖到嘴唇的折线、下巴底面和耳下的下颌转折。收拢后脑发量，重排耳边发束，调整颈部前倾和立领角度。见[侧面近景](预览/10_Profile.png)和[正面戴镜、转头、摘镜](预览/03_Eyewear.png)。
- **双手**　参照 [CSDA 手部建模课程](https://www.cs22.space/making-hands-tutorial)的指间连接与拇指并入手掌步骤，重建虎口和指根。按 [Proko 手势课程](https://www.proko.com/course-lesson/how-to-draw-expressive-hands)核对指节弧线、手腕方向和指尖错落，再按[手指体块示范](https://www.proko.com/course-lesson/how-to-draw-hands-details-for-realistic-hands/)区分指腹和指背。查阅了 [pixiv 的 VRM 示例](https://github.com/pixiv/three-vrm/tree/dev/packages/three-vrm/examples/models)中各指节的位置。没有复制第三方模型、贴图或骨架。见[着色近景](预览/09_Gesture.png)、[手部白模](预览/11_ClayHand.png)与[三角线框](预览/12_WireHand.png)。
- **身体**　参考原图的站姿，自行安排双腿重心和双臂弯曲，修改肩斜、袖口、肘部衣褶和裤腿，鞋面改成系带式，减薄鞋底。见[全身与肖像](预览/01_Portrait.png)、[四面图](预览/02_Views.png)、[高领和校章](预览/04_Crest.png)、[皮鞋](预览/05_Shoes.png)。还可核对[全身白模](预览/06_Clay.png)、[头部白模](预览/06_ClayHead.png)、[全身线框](预览/07_Wire.png)、[头部线框](预览/08_WireHead.png)。

## 制作与验收数据

| 项目 | R02 | R03 |
| --- | ---: | ---: |
| 带眼镜全身三角面 | 36,794 | 39,584 |
| 单手三角面 | 1,272 | 2,072 |
| 单手连通部分 | 15 | 1 |
| 左手、右手自相交三角面候选对 | 336、359 | 0、0 |
| 源件总顶点 | 19,541 | 20,948 |
| GLB 导回顶点 | 25,148 | 26,968 |

[分件旧版](预览/R02-count.json)　·　[分件新版](预览/R03-count.json)　·　[手部检查](预览/hands.json)　·　[源件与导回检查](预览/audit.json)

按未启用渲染描边的基础网格计数。两手共增加 1,600 个三角面，全身增加 2,790 个。单手在 Blender 源件有 988 个四边面。手部对照采用相同尺度、方向并分别按手居中。先按共边关系检查连通部分，再将网格副本三角化，用 BVH 检查没有共用顶点的相交三角面对。旧版多层部件之间的重叠也计入，这个数值无法代表肉眼可见的瑕疵数量。新版双手均未检出非流形边，双手与外套主体、翻领、裤腰和两条裤腿的静态相交检查为零。袖口与手腕保留正常套接。

源件有 32 个可编辑网格、21,312 个多边形，其中四边面 18,272 个。FBX 和 GLB 均导出为主体、镜架、镜片三个网格。GLB 含四种材质及五个图元组，顶点数量会因 UV 与属性边界而变化。两种格式均已重新导入 Blender，三角面和尺寸一致，未检测出孤立顶点、零面积三角面或退化 UV 三角面。

## 源件、导出和依赖

| 文件 | 使用说明 |
| --- | --- |
| [Ren_Shujin.blend](交付/Ren_Shujin.blend) | Blender 5.2.5 LTS。贴图已打包。按 F12 查看 Cycles 分色与描边。相机 08、09、10 分别看侧脸、左手和右手。实体视口隐藏透明片，关闭大纲里 `R \| 02 Eyewear` 集合的视口和渲染即可摘镜。 |
| [Ren_Shujin.glb](交付/Ren_Shujin.glb) | 内嵌纹理，使用顶点色和 KHR_materials_unlit 保存固定明暗。查看页额外处理边缘亮度。[导回全身](预览/import_glb.png) · [脸](预览/head_glb.png) · [手](预览/hand_glb.png) |
| [Ren_Shujin.fbx](交付/Ren_Shujin.fbx) | 请与 [Textures](交付/Textures/) 一起移动。基础色与 UV 已保留，目标引擎需另配分色、描边和透明材质。导回检查用无光照基础色并隐藏透明片。[全身](预览/import_fbx.png) · [脸](预览/head_fbx.png) · [手](预览/hand_fbx.png) |

Blender 中按米制作，含发梢高约 1.797 米，正面朝 −Y，脚底在 Z=0。导出后 Y 朝上。角色主体为 `Ren_Shujin_Winter`，`Ren_Wellington_acetate` 和 `Ren_Wellington_clear_lenses` 共用鼻桥原点，可一起移动或隐藏。

`REN P_Tailoring`、`REN P_Iris`、`REN P_Plaid` 分别使用 [2048 图集](交付/Textures/Ren_Tailoring.png)、[512 虹膜](交付/Textures/Ren_Iris.png)、[512 格纹](交付/Textures/Ren_Tartan.png)。共用色块的 UV 有意重叠，格纹按 Repeat 平铺。薄片按双面显示。镜片 `REN P_Clear` 基础透明度约 0.036，建议关闭深度写入。

头发、眼部与五官线条沿用分件设计。侧面发束、固定神态与二维原画仍有差别。没有口腔、骨架、蒙皮或表情形态键。尚未检查握拳、眨眼等变形，未接入 Unity 或测量实机性能。角色设计归原权利人，本次个人练习不附商用或公开再分发授权。
