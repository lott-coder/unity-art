# 雨宫莲 · 跑步循环

[逐帧查看](逐帧查看.html)　·　[12 秒四机位预览](预览/Ren_Run.mp4)　·　[侧面循环](预览/Run.gif)　·　[Unity 包](交付/Ren_Run.unitypackage)　·　[Blender 源件](交付/Ren_Run.blend)　·　[GLB](交付/Ren_Run.glb)

沿用[用户立绘](../../设计/01_用户提供.png)和 [R11 戴镜校服](../../R11/README.md)。这次做的是平地轻装直跑。视线朝前，躯干略前倾，后摆时手从衣摆旁经过，前摆时向胸前收。重心压低后由前掌蹬出，碎发与衣摆稍后回落。

![左脚支撑和换脚时的四个时刻](预览/Stride.jpg)

## 训练时怎么看

先按原速看几圈。打开离线查看页，在侧面点第 11 帧，再切斜前方看右膝与外套的间距。按空格播放或暂停，用左右方向键单步。开启「前后帧」可叠看相隔三帧的前后姿势。网页嵌入四机位采样，固定视角。视频前 8 秒依次呈现侧面、斜前方、斜后方、上身，后 4 秒为侧面半速。画面标注的是原速适配值。

| 片段 | 用法 |
| --- | --- |
| [Unity 完整包](交付/Ren_Run.unitypackage) | Unity 2021.3.53f1 内置管线。导入后将 `Assets/RenMotion/Ren_Run.prefab` 拖进有相机和方向光的场景，播放即循环。独立目录内含模型、贴图、材质、着色器、单状态控制器与片段。无运行脚本。 |
| [单独的 AnimationClip](交付/Ren_Run.anim) | 与包内同一份。Generic，使用包内 Rig 层级和 Ren_Body。原版 R11 Generic 缺少 RunHem_L、RunHem_R，直接套用会丢失衣摆校正。推荐整包。 |
| [可编辑源件](交付/Ren_Run.blend) | Blender 5.2.5，四张贴图已打包。选 Rig 查看 Ren_Run。时间线 1–40 循环，第 41 帧闭合。打开叠加显示可见骨架。左右下摆在 Blazer 的形态键内，眼神与口型分别在 Eyes、Face。肘膝沿用 R11 驱动。 |
| [独立 GLB](交付/Ren_Run.glb) | 内嵌基础贴图、骨架、单段 Ren_Run 和 23 个形态键。普通查看器的光照、发丝和描边会与 Unity 有差异。 |

**步速与位移**　60 fps，40 帧一圈，时长约 0.667 秒，左右脚分别在 0、20 帧初触。每步对应 1.2 米。Root 原地，关闭 Apply Root Motion，1 倍速对应角色沿 Unity 本地 +Z 以 3.6 米/秒移动。片段不含位移驱动、脚步事件、起步、刹停或转向。Blender 朝向为 −Y。若只播放预制体，人物停在原位置。

## 实测与边界

- [源件及 GLB 回读](验证/Readback.json)逐帧比较含闭合帧在内的 41 个姿势、58 根骨的位置与形态键权重。[Unity 空工程复导](验证/Unity.txt)核对独立依赖、240 条曲线、循环设置，另按 60 Hz 推进预制体自身控制器 3 圈。[Unity 采样](验证/Unity.csv)为独立片段两圈，坐标单位为米，minY 两列按根空间横坐标正负分组，形态键取 0–100。
- [支撑读数](验证/Audit.json)与[明细](验证/Contact.csv)来自 Blender 240 Hz 采样。对左右 Derby 的跟底顶点 380、前掌顶点 290 分段测量，先计入匀速直线位移。每一段相对段首的最大水平偏移不超过 0.39 毫米。帧间鞋底最低约低于地面 1.18 毫米。坐标与最低点单位为毫米，hipZ 用米，膝肘内角用度。右脚时点加 20 帧。
- 只切换右侧衣摆校正，见第 11 帧[关闭](验证/HemBefore.png)与[开启](验证/HemAfter.png)。161 个采样时刻覆盖双手自身非相邻面、手对腰部及外套和裤腿、外套对裤腿的网格交叉。未发现这些部位相交。衣物原有叠层、袖窿接缝和裤脚内部仍有几何重叠，未做全身无交叠保证。
- 预览以 Unity 编辑器中实际采样的变形网格和材质分机位输出，地面刻度、接地阴影和文字为离线合成。未在具体游戏内测试混合、地形、变速、中断、Humanoid 重定向或实时帧率。

## 参考和许可

对照轻装人形直跑的落脚、髋低点与肘部弯曲。复核 Three.js r170 [Xbot 的 run 原片](https://raw.githubusercontent.com/mrdoob/three.js/beab9e845f9e5ae11d648f55b24a0e910b56a85a/examples/models/gltf/Xbot.glb)及[混合示例](https://github.com/mrdoob/three.js/blob/beab9e845f9e5ae11d648f55b24a0e910b56a85a/examples/webgl_animation_skinning_additive_blending.html#L275-L353)，跑步周期 0.700 秒，走切跑由循环事件触发。[示例评审](https://github.com/mrdoob/three.js/pull/18822)与[后续复查](https://github.com/mrdoob/three.js/pull/24287)只支持播放机制判断。另读 CMU 动捕转换版 [09_01](https://github.com/una-dinosauria/cmu-mocap/blob/09a07f54f3bbb58797325f009282d0b2048a2871/data/009/09_01.bvh)、[35_18](https://github.com/una-dinosauria/cmu-mocap/blob/09a07f54f3bbb58797325f009282d0b2048a2871/data/035/35_18.bvh)、[35_22](https://github.com/una-dinosauria/cmu-mocap/blob/09a07f54f3bbb58797325f009282d0b2048a2871/data/035/35_22.bvh)，截取 56–146、3–95、26–114 帧的周期，时长约 0.750、0.767、0.733 秒。保留落脚后承重再伸展的顺序，缩短本角色步时，手臂独立排姿。原件版本与复核哈希见[来源表](../../../步态与表演/制作对照.py)。

外部资料限研究，没有移植动作曲线。上述样本没有覆盖同体型校服青年表演品质的多人评审，保留对标缺口。角色与立绘权利归原权利人，仅供个人训练，不附商用或公开再分发许可。
