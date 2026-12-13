# 美术工作台本地工具

## 工程级 MCP

从 `Unity美术` 根目录打开 Codex，使用[工程配置](../.codex/config.toml)。本机已信任该目录。单独从 `工具` 子目录启动时，实测未加载根目录配置。可在根目录核对登记项和启用状态。

```powershell
codex mcp get blender
codex mcp get unityMCP
```

- **Blender**　复用本机 `%LOCALAPPDATA%\CodexBlenderMCP` 下的 Python 环境和 `manager.py`。按[独立副本流程](../AGENTS.md)使用 `get_workspace`。迁机或移动安装目录后，核对工程配置中的 `command` 和 `args`。
- **Unity**　`unityMCP` 连接本机 `http://127.0.0.1:8081/mcp`。操作场景前确认目标 Editor 已连接，并核对副本与使用权。服务离线时先检查 Unity 的 HTTP Local 地址和服务状态，恢复后在 Codex 中重新加载工具。
- **Blender Bridge**　`blender_bridge` 由 `unityMCP` 的 `asset_gen` 组提供，无需单独注册服务。需要与共享 Blender 交接且列表中缺少该工具时，在同一 MCP 连接调用 `manage_tools(action="activate", group="asset_gen")`，再刷新工具列表。实际连接依赖目标 Unity Editor 和共享 Blender 的插件。会话独立副本仍用 `blender`。[补验记录](../change/工作台/美术协作/2026-12-13-BlenderBridge补验.md)

## 工作台文档工具

`art.py` 使用 Python 3.9 或更高版本，只依赖标准库。以下命令在美术工作区根目录执行。只处理本地 Markdown 资料，不启动 Unity、Blender，不发布档案或改动游戏资产。

### 只读检查

```powershell
python -B -X utf8 工具/art.py check
```

检查工作台入口、工作区技能、规范、模板、示例、项目索引和卡片、三层档案。逐项打印问题位置，成功退出码为 0，发现问题返回非零。

- 检查工作区内普通相对链接的目标，以及文本链接中 `#L5` 或 `#L5-L8` 的行号范围。不会遍历源件库、项目在制目录，也不访问网络、外部工程和绝对路径。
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

《逆晓列车》沿用[同一份项目卡](../项目/逆晓列车/项目卡.md)。输入 `逆晓列车` 或原工程名 `3DTest`，制作资料都写入 `项目/逆晓列车/制作/`。

用“场景”生成的[场景与灯光](../模板/设计/场景与灯光.md)包含俯视、剖面和沿路检查。设计模板指向工作区规范和示例的相对链接会按新目录调整。已有在制资料不会自动改写。

补充项目卡后将入口加入[项目索引](../项目/README.md)。在制文件按需填写或删减，正式交付按[美术归档](../规范/归档.md)另行记录。

### 回归测试

```powershell
python -B -X utf8 -m unittest discover -s 工具 -v
```

创建和异常用例使用临时目录，实际工作台只做读取检查。
