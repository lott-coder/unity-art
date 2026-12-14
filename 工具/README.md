# 美术工作台本地工具

## 工程级 MCP

从 `Unity资深美术` 根目录打开 Codex，使用[工程配置](../.codex/config.toml)。首次克隆时按[配置示例](../.codex/config.example.toml)填写本机路径与端口。单独从 `工具` 子目录启动时，实测未加载根目录配置。在根目录核对登记项和启用状态，改完配置后用新会话复查。

```powershell
codex mcp get blender
codex mcp get unityMCP
```

- **Blender**　复用本机 `%LOCALAPPDATA%\CodexBlenderMCP` 下的 Python 环境和 `manager.py`。按[独立副本流程](../AGENTS.md)使用 `get_workspace`。本机桌面与独立副本均使用 5.2.5 LTS。扩展工具 `blender_workspace_tools` 连接同一会话的副本。迁机时要一并准备管理器、插件和 Python 环境，确认程序路径。
- **Unity**　以 Unity 的 HTTP Local 地址为准。本机 `unityMCP` 连接 `http://127.0.0.1:18433/mcp`，示例端口仅供参考。打开带自动启动包的目标工程后，确认 Editor 已连接，再核对副本与使用权。服务恢复后在 Codex 中重新加载工具。
- **桌面扩展**　共享 Blender 的主插件使用本机 9876 端口。其他工作区需要用户级 `blender_tools` 时，在桌面 Blender 的侧栏 `MCP Bridge` 点击 `Start MCP Server`，本机 18008 端口随该桥接服务启停。美术工作区的独立副本无需手动启动桌面插件。[本机安装与验证](../change/工作台/美术协作/2026-12-14-本机Blender与Unity接入.md)
- **Blender Bridge**　`blender_bridge` 由 `unityMCP` 的 `asset_gen` 组提供，无需单独注册服务。需要与共享 Blender 交接且列表中缺少该工具时，在同一 MCP 连接调用 `manage_tools(action="activate", group="asset_gen")`，再刷新工具列表。实际连接依赖目标 Unity Editor 和共享 Blender 的插件。会话独立副本仍用 `blender`。[补验记录](../change/工作台/美术协作/2026-12-13-BlenderBridge补验.md)

## 工作台文档工具

`art.py` 使用 Python 3.9 或更高版本，只依赖标准库。以下命令在美术工作区根目录执行。只处理本地 Markdown 资料，不启动 Unity、Blender，不发布档案或改动游戏资产。

本机若 `python` 指向 WindowsApps 且返回 9009，在 PowerShell 中可把示例开头的 `python` 换成 `& "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"`，无需改全局环境。

### 只读检查

```powershell
python -B -X utf8 工具/art.py check
```

检查工作台入口、工作区技能、规范、模板、示例、项目索引和卡片、卡片直接链接的项目内 README、三层档案。逐项打印问题位置，成功退出码为 0，发现问题返回非零。

- 检查工作区内普通相对链接的目标，以及 Markdown、TXT、XML、Python、C# 链接中 `#L5` 或 `#L5-L8` 的行号范围。不会遍历源件库、项目在制目录，也不访问网络、外部工程和绝对路径。
- Git 忽略 `.log`。检查会报告指向运行日志的链接，正式引用改用去除本机路径的关键行摘录，注明原始行号和日志哈希。首次克隆缺少本机 `.codex/config.toml` 时，若配置示例齐全则仅提示一次。
- 检查各层 README 能否经本层链接到达归档页、正式档案有无残留的 `【…】` 字段、同页 `## R1` 等编号是否重复。含规则的 spec 需链接同项目的变更。
- 仅检查结构。文件存在无法证明内容正确、资产授权完备或 Unity 实测通过。正式引用仍要复核原文与哈希。复杂 Markdown、网页锚点和同物异名需人工核对。

### 生成在制资料

下列示例会创建演练项目的实际文件，使用时替换项目代号、主题和模板关键词。

```powershell
python -B -X utf8 工具/art.py new 远山 R01-地图驿站 2D UI
python -B -X utf8 工具/art.py new 远山 R02-背包切换 UI 转场 核对
python -B -X utf8 工具/art.py new 远山 R02-站台路牌 3D 材质 核对
python -B -X utf8 工具/art.py new 远山 R03-高架货场 场景 核对
python -B -X utf8 工具/art.py new 远山 R04-信使跑步 动作 核对
```

首次创建 `项目/远山/项目卡.md`，按所选[模板](../模板/README.md)生成 `项目/远山/制作/R01-地图驿站/` 下的资料。后续主题沿用原卡，同名主题拒绝覆盖。目录名接受 1 至 80 个中文、字母、数字、下划线、连字符或内部空格，含空格时加引号。只用单个目录名，避免传入路径。已有特殊名称的项目可直接手工套用模板。

优先使用[项目索引](../项目/README.md)中的正式代号。唯一的旧名会沿用对应的项目卡，例如 `3DTest1` 对应《潮痕放映社》。旧名不区分大小写。遇到 `3DTest` 这样的重名，工具会列出《逆晓列车》和《驮春记》，在写入前退出。改用正式代号即可。

用“场景”生成的[场景与灯光](../模板/设计/场景与灯光.md)包含俯视、剖面和沿路检查。设计模板指向工作区规范和示例的相对链接会按新目录调整。已有在制资料不会自动改写。

补充项目卡后将入口加入[项目索引](../项目/README.md)。在制文件按需填写或删减，正式交付按[美术归档](../规范/归档.md)另行记录。

### 回归测试

```powershell
python -B -X utf8 -m unittest discover -s 工具 -v
```

创建和异常用例使用临时目录，实际工作台只做读取检查。
