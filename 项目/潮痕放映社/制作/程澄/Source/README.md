# 程澄源件

直接打开 [ChengCheng.blend](ChengCheng.blend)。内嵌 2048 × 2048 色图和三张参考图，原点在地面，Blender 正面朝 −Y。CC_Rig 的 13 个动作均已保存，切换方法、对应片名及导入参数见[接入说明](../接入.md)。动作统一按每秒 60 帧编排，可选关键帧和骨骼编辑。Studio 灯、Lens 和 Study 参考图仅供制作。游戏读取 Unity 目录中的 Prefab 及同级依赖。

## 离线过程留存

[Offline](Offline/) 保存本次建模和校验用的工序文件。项目已具备可直接编辑的源件和可直接播放的成品，无需运行工序文件。需要从头重建时另用空白独立会话，build.py 会清理该会话场景，actions.py 会重建动作。

- 以 Offline 为当前目录，在独立拷贝里用 Python、NumPy、SciPy、Pillow、resvg_py。CC 环境变量指向本会话导出目录。plan.py 生成设定。form.py block 生成粗模，form.py 从服装、脸、道具、片带分件生成 studio.pkl 和 CC_Colors.png。dance.py 生成骨架采样 motion.pkl，bake.py 转成 Unity 坐标曲线 curves.bin。只读自己本次生成的中间文件。
- Blender 5.1.1 给 P 传上述独立拷贝目录，E 传导出目录，stage 为 studio。运行 build.py。选中七个网格与骨架导出 CC_Model.fbx，单位 FBX_SCALE_UNITS，关闭添加末端骨和动画导出，−Z Forward、Y Up。运行 actions.py 保留动作版源件。离线预览 view.py 另用 ModernGL。
- 独立 Unity 2021.3.29f1 验证工程位于导出目录的 Import，Assets/ChengCheng 下为模型、色图和 Emulsion.shader。Press、Assemble 在该验证工程的 Editor 下装配和抽样，直接读取 Import 上一层的 curves.bin。Rehearse 和 Link 依赖当次的场景、敌人、特效成品和舞台侧 StageActor、StageEffects、StageAssets 的只读快照。只将角色成品目录和原 .meta 交到目标工程。工程端回改请保留成品标识。
- [过程对照](../Study/)记录最初与修正后的机位，灯光与 Unity 的最终颜色有别。[交付预览](../Proof/)来自验证工程。
