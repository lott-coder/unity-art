# 雨宫莲 · 秀尽学园冬季校服

2026-12-20　R01　独立建模练习，静态全身角色。默认戴镜，校章位于角色左胸。设计依据为用户提供的正侧面图。背面、部分发束、鞋面结构和站姿为这次练习的补全。

## 看模型

直接打开 [查看模型.html](查看模型.html)。页面已嵌入本次交付的 GLB，不需要联网。拖动旋转，滚轮缩放，按住 Shift 拖动平移。选择全身、面部、校章或皮鞋，右上角切换眼镜。复位会对正当前部位。没有 WebGL 2 时显示全身与面部静帧，仍可摘戴眼镜。

[全身与肖像](预览/01_Portrait.png) · [四个方向](预览/02_Views.png) · [戴镜与摘镜](预览/03_Eyewear.png) · [制服细节](预览/04_Crest.png) · [皮鞋](预览/05_Shoes.png)

[全身白模](预览/06_Clay.png) · [面部白模](预览/06_ClayHead.png) · [全身三角线框](预览/07_Wire.png) · [面部三角线框](预览/08_WireHead.png)

## 交付文件

| 文件 | 用途与注意事项 |
| --- | --- |
| [Ren_Shujin.blend](交付/Ren_Shujin.blend) | Blender 5.2.5 LTS，可编辑网格和 Cycles 材质，贴图已打包。按 F12 看正式描边与分色。实体视口下隐藏透明镜片，保留镜框。若要摘镜，在大纲中禁用整个 `R \| 02 Eyewear` 集合，渲染与视口都要关闭。 |
| [Ren_Shujin.glb](交付/Ren_Shujin.glb) | 内嵌贴图，固定明暗使用顶点色与 KHR_materials_unlit。适合独立查看，光照不会随环境重算。 |
| [Ren_Shujin.fbx](交付/Ren_Shujin.fbx) | 三角化静态网格，贴图使用相对路径。请连同同级 [Textures](交付/Textures/) 文件夹一起移动。FBX 保留基础色和 UV，Cycles 描边、分色与环境遮蔽需在目标渲染管线配置。 |
| [核查记录](预览/audit.json) | Blender 源件及 FBX、GLB 重新导入的尺寸、分件、三角面、UV 和纹理读数。 |

### 接入信息

模型脚底贴合 Z=0，Blender 中正面朝 −Y，按米建模，含发梢约 1.782 米。这是制作尺度。两份导出均为 Y 向上。28 个网格，源件 51,829 个顶点、46,787 个四边面。导出 100,602 个三角面。GLB 因 UV 与属性边界拆分，重新导入有 67,112 个顶点。

- 眼镜分件 `Ren_Wellington_acetate` 与 `Ren_Wellington_clear_lenses` 共用鼻桥处的原点。关闭两件即可摘镜。
- `REN P_Tailoring` 使用 [色板图集](交付/Textures/Ren_Tailoring.png)，`REN P_Iris` 使用 [虹膜图](交付/Textures/Ren_Iris.png)，`REN P_Plaid` 使用 [格纹图](交付/Textures/Ren_Tartan.png)。格纹按 Repeat 平铺，其他部位共用色块，UV 存在有意重叠。没有单独的光照贴图 UV。
- 在目标引擎中应为 `REN P_Clear` 使用透明材质，基础透明度约 0.036，关闭深度写入。制服搭片与眼部曲面使用双面显示。格纹远处出现闪烁时检查 Mip 和各向异性过滤。
- 角色为分件静态造型，眼白、虹膜及五官线条沿脸部曲面独立建模。没有骨架、蒙皮、口腔、表情形态键或服装下的完整裸模。进入动画制作前需为相应变形区重新整理拓扑。未接入 Unity，未验证变形、性能或引擎内渲染。

## 制作依据与核验

[用户原图](设计/01_用户提供.png) · [戴镜补充设定](设计/02_戴镜补充设定.png)。补充设定为根据原图生成的辅助图，成品预览均由实际网格渲染。眼镜按 [COSPA 主人公眼镜](https://www.cospa.com/cospa/detail/id/00000073426) 的威灵顿轮廓调整，未照搬实物尺寸。胸章按 [COSPA 校章](https://www.cospa.com/cospa/detail/id/00000073150) 核对三道折线和弧形校名。对照 [pixiv 的 VRM 实例](https://github.com/pixiv/three-vrm/tree/dev/packages/three-vrm/examples/models) 的面部、眼部和发束分件方式，仅作结构检查。没有导入第三方角色模型和游戏贴图。

[FBX 导回基础色](预览/import_fbx.png) 采用无光照贴图预览并隐藏透明镜片，用来检查 UV 和贴图归属。[GLB 导回结果](预览/import_glb.png) 使用内嵌材质。白模和线框图关闭了镜片与渲染描边。作品沿用《女神异闻录5》角色设计，供本次个人练习，不附原作商业或公开再分发授权。