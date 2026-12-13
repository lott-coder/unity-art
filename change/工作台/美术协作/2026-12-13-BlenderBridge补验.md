# Blender Bridge 工具可见性补验

2026-12-13 · [工作台 R8](../../../spec/工作台/美术协作.md) · [原注册记录](2026-12-13-工程级美术工具.md) · [调用方法](../../../工具/README.md)

按[工程配置](../../../.codex/config.toml)在本机临时启动 Unity MCP 10.3.0，未连接 Editor。首次列出 29 个工具。`manage_tools` 的 `list_groups` 返回 `asset_gen` 默认关闭，组内包含 `blender_bridge`。在同一 HTTP 连接启用该组后列出 35 个工具，确认 Bridge 提供 `status`、`import_model` 等操作。关闭该组后工具集合恢复原状，临时服务已停止。

本次只核对工具发现与参数，未操作共享 Blender 或验证模型导入。未更改工程和用户的 MCP 注册项。
