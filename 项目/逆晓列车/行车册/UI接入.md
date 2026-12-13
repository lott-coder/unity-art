# 逆晓列车 · 行车册美术接线

## 打开与使用

从 `Assets/DawnRail/Art/UI/Resources/DawnRail/UI/RailUI.prefab` 打开整套 UI。运行时由 `DawnRail.UI.RailUI` 加载 `DawnRail/UI/RailUI` 并提供 EventSystem。场景无需再放第二套 Canvas。设计尺寸为 1920×1080，Canvas 使用 Screen Space Overlay 和 Expand。菜单居中，战斗边缘组按屏幕四周锚定。

`Pages` 包含 17 个嵌套预制体，独立编辑后会同步至总件。总件初始仅显示 Title。预览单页时，在总件的预制体模式关闭其他页面并打开对应节点，检查后还原显隐。预置数值供排版，实际存档、剧情、战斗和交互由程序更新。标题的鸣夏插画只在 Title 使用，尾声的右侧留给关卡日出镜头。

页面名在根下直接定位。页内先查直接子节点，再按组递归查找，包括未激活对象。比如总件下的 Growth 是成长页，Cabin 下的 Growth 是进入成长页的按钮。按钮文字为 Label，进度写入 Image.fillAmount。编号从 1 开始。由 GraphicRaycaster 检验切页命中时，先等待新 Canvas 渲染一帧。

| 页 | 可绑定内容 |
| --- | --- |
| Title | Continue、Start、Settings、Quit 四按钮，SaveInfo 文本 |
| Cabin | Station1 至 Station6 按钮各含 Name、State、Grade 文本。Locked、Current、Cleared、Ticket、Selected 分别控制状态图。详情文本为 StationName、Chapter、Description、Best、TicketState、Rivets、Tickets。按钮为 Depart、Loadout、Growth、Album、Practice、BossRush、Ending、Settings、Back。BossRush 和 Ending 内各有 Lock |
| Loadout | Weapon1、Weapon2 按钮各含 Selected 和 Status。Back 返回 |
| Growth | Wind、Bell、Escort 后接 1 至 3，每个按钮含 Locked、Ready、Learned、Selected 和 State。Rivets、Detail、NodeName 为文本。Learn、Reset、Back 为按钮 |
| Album | Ticket1 至 Ticket6 各含 Name、Station、State 文本和 Stamp、Missing 图像。Tickets、Bonus 为文本。Back 返回 |
| Practice、BossRush | 各含 Start、Back |
| Pause | Resume、Settings、Retry、Abandon、Title 按钮和 Location 文本 |
| Settings | Volume、MusicVolume、SfxVolume、Sensitivity 为滑块，对应数值文本在名称后加 Value。Shake、ReducedFlash、AssistParry 为开关。Back 保存并返回 |
| Confirm | Heading、Body、Accept、Cancel |
| Story | Speaker、Body、Next、Skip |
| Tutorial | Heading、Body、Keys、Next，以及可分别显隐的 Parry 和 Dodge。程序在战斗中以 Tab 略过，停用鼠标拦截 |
| Defeat | Location、Hint、Retry、Abandon |
| Result | StationName、Grade、Best、Retries、Damage、Pursuits、Reward、TicketState 为文本。Check1 至 Check3 对应无重试、受伤不超过 3 次、换轨命中至少 2 次。Ticket 和 Rivet 分别显隐。按钮为 Next、Cabin、Retry |
| Ending | Heading、Body、Broadcast、Back。六票附加广播由进度决定 |
| Toast | Body 短消息 |
| HUD | 下表按组列出 |

| HUD 组 | 可绑定内容 |
| --- | --- |
| Health、Energy | 各含 Fill、Value。HUD 顶层用 Health 组，敌方血条从 Enemy 或 Boss 内取 |
| Potion1 至 Potion3 | 每格的 Full 控制余量，PotionCount 显示数字。默认两格，护航三级开启第三格 |
| Weapon、SkillE、SkillR | 每组都有 Arc、Sun 两个图和 Name。两个技能各含 Cooldown 径向图、Seconds 文本 |
| Ultimate、Pursuit、Combo | 天明含 Ready、Fill。换轨含 Fill、Seconds。连击含 Count |
| LockOn、Enemy、Boss | LockOn 和 Enemy 随目标定位。Enemy 与 Boss 各含 Name、Health、Posture，Boss 另含 Phase 文本和 Transition |
| Threat | 可独立复制，旋转 Arrow，并切换金菱 Parry 与洋红交叉 Dodge |
| Journey 与提示 | StationName、Objective、Interaction、Hint 为文本。Controls 为键位组 |

## 图像与字体

`Sprites` 中的 PNG 均可单独引用。底板为九宫格，技能遮罩和能量进度采用 UGUI Filled。专用字标为原创矢量绘制的 Masthead。独立插画 Dawn 由本次内置 imagegen 生成。其余图像源稿均为本次绘制的 SVG。没有引入现成美术包。

RailSans.fontsettings 使用系统动态字体，本机用 Microsoft YaHei UI。替代顺序包含 Microsoft YaHei、PingFang SC、Noto Sans CJK SC、WenQuanYi Zen Hei。未分发字体文件。若目标系统缺少支持简体中文的字体，需安装中文字体或由项目统一替换为已授权的字库。

美术工作区的 `项目/逆晓列车/行车册` 保存 Vectors、Dawn.png、插画提示词.txt 和 Proof/行车册.html。验收预览与离线制作用文件均不进入运行包。

