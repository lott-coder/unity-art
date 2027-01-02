# Spine 动作、跟随与中断

2026-12-16 · 适用于分件角色的布料、腾空动作和中断排查。已验证范围为 Spine 4.2 数据、spine-ts 4.2.121 和 Unity 2021.3.53f1 的 spine-unity 4.2。复验时重新核对骨架导出、运行库和组件版本。

[专项规范](../../规范/角色动作与绑定/2D动画与Spine.md#spine-分件与播放) · [外部原件版本、位置与摘要](../../项目/独立练习/风耳/复验/外部原件.tsv) · [原创练习及证据](../../项目/独立练习/风耳/README.md)

## 什么时候值得用骨骼

视角相对固定、动作反复修改、手脚需要定点、软饰需要晚于身体收住时，先试可编辑的分件和骨架。大幅透视、轮廓翻转或遮挡关系改变时先画出关键姿势，再决定哪些部位替换图片。小尺寸像素多方向角色优先检查转动时的像素颗粒、支撑脚和手脸空隙。绑定也可以只用于制作，最终按原有管线烘焙并修帧。实时混合、分层和换装收益要在相应的运行方式下验证。

判断“生硬”先看三个位置。定格看肩胯、手脚和剪影能否交代表演。原速看预备、发力、接触、回稳是否有轻重。最后只改取帧间隔，查是否漏掉关键姿势。连续插值也会把发力过程抹平。单看帧数无法区分这三类问题。

## 外部原件和对标缺口

本次寻找侧视、夸张头身、单人原地起落后长围巾继续摆动的成熟成品。核对结果如下。

- [SuperTux v0.7.0](https://github.com/SuperTux/supertux/tree/v0.7.0) 有可分析的卡通侧跳。打开 small/jump-0 至 7，八张原件均为 64 × 60。tux.sprite 第 187–218 行分配前三张给上升，后五张给下落，并定义镜像。player.cpp 第 2227–2230 行按竖直速度正负选动作。核查 [#2333 角色重绘](https://github.com/SuperTux/supertux/pull/2333) 后，未找到针对这一版跳跃表现的多人评审。另查 [#3145](https://github.com/SuperTux/supertux/pull/3145)，多人测试针对另一只角色和场地交互。小尺寸像素轮廓也没有同类长巾，不能用于判断轻布的收势。
- [Super Spineboy](https://esotericsoftware.com/forum/d/2481-super-spineboy-example-game) 的公开讨论能定位样例和使用场景。未见该段围巾表演的直接评审。转查 [Hero 披风翻面讨论](https://esotericsoftware.com/forum/d/13685-cape-physics-issue-when-flipped)和[铰链问题](https://github.com/EsotericSoftware/spine-runtimes/issues/1636)，原帖包含开发者和维护者对不同铰链方案的说明，问题涉及另一份 2D 铰链设置。未把它当成本次 4.2 场景的视效验收。
- [长围巾讨论](https://esotericsoftware.com/forum/d/14743-animating-a-long-scarf-help)给出了平直绑定、单端固定与错开时间的建议。用它提出实验假设。独立样件与官方技术示例都只验证方法。

仍缺同屏占比、同类起落动作和软饰表现且有多人直接评审的成品。本次不宣称通过美术品质对标。项目若采用，应在项目视距下另行筛选。没有引用、改动或分发外部角色和动画数据。

## 从 Unity 的引用反查

以下为只读拆解，固定到 [spine-runtimes 4.2 提交](https://github.com/EsotericSoftware/spine-runtimes/tree/0cc0803ea7003a51a1939b87262c8bedb4986494)。原件表中的 scene- 前缀用于区别同名快照。

**同名动画的事件时间可能不同。** 4 Object Oriented Sample.unity 第 354、450 行的骨架和跳跃引用，分别对应 spineboy-pro_SkeletonData.asset 与 ReferenceAssets/jump.asset。沿 meta 里的 GUID 到第 17 行的 skeletonJSON，再查场景目录下的 spineboy-pro.json 第 2586 行，jump 的 footstep 在 1.1333 秒。examples/spineboy/export 里同名文件第 5206 行为 1.2 秒。两者都标记 4.2.22，差约 66.7 毫秒。还要回查取用的 AtlasAsset、材质和透明度，避免只凭名字配包。

SpineboyBeginnerInput 的 TryJump 经 Model 第 90–113 行改变状态与物体高度，View 第 61–108 行根据状态切换第 0 轨，监听脚步事件，离开跳跃还有一次显式声音调用。SkeletonAnimation 第 229–277 行推进状态、应用到骨架、更新世界变换，SkeletonRenderer 第 580–641 行准备网格。此处仅定位可能的触发路径，未据此判定实机重复播放。

**动画曲线之外也会有驱动。** 另一场景 SkeletonUtility Platformer HingeChain Physics.unity 第 1844 行指向 Hero。核对对应 SkeletonDataAsset 与 JSON 的 GUID 后读到 cape 为 45 点、64 个三角形的网格，权重涉及 cape-root 至 cape4。第 8945–9028 行的 cape1 同时有 HingeJoint 和 mode 1 的 SkeletonUtilityBone。对应脚本第 46–48、172–207 行是 Override，可把变换写回骨骼。只查看动画文件里有没有旋转键会漏掉这层。不要把这个铰链案例等同于手工键控的围巾。

## 练习中验证了什么

[风耳对照页](../../项目/独立练习/风耳/对照.html)的 A、B 版维持相同的起跳、眨眼和脚靶。B 版给相邻布段错开转动时间，领口统一跟随上身。先看原速，再暂停在 1.60 秒看布条在躯干压低后是否仍有余势。切换到采样对照，只看同一条曲线漏过了哪个姿势。

- **变形和跟随。** 两版以 120 Hz 各采 289 点。围巾之外的骨骼原点一致。网格三角形相对初始面积的有符号比值约为 0.70–1.22，采样时没有局部翻面。检查左右镜像时对世界横坐标取反，纵坐标保持。脚靶在支撑区间稳定。正面积不能排除远处网格相互覆盖，靶点稳定也不能证明游戏中没有滑步。
- **同一动作切回待机。** 在 1.40 秒开始混合，跨过旧片段 1.44 秒的触地事件。以 30、60、120 Hz 测试，三档在旧轨事件阈值为 0 和 1 时都出现不同结果。AnimationState.ts 第 265–273、672–674 行可核对旧轨事件与附件有各自阈值。程序是否应保留事件，要区分未被打断的接触和已取消的动作，不能统一调到 1。
- **清轨与复位。** 在跳跃最高点清掉轨道，已写入的高度留下。另一路用空动画混出，高度回到绑定值。要分清动作被移除、骨架回到设置姿势、游戏物体回到地面三件事。见 [Unity 读数](../../项目/独立练习/风耳/复验/Unity.txt)与[浏览器运行库同版核心的离线对照](../../项目/独立练习/风耳/复验/回读.json)。
- **换运行库再读一次。** 手工整理的数据曾缺 skeleton.hash。spine-core 4.2.121 的 SkeletonJson.js 第 66 行读取属性未中断，spine-unity 4.2 包的 SkeletonJson.cs 第 105 行直接按键读取，首次导入报缺键。已补源文件并重新导入，复验通过。检查实际版本的[组件文档](https://esotericsoftware.com/spine-unity-main-components-4.2)，避免跨版本照搬。

本次没有测试多角色成本、动态换装、骨架皮肤、物理布料、不同项目的中断策略或 Spine 编辑器原生文件往返。跳跃的帧数、布段数、时差及事件阈值都只适用于这次研究。

