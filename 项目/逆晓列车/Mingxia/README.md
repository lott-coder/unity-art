# 鸣夏 · 角色接入

玩家根下实例化 `Resources.Load<GameObject>("DawnRail/Player/Mingxia")`，本地位置和旋转归零，比例 1，脚底原点，Unity +Z 朝前。根组件为 Legacy Animation。直接播放 `weapon.ToString() + action.ToString()`，例如 ArcIdle、SunLight2、ArcRiposte。Switch 和 Pursuit 的前缀用切换**后**的武器。Switch 为普通换武，Pursuit 为追击。Parry 含架招与失败收势，成功切 Riposte。位移、角色根朝向、腾空高度、命中与残光由程序及特效负责。动画按 clip.length / 实际秒数设 speed，受击停顿和暂停时同步冻结。

两套前缀 Arc / Sun 均配 Idle、Run、Walk、Back、StrafeL、StrafeR、TurnL、TurnR、Jump、Fall、Land、Light1、Light2、Light3、Heavy、Air1、Air2、Slam、Dawn、Parry、Riposte、Dodge、Switch、Pursuit、Finish、Heal、Hurt、Death、Victory。专属技为 ArcSwallow、ArcWindStep、SunDaybreak、SunSunset。车站不持械可播 StationIdle。挂点按骨名递归查找 Hand_L、Hand_R、Arc_L、Arc_R、SunWheel、Chest、Head。

## 动画和装配

- 角色沿用 Unity 2021.3.29f1 内置管线的 Standard。依赖为同目录的 Mingxia.fbx、MxPalette.png、MX_Fabric、MX_Hardware、MX_Luminous，保留原有 .meta。Prefab 的 Animation 挂在最外层，默认 ArcIdle。武器、票面和服装都是可独立选取的蒙皮网格。浮环与重轮的位置和显隐随片段一起切换，无需额外挂同名武器。挂接特效时注意武器骨缩放，独立残光沿程序记录的实际路径播放。
- 共 63 段。StationIdle、两套 Idle、Run、Walk、Back、StrafeL/R、TurnL/R 和 Fall 是循环。其他片段保留尾帧。非循环动作按战斗时长归一化采样。进入车站可切到 StationIdle，回到战斗用当下武器的 Idle。
- 三个待机各 12 秒，30 fps。约 7.2 秒伸手，8 至 9.8 秒看票，随后收回。Riposte 第 1 帧接触，第 5 帧侧身，第 9 帧反撩，第 12 帧抬头重锁。切入成功弹反时直接采首帧，追击用新武器的 Pursuit。控制器负责跨越目标、转向和落点。武器技和终招的光轨在 VFX 模块。
- 美术源文件在 `D:\Learning\Unity\Unity美术\项目\逆晓列车\Mingxia\Mingxia.blend`。独立原创制作，无外部贴图、模型和动作库。Blender 保留原始材质色块，Unity 导出件以 UV 色板归并为三个材质。重新导出时保留全部动作的常量通道，尤其是武器缩放。关闭曲线简化和额外叶骨，保留骨架层级及片段名。
- 自检在 3DTest_clone_3 运行 PlayMode。Resources 加载和 14 个蒙皮网格、材质与骨骼引用通过。63 段共采样 2,428 帧，检查循环、持械与车站待机、手部持票、眨眼、弹反定脚及两方向换武。美术单件测试未覆盖关卡灯光、目标命中、玩法位移和技能特效同步。

