# 听秋小院 · 制作与复查

2026-12-22 独立练习。目标是从西门看见茶堂，在院心分清茶席与上阶路线，回望能找到出口。[设定图](../设定/听秋-空间设定.png) · [最终总览](../预览/TingQiu_Overview.png) · [Unity 总览](../预览/Unity-听秋小院.png)

## 先查什么

原件只读。复查了《0 A.D.》汉代建筑在[固定版本](https://github.com/0ad/0ad/commit/ada66555aa69e10782552ab98a5ffad769d72d42)下的以下内容。右栏为实际取样的 SHA-256。

| 文件和观察 | SHA-256 |
| --- | --- |
| [house.xml 第 7–20、54 行](https://github.com/0ad/0ad/blob/ada66555aa69e10782552ab98a5ffad769d72d42/binaries/data/mods/public/art/actors/structures/han/house.xml#L7-L20) 共用建筑底色、法线和高光，A 型另配遮蔽图 | `0941c3fcf5df703186c5c34d2e0c8ae6899f9024a248621e63115089bdd2f4e4` |
| [A 型民居网格第 58–62 行](https://github.com/0ad/0ad/blob/ada66555aa69e10782552ab98a5ffad769d72d42/binaries/data/mods/public/art/meshes/structural/han_house_a.dae#L58-L62) 1000 个三角面，两套纹理坐标 | `15b31caf4cb4415c7bd7a285e497a526a297b4f23064de0bd25f7f22e8119e4c` |
| [汉式建筑图集](https://github.com/0ad/0ad/blob/ada66555aa69e10782552ab98a5ffad769d72d42/binaries/data/mods/public/art/textures/skins/structural/han_struct_02.png) 2048 × 1024，瓦、木、粉墙各占不同区域 | `ea99d9f7752559732d9a45ceda8eaf170d9cc795dee2ffcb4567f4f378506c76` |
| [temple.xml 第 6–17 行](https://github.com/0ad/0ad/blob/ada66555aa69e10782552ab98a5ffad769d72d42/binaries/data/mods/public/art/actors/structures/han/temple.xml#L6-L17) 两盏灯分别挂接，共用同一建筑图集 | `eb74af3ebac4ef90b85194d830afa8f63e4dd233680fa241a65b5541829c3d36` |

民居是俯视远景，庙宇重在建筑识别，和本次近距离进院观察有差异。[模型合入记录](https://github.com/0ad/0ad/commit/92f04fb17004ba392f4a386fd7bcbed298875eaf)可复核多人参与，未找到针对同条件下院内遮挡和导向的多人评审。两者仅作材质组织和分件的技术调查。历史练习仅提供检查办法，同视距成品质量对标证据仍缺。没有移入外部模型、纹理或代码。

## 从灰模到成品

| 检查 | 结论与边界 |
| --- | --- |
| [近树方案](TreeNear.png)与[靠墙方案](Gray.png)，同角度看[近树入口](EntryNear.png)和[靠墙入口](GateBlock.png) | 灰模树位横向相差 1.08 米，树往内移时主干与石桌在进门画面里靠得更近。定稿向西再让开，树根放在石路以外。[上阶](StepsBlock.png)与[回望](ReturnBlock.png)复核主要开口。 |
| [穿瓦初版](PorchStudy.png)与[弯椽](PorchTen.png) | 直椽沿弧形屋面两端连线穿出。改按瓦面取样后复看屋脊和檐口，最后收短两侧山墙横木。 |
| [十边瓦垄](RoofTen.png)与[五边瓦垄](RoofLow.png)，[近看十边](PorchTen.png)和[近看五边](PorchLow.png) | 固定机位和光照，茶堂阶段从 65,706 面降至 57,786 面，节省 7,920 个三角面。保留独立滴水端头与弯曲轮廓，采用五边截面。 |
| [东南光](Garden.png)与[西南光](WestSun.png) | 仅转太阳，西南光把树影投到台阶和茶席。定稿另调天光、补光与背景。Unity 再对照[首轮入口](Unity-西门调光前.png)和[最终入口](../预览/Unity-Entry.png)，减轻石板亮部过曝。 |
| [GLB 回导](GLBCheck.png)与[Blender 原景](../预览/TingQiu_Overview.png) | GLB 重新导入后仍为 25 个网格，图集随文件内嵌。FBX 在 Unity 检查比例与轴向。 |

## 验证范围

- [网格统计](MeshQA.json)按 25 个导出部件计算。源网格三角化后未检出面积小于 1e−9 平方米的三角面或退化 UV。共用图集允许 UV 复用，未制作独占光照贴图 UV。
- 按 Blender 米制坐标，从 (−6.45, −2.40) 到 (0.60, −2.40) 取 142 处，再到 (0.60, 1.88) 取 87 处。以半径 0.3 米的圆盘按 0.05 米间距向上发射线，从名义走面上方 0.021 米起测 1.69 米。按三级台阶抬高起点，略过台基、铺地、落叶和底座，未命中其余网格。仅覆盖该路线的陈设净空。不能证明脚面连续、转身无碰撞或跟随相机可用。
- [Unity 核查摘录及资源哈希](导入核查.json)记录原日志行号和哈希。Windows、Intel UHD 730、D3D11、Gamma、Built-in。重新打开示范场景，核对模型变体、场景引用、5 份材质和 1 张图集，并逐项比对导出包内 9 个文件及 .meta。整院 158,746 个三角面，Unity 导入后 356,166 个顶点、46 个材质槽。2048² BC7 图集含完整 Mip 链约 5.33 MiB。材质槽数不代表最终批次，离线采帧不能推出游戏帧率。
- [游院短片](../预览/Unity-游院.mp4)来自示范场景的相机采帧，1280 × 720、24 fps、无声。共采 408 帧，剪掉门窗过近的末端 16 帧，成片 392 帧。依次看总览、西门入院、转弯登阶、回望和茶席。未使用运行时生成器。未接角色或玩法，未在另一项目进行完整包导入或构建测试。
- 临时验证工程独立于已有项目，未加入 Hub，完成后已关闭并移至回收站。项目只交付模型、材质、贴图、预制体、示范场景及其配套资料。
