# 美术工作台本地工具

## 工程级 MCP

从 `Unity资深美术` 根目录打开 Codex，使用[工程配置](../.codex/config.toml)。首次克隆时按[配置示例](../.codex/config.example.toml)填写本机路径与端口。单独从 `工具` 子目录启动时，实测未加载根目录配置。在根目录核对登记项和启用状态，改完配置后用新会话复查。

```powershell
codex mcp get blender
codex mcp get unityMCP
```

- **Blender**　复用本机 `%LOCALAPPDATA%\CodexBlenderMCP` 下的 Python 环境和 `manager.py`。按[独立副本流程](#blender-独立副本)使用 `get_workspace`。本机桌面与独立副本均使用 5.2.5 LTS。扩展工具 `blender_workspace_tools` 连接同一会话的副本。迁机时要一并准备管理器、插件和 Python 环境，确认程序路径。
- **Unity**　以 Unity 的 HTTP Local 地址为准。本机 `unityMCP` 连接 `http://127.0.0.1:18433/mcp`，示例端口仅供参考。打开带自动启动包的目标工程后，确认 Editor 已连接，再核对副本与使用权。服务恢复后在 Codex 中重新加载工具。
- **桌面扩展**　共享 Blender 的主插件使用本机 9876 端口。其他工作区需要用户级 `blender_tools` 时，在桌面 Blender 的侧栏 `MCP Bridge` 点击 `Start MCP Server`，本机 18008 端口随该桥接服务启停。美术工作区的独立副本无需手动启动桌面插件。[本机安装与验证](../change/工作台/美术协作/2026-12-14-本机Blender与Unity接入.md)
- **Blender Bridge**　`blender_bridge` 由 `unityMCP` 的 `asset_gen` 组提供，无需单独注册服务。需要与共享 Blender 交接且列表中缺少该工具时，在同一 MCP 连接调用 `manage_tools(action="activate", group="asset_gen")`，再刷新工具列表。实际连接依赖目标 Unity Editor 和共享 Blender 的插件。会话独立副本仍用 `blender`。[补验记录](../change/工作台/美术协作/2026-12-13-BlenderBridge补验.md)

## Blender 独立副本

只有需要 Blender 的任务才通过 `blender` 启动实例。每个 Codex 会话按自己的 ID 使用独立的隐藏窗口进程、动态端口、工作文件、临时目录和导出目录。无需手动打开 Blender 或分配端口。Unity MCP 的 `blender_bridge` 连接共享实例，不能用它编辑、检查或导出独立副本。

| 当前要做的事 | 在本会话调用的工具 |
| --- | --- |
| 开始制作或继续上次工作 | `get_workspace` 启动或恢复实例，读取 `work` 和 `exports` 的实际路径。用 `get_scene_info` 确认当前场景，必要时用 `look` 查看视口。 |
| 从已有模型开始 | 调用 `open_working_copy`，参数 `source` 填已有 `.blend` 的绝对路径。该操作会替换当前场景，上一份工作保留为 `previous-*.blend`，路径见返回值 `previous`。 |
| 保存阶段成果 | 调用 `checkpoint_workspace`，保存到本会话的 `work.blend`。管理器也会在执行代码、导入资产等操作后尝试保存。异步渲染或烘焙结束后再保存一次。 |
| 结束本次制作 | 确认保存成功且后台任务已结束，再调用 `release_workspace`。工作文件保留，回到原会话可继续。 |

**续作时直接恢复原会话。** 重复从初始源文件打开副本会把当前进度切换回源文件版本。换会话接手时，使用上游交付的源文件创建自己的副本，避免两人编辑同一个工作文件。

### Blender 文件与导出

- 本机工作目录为 `%LOCALAPPDATA%\CodexBlenderMCP\sessions\<会话 ID>\`。以 `get_workspace` 返回的路径为准。进程重启后 PID 和端口可能变化。
- 外链贴图和素材库仍指向原文件。共享素材按只读使用，需要修改时先复制并在副本中重新关联。脚本显式指定的绝对路径仍可写到会话目录以外，保存、烘焙和导出前检查目标路径。
- 导出到本会话的 `exports` 目录。若项目采用 GLB，可用 `bpy.path.abspath('//exports/模型名.glb')` 取得路径。格式、单位、轴向、材质和动画设置按目标项目要求选择。
- 确认导出结果后，按项目原有流程将成品及依赖交到约定位置。需要交付可编辑源文件时，一并处理外链依赖。避免让 Unity 正式资源引用个人临时目录，也不要覆盖其他岗位维护的资源或预制体。

### Blender 恢复与排查

- **找不到工具**。检查 `blender` 服务下是否有 `get_workspace`。旧会话未加载新配置时，重启 Codex 后回到原会话。不要改用共享实例继续制作。
- **实例已被占用**。回到原会话继续工作，或由持有该实例的会话保存并释放。不要删除锁文件、强占端口或关闭其他人的进程。
- **脚本报错或保存失败**。部分修改可能已经生效。先检查场景，避免重复执行。若保存失败，保留当前进程并优先恢复成果。异常退出后检查最近一次成功保存的 `work.blend`、备份及本会话的 `tmp`。
- **后台进程消失**。默认空闲 15 分钟后自动回收，检测到渲染或对象烘焙时会推迟。重新调用 `get_workspace` 即可恢复已保存的工作。
- **缺少插件或性能下降**。独立实例使用单独的配置，个人启动场景和第三方插件不会自动带入。多个实例共用内存和显卡，资源不足时错开重型渲染或烘焙。

## 工作台文档工具

`art.py` 使用 Python 3.9 或更高版本，只依赖标准库。以下命令在美术工作区根目录执行。只处理本地 Markdown 资料，不启动 Unity、Blender，不发布档案或改动游戏资产。

本机若 `python` 指向 WindowsApps 且返回 9009，在 PowerShell 中可把示例开头的 `python` 换成 `& "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"`，无需改全局环境。

### 按任务检索

```powershell
python -B -X utf8 工具/art.py context --project 驮春记 --task 角色动作
python -B -X utf8 工具/art.py find "跑步 脚滑" --limit 3 --sha256
python -B -X utf8 工具/art.py find "菜单 转场" --project 逆晓列车
python -B -X utf8 工具/art.py recent --project 驮春记
python -B -X utf8 工具/art.py recent "青禾" --project 驮春记 --no-cache
```

- **接手任务**　`context` 给出阅读清单。先核对项目卡和规格，优先看与规格同一行的原件链接，回查真实工程、原件与同模块变更，再看专项和案例。按[技能表](../.agents/skills/unity-art/SKILL.md#按任务选读)首列匹配任务词，支持 `"UI 转场"` 这样的组合。用正式项目代号，唯一旧名也可。无项目参数时只给通用入口。未命中规格或缺卡时回查工程，不能据此推定可制作。
- **按现象找方法**　`find` 按空格拆词，识别已知任务词与少量近义词。多词命中优先，单词也会返回。指定项目时仅查该项目资料与专属权限、通用规范和工作台经验，同等命中优先列该项目。标题、路径和正文都会影响排序。每份资料只列一处，返回相对路径、行号、章节、命中词和短摘录。目录页排后。
- **追溯变更**　`recent` 只查按日期命名的 change，可选项目和检索词。按文件名日期倒序，同日按变更索引顺序，不推断实际时刻。`recent` 和 `find` 默认最多 5 份，`--limit` 改条数，`--sha256` 附原文件哈希。摘要可能省略上下文，引用前用 `Get-FileHash -Algorithm SHA256 -LiteralPath 文件路径` 核对原件并复读对应行。
- **范围与缓存**　检索工作台 Markdown 和项目卡直接链接的本项目 Markdown，不遍历资产目录。每次按实际文件清单核对原始字节 SHA256，仅重建新增或变化文件的章节，移除消失的条目。缓存为被 Git 忽略的 `.vector-index/art-sections-v1.json`，可重建，其他索引互不影响。`--no-cache` 不读写缓存。检索只用本地关键词，模糊问题可换现象、部件或同义词查找，有可用向量索引时按用户约定补查。

### 只读检查

```powershell
python -B -X utf8 工具/art.py check
```

检查工作台入口、工作区技能、规范、模板、示例、项目索引和卡片、卡片直接链接的项目内 README、三层档案。逐项打印问题位置，成功退出码为 0，发现问题返回非零。

- 检查工作区内普通相对链接的目标，以及 Markdown、TXT、XML、Python、C# 链接中 `#L5` 或 `#L5-L8` 的行号范围。检查本地 Markdown 的常用标题锚点，跳过围栏内的示例标题。不会遍历源件库、项目在制目录，也不访问网络、外部工程和绝对路径。
- Git 忽略 `.log`。检查会报告指向运行日志的链接，正式引用改用去除本机路径的关键行摘录，注明原始行号和日志哈希。首次克隆缺少本机 `.codex/config.toml` 时，若配置示例齐全则仅提示一次。
- 检查各层 README 能否经本层链接到达归档页、正式档案有无残留的 `【…】` 字段、同页 `## R1` 等编号是否重复。含规则的 spec 需链接同项目的变更。工作台各条规则须有执行入口。技能表每行两列，首列用顿号分隔任务词，第二列给规范链接，改标题时一起核对定位。
- 仅检查结构和入口，规则含义与强度仍须人工比对。文件存在无法证明内容正确、资产授权完备或 Unity 实测通过。正式引用仍要复核原文与哈希。复杂 Markdown、网页锚点和同物异名需人工核对。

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
