# 潮痕放映社 · UGUI 美术接入

独立页面位于 Assets/Resources/TideUI/，按 Resources.Load<GameObject>("TideUI/BattleHUD") 方式实例化。每页自带 ScreenSpaceOverlay Canvas 和 CanvasScaler。交互页另带 GraphicRaycaster，纯视觉转场不拦截输入。全场共用程序的 EventSystem。根不挂驱动，各路径相对于各自 Prefab。文字均为 UnityEngine.UI.Text，血量、势条用 Image.fillAmount，点击项为 Button，开关用 Toggle，调节用 Slider。通用按钮文字为子节点 Label，敌人和胶片分别用 Name、Loaded/Name，键鼠焦点走原生 Selectable SpriteSwap，列表持久选中另用 Mark 节点。场景、命中逻辑、输入和数据更新全部由程序接。

## BattleHUD

- Player 下 Name、HP、Shield、HealthFill、Light1 至 Light5（亮格设 active，底格常驻）。Round 下 Value、Phase、Pause。
- Enemy1 与 Enemy2 是 Button，分别为 0、1 槽。各含 Name、HP、Shield、Poise、HealthFill、PoiseFill、Intent、Mark（当前目标）、Strike、Wave、Guard（三选一图标）、Order（数字）。空敌隐藏整组。两槽下也各有 Red、Blue、Yellow 三个片种预告图，按该招截片颜色三选一，非伤害意图全关，默认全关。
- Commands 整组在敌方行动时关闭。Draw、Heavy、Heal、Guard、Project 五个 Button 各有 Label、Cost、Mark。另有 Description、Reason、Hint 文本，Confirm、Back 按钮。Film1、Film2 是 Button，各含 Empty（无片）与 Loaded（有片），Loaded 下 Name、Hits、Type、Role、Red、Blue、Yellow，色图只开一个。另有 Mark。Overlay 是叠映 Button，仍有 Label 和 Mark。以 Role 写主片、副片或空。
- Defence 默认关。Defence/Contact 是对位片盘的 RectTransform，中心原点，子节点 Aim 固定、Closing 按拍由大缩到 localScale=1，Closing 的 Image 可改色。Defence/Cue 下 Move、Count 是文本，Beat1 至 Beat3 下各有 Lit，Strike 与 Wave 二选一，分别含朱橙键位和青浪键位。护盾招可只显示 Move。
- Feedback、Number、Notice、Tutorial 均为根直系子节点，默认关。Feedback 下 Early、Late、Parry、Dodge、Hit、Break、Wrong、Block 八选一，各含 Label。Number 下 Value 写伤害或回复。Notice 下 Message 可写截片和淘汰。Tutorial 下 Title、Body 文本及 Next 按钮。

## 局外

- Title 下 NewGame、Continue、Settings、Exit。Room 下 Stage1 至 Stage9 各为 Button，子节点 Label、Best、Lock、Mark。根另有 Depart、Growth、Memories、Settings、Back。Selection 显示敌人或解锁条件，Hint 显示等级、生命、齿孔与正片进度。
- Growth 下 Level、HP、Points、Hint 文本，Talent1 至 Talent6 各为 Button，含 Label、Owned、Lock、Effect，另有 Reset、Back。Prepare 下 Stage、Story、Enemies、Stats 文本和 Depart、Growth、Back。
- Dialogue 下 Speaker、Body、Next。Memory 下 Title、Body、Keep、Erase、Back。Memories 下 Memory1 至 Memory3、Ending、Back。Ending 下 Title、Body、Back。
- Result 下 Victory、Defeat（标题层，二选一），Stage、Turns、Best、Reward、Body 文本和 Retry、Back、Next。Pause 下 Resume、Retry、Settings、Abandon、Title。Confirm 下 Title、Body、Accept、Cancel。
- Settings 下 Music、Sfx、Calibration 为 Slider，范围 0 到 1、0 到 1、-150 到 150，每项下有 Value 文本。ReduceShake、Assist 是 Toggle。另有 Save、Back。
- Changeover 独立转场。按 AnimationClip 进度采样，程序决定换页和输入时点。

界面内数值为排版样例，列表、正文、状态以存档、正式表和战斗会话覆盖。

## 动画与适配

以 1920 × 1080 为基准，CanvasScaler 使用 Expand。左侧节目单贴左，战斗顶部信息分左右贴边，指令和防御键位贴底居中。仅对位 Contact，保留 Cue 在底部。标题、局外、指令阶段均无全屏遮挡，弹层自带半透明衬底。数值条引用 Image 的水平填充，不缩放文字父节点。

| 层级 | 已挂原生 Animation 片段 | 驱动方式 |
| --- | --- | --- |
| Title、Ending | TitleIdle、EndingIdle | 8 秒自动循环，海鸥飞移。标题另有片带进格和星光。场景运动由舞台独立驱动 |
| 其余局外页 | PageIn、PageOut | 130 / 95 ms，根 CanvasGroup 进出。按已有逻辑选择，控制器决定何时恢复焦点 |
| Changeover | Enter、Return、Dissolve | 560 / 440 / 260 ms。进入向右、返回向左，减震淡变。独立实例层级 350。对同一片段按实际时间 SampleAnimation，归一化 0.5 时换底页。若反向，从当前进度倒采本段，勿从另一段开头跳接。结束随实例收起 |
| BattleHUD/Commands | Deal、Stow | 180 / 120 ms 移入移出，按需启用，父组隐藏前复位 |
| BattleHUD/Defence/Contact | Converge | 标准化 1 秒，Closing 从 2.45 收到 1。直接按战斗时钟写比例时停用此片，避免双写 |
| BattleHUD/Feedback、Number、Notice、Tutorial | ShowFeedback、ShowNumber、ShowNotice、ShowTutorial | 可选单件反馈。前三者尾部淡出，重显前采到开头。正式显隐和停顿跟随程序战斗时钟 |

进入和返回在进度 41% 到 59% 之间完整覆盖，减震在 85 到 180 ms 完整覆盖。切页首帧、声音和交互锁交接归主流程。未启用的表现片段均关闭自动播放。

## 来源与依赖

原创片名字形、片种、功能图形及控件状态图见 Sprites，数字为原创 Pier Figures。Body.ttf 使用同一原创字面作为系统字体导入入口，关闭 Include Font Data，按 Microsoft YaHei、Microsoft YaHei UI、SimHei、Noto Sans SC、Arial 查找 Windows 已装字体。没有装入第三方字库、场景截图、预览视频或生成器。Windows 需具备覆盖简体中文的候选字体，其他系统需复查。

美术工作区内 项目/潮痕放映社/制作/界面/ 保留可编辑 SVG、布局稿、制作说明与验证证据。
