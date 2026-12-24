# Unity 资深美术工作台

在这个目录开会话，说明**哪个项目、玩家需要看清什么、这次交到哪一步**。只说改动也可以。美术自行核对原件、权限和接入条件。

[岗位约定](AGENTS.md) · [任务与品类](.agents/skills/unity-art/SKILL.md) · [项目索引](项目/README.md) · [案例与对照](示例/README.md)

## 按交付物选专项

直接描述需求即可。`$unity-art` 保留统一入口，负责范围、对标、合景复查和归档。也可点名[原画与精灵](.agents/skills/unity-art-2d/SKILL.md)、[模型与材质](.agents/skills/unity-art-3d/SKILL.md)、[场景与灯光](.agents/skills/unity-art-environment/SKILL.md)、[界面与动效](.agents/skills/unity-art-ui/SKILL.md)、[角色动作、2D 混合动画与 Spine](.agents/skills/unity-art-animation/SKILL.md)、[特效](.agents/skills/unity-art-vfx/SKILL.md)或[声音](.agents/skills/unity-art-audio/SKILL.md)。宿主未显示专项时，可沿链接直接读取。

例如“只修跑步脚滑”以动作专项为主。“多人同拍时来不及读招”要在同一决策时刻核对动作、预警、HUD 和声音。只盘点或只要静态稿时，交付范围不变。

## 按问题找资料

| 想查什么 | 从这里开始 |
| --- | --- |
| 正在维护哪个工程、哪份原件 | [项目卡与旧名](项目/README.md) → [现行规格](spec/README.md) → [相关交付和补验](change/README.md) |
| 可以复用吗，谁来装配 | [分工和素材来源](规范/美术工作.md) · [专属权限](AGENTS.md#制作权限) · [盘点模板](模板/资产盘点.md) |
| 怎么做、怎样判断效果 | [开工对标](规范/美术工作.md#从原件查到运行方式) · [设计模板](模板/README.md) · [按现象查经验](knowledge/README.md) |
| 试玩说打着轻、看不清或切换不顺，先改哪里 | [从反馈选对照](规范/美术工作.md#从实玩反馈选对照) · [多人合景](规范/美术工作.md#多人制作时怎样看整幅画面) |
| 怎样验收和交接 | [制作与验收](规范/制作与验收.md) · [交付核对](模板/交付核对.md) · [归档](规范/归档.md) |
| 工作台本身有哪些约定 | [现行协作规格](spec/工作台/美术协作.md) · [建立记录](change/工作台/美术协作/2026-12-13-建立工作台.md) · [验证范围](knowledge/工作台/验证范围.md) |

## 方法与练习

按[参考选择标准](规范/美术工作.md#参考选择标准)选质量标杆。下列入口用来查做法和复现实验。

[走跑为什么会等一拍](knowledge/工作台/外部工程拆解.md#走切跑为什么有时会等一拍) · [《夜巡电台》UI 往返](示例/夜巡电台.html) · [霁翎实模](项目/独立练习/霁翎/README.md) · [星汐特效](项目/独立练习/星汐/对照.html)

## 本地工具

先按画风选[2D 原画与分层](规范/制作与验收.md#2d-原画精灵和地图)，再按表演和接入条件选[动画做法](规范/角色动作设计与验收.md#2d-角色动作选型)。精细动态立绘优先看[分件、局部烘焙与 Unity 原生播放](规范/角色动作设计与验收.md#2d-混合动画与-unity-原生播放)。选用 Spine 时使用公司已授权的 Spine Studio C# 与 SpineCLI，保存 `.spineproj`。[Spine 环境要求与启动方法](工具/README.md#spine-环境要求) · [何时结合手绘或保留逐帧](规范/角色动作设计与验收.md#用逐帧表现速度和冲击)

[按任务检索](工具/README.md#按任务检索)支持 `find` 查问题、`context` 列阅读顺序、`recent` 查最近变更。用 `check` 检查文档，用 `new` 建在制资料。可直接按上表查阅，无需运行工具。

首次克隆后，如需使用 Blender 和 Unity MCP，请将 [配置示例](.codex/config.example.toml) 复制为 `.codex/config.toml`，按[工具说明](工具/README.md)填写本机路径和端口。Git 会忽略这份本机配置。
