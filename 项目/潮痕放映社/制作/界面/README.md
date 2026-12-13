# 潮痕放映社 · 界面与转场

2026-12-14 · Windows 键鼠 · Unity 2021.3.29f1 / Built-in / Gamma · 设计基准 1920 × 1080。

[实模与界面短片](Proof/Stage.mp4) · [四景同机位检查](Proof/StageSheet.jpg) · [纯界面时序样片](Proof/Splice.mp4) · [控件接入](Source/README.md) · [完整层级表](Source/Hierarchy.tsv)

## 画面

左侧放一本沿齿孔裁开的海港节目单。先辨认套红片名，再跟当前行的双三角和水色下划线操作。切到放映室后沿同一条纸边找片名。锁定场次保留节目行，最佳回合独立更新。屏幕右侧交给窗外潮位、程澄的眼神和拨盘动作。

[起稿位置比较](Proof/Options.jpg)中，居中方案遮住了窗和预留的演员位置。采用靠左版本，拉开海鸟和片盘，英文副题下划线移出基线。首次设色见[标题](Proof/Study_Title.jpg)、[节目单](Proof/Study_Room.jpg)、[指令](Proof/Study_BattleHUD.jpg)与[防御](Proof/Study_Defence.jpg)。这些稿件使用同项目场景组的设计板作对照，游戏画布无整屏底图。

将程澄、敌人和四个场景装入独立样场后，对照[修改前](Proof/StageBefore.jpg)与[调整后](Proof/StageSheet.jpg)。标题键位靠片盘时会压住盘缘，移到纸边和演员之间。反馈条挪到程澄左侧，保留接触点。战斗命令和判定键位轮换，判定环跟随 ReelFace，按键标签固定在底部。波浪和三角闪电兼顾静音、去色阅读。火焰、回卷波、放射星表示灼印、回流、漏光，主副片由文字和选中条双重标出。

## 续作

- 正式入口在 D:/Learning/Unity/潮痕放映社/Assets/Resources/TideUI，依赖位于 Assets/Tide/Art/UI。直接在 Unity 编辑器修改对应 Prefab 和动画。正式工程的 GUID、实例引用和已有绑定优先保留。
- [矢量母稿](Source/SVG/) 以 SVG 分件保存。原始绘制参数见 [press.py](Source/press.py)，数字轮廓见 [type.py](Source/type.py)，[印刷输出](Print/) 为 PNG 和原创数字字体。跨机器继续编辑可直接使用 SVG 和 Unity 资产。
- [布局](Source/layout.py) 和 [布局快照](Source/Layout.json) 按左上角坐标和父层关系记录。数字和内容来自排版样例，正式运行中取表和存档。[装配记录](Source/PrintDesk.cs) 是美术独立样场使用的编辑器工序，第一次生成后在正式资产上小改优先打开原件，保留内部对象 ID。样场的制作和检查代码不要装入游戏。
- [检查工序](Source/ProofDesk.cs) 的原型播放和舞台复看分别见 [Motion](Source/Motion.txt)、[Stage](Source/Stage.txt)。这些文件仅记录离线环境的工作， 不构成工程依赖。样场复制本机工程的项目设置并使用同版 UGUI，按镜头岗机位搭建。角色、环境和敌人均为同项目对应岗位制作，美术界面岗仅只读引用，不二次交付。
- 交付清单见 [SHA-256](Proof/Unity/Delivered.sha256)。没有另行引入资源包、程序驱动或字体库，中文正文使用 Windows 系统字体，目标机器需要安装支持中文的候选字体。

## 如何看验证结果

[实模短片](Proof/Stage.mp4) 是 30 帧每秒的美术样场采样。标题、放映室、整备后的换场、双敌指令、青浪、连续拍点、返回和减震淡变均使用原生 UI 与 3D Prefab。HUD 值和各拍姿态为展示样本，镜头切换用于对照。只采角色及场景待机，未演示正式打击、出招特效、音响或判定结果。实机时钟、按键、数据和最终场景由程序负责。

[前期时序样片](Proof/Splice.mp4) 用环境设计图衬底，含标题 8 秒回环、指令退场、错拍收束和反馈消退。窗口和控件尺寸以最新样场为准。局外页面见 [放映室](Proof/Unity/SceneRoom.jpg)、[成长](Proof/Unity/SceneGrowth.jpg)、[设置](Proof/Unity/Settings.jpg)、[确认](Proof/Unity/Confirm.jpg)、[对白](Proof/Unity/Dialogue.jpg)、[记忆](Proof/Unity/Memory.jpg)、[片尾](Proof/Unity/EndingB.jpg)、[胜利](Proof/Unity/Result.jpg)、[落败](Proof/Unity/Defeat.jpg)和[暂停](Proof/Unity/Pause.jpg)。

[原生控件记录](Proof/Unity/Checks.txt)覆盖 1920 × 1080、1280 × 720、2560 × 1080、1280 × 960，含重复采样。射线按可互动控件的几何中心发出。文本核对用可见字符计数和目视复查。[转场记录](Proof/Unity/Motion.txt)以洋红和绿色交替垫底，逐像素核对半程交接前 5 ms、交接点与其后 40 ms。反复采样只验证同一姿态能还原，实际可否打断按主流程处理。采用离屏 Camera 复看，正式 Prefab 仍是 Screen Space Overlay。
