# 本机 Blender 5.2.5 LTS 与 Unity MCP

2026-12-14 · [工作台 R8](../../../spec/工作台/美术协作.md) · [使用入口](../../../工具/README.md) · [原登记](2026-12-13-工程级美术工具.md) · [上次 Bridge 补验](2026-12-13-BlenderBridge补验.md)

## 本机改动

按用户选择，当前 Windows 用户的桌面、开始菜单、`.blend` 关联、`blender` 命令和美术工作区都使用 Blender 5.2.5 LTS。安装在 `%LOCALAPPDATA%\Programs\Blender Foundation\Blender 5.2`。保留 4.5.5 与其原偏好。Windows x64 ZIP 的 SHA-256 与[清华镜像校验文件](https://mirrors.tuna.tsinghua.edu.cn/blender/release/Blender5.2/blender-5.2.5.sha256)及其他发布镜像一致，主程序与启动器均通过 Blender Foundation 签名检查。

原机只有用户级 MCP 注册。补齐本地 `.codex/config.toml` 和 `%LOCALAPPDATA%\CodexBlenderMCP` 下的管理器及两个 Python 环境，保留用户级 Codex 配置。MCP for Blender 2.5.2 对应插件 2.3，协议由 18 升至 19。Blender MCP Bridge 0.1.4 在桌面版使用独立命令名，避免两个插件抢占启动命令。工作区只将扩展工具接入当前会话的副本。Unity MCP 10.3.0 沿用本机 18433 端口。

## 实测范围

- 新 Codex 会话列出 16 个 Blender 工具和 104 个扩展工具。两个副本同时运行，进程、端口及目录不同。已验证查看视口、保存、释放、恢复、从外部文件创建工作副本和保留上一份文件。
- 读取项目目录下 18 份 Blender 5.1 源稿并另存副本，复查网格、骨架、动作数据和文件贴图路径。未发现缺失的文件贴图，原件 SHA-256 全部保持不变。未逐镜头比对渲染和动画。
- Unity 2021.3.53f1 临时工程通过 MCP 读到样件层级。独立副本导出的 FBX 在 Unity 中有 24 个顶点、12 个三角形，尺寸为 1.25 × 0.75 × 0.5 米，材质为 `ArtProbeTeal`。桌面插件另经 Unity 的 `blender_bridge` 导入一个 FBX。此路径无需配置插件源码同步。
- 临时工程发生脚本域重载后，使用编辑器菜单退出时返回异常码。重开同一工程后两份模型均有可用网格，批处理再次读取层级并正常退出，退出码为 0。未改正式 Unity 工程，未做正式场景 Play 验收。

## 证据和回退

本机 `%LOCALAPPDATA%\CodexBlenderMCP\checks\20261214-01a272c9` 下的 `codex-check.log`、`sources.json`、`unity-bridge-import.log`、`final-results.txt` 和 `final-exit.txt` 保存实测结果。旧快捷方式与原 4.5 插件备份在同一目录。回退时先保存并释放副本，恢复旧快捷方式，用 4.5 的 `--register` 恢复当前用户文件关联，同步调整本机管理器路径与命令入口。回退前保留新版文件，用原稿副本测试兼容性。
