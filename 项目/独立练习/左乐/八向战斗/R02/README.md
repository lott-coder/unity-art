# 左乐 · 手形与挥剑修订

[试剑](预览/八向试剑.html) · [原速八向](预览/八向挥剑.mp4) · [同速无剑光对照](预览/无剑光同速对照.mp4) · [手形近景](预览/手形与发力.png) · [站姿](预览/八向站姿.png)

试招页默认朝东，关闭剑光。鼠标点击八方或用 WASD 转向，空格挥剑。左右方向键逐帧查看，点「出剑」看第 33 帧。对照视频左边为初版，右边为 R02，顺序为东南、东、西、南。两版在同一时刻起动，各自按原速播放，初版先回到站姿。

## 修了什么

沿用[三视图](../设计/左乐三视图.png)和斜俯视机位。初版两手共用拳形，抬手时前臂与手掌一起扭转。现在右手垂下时略收指，引剑时伸展，随重心前移向后平衡。左手将腕袖、握柄、指节和拇指按遮挡次序绘制，食指在剑格一端。上臂、前臂和空手可以分别前后换层。正背方向从轴向看剑会显短，西北等方向已调刃面投影。

前脚在第 30 帧前后落稳，第 33 帧剑锋经过前方，第 39 帧附近完成随挥。披风、尾梢比肩手晚回落。第 60 帧是回到站姿的边界，PNG 只存 00 至 59。改版每招 1 秒，原来约 0.933 秒。旧的第 14 帧和命中窗口不能直接沿用。画面重拍仅供动作对齐，不含命中事件、碰撞或位移驱动。

## 交付与使用

| 文件 | 用法 |
| --- | --- |
| [Spine Studio 工程](源件/ZuoLe8.spineproj) · [分层 SVG](源件/八向分层SVG.zip) | 17 骨、28 槽，8 个静态站姿和 8 个单次挥剑。上臂、前臂、右手、剑和握剑手可随朝向及姿势换层。握剑的指节和剑柄同一附件内合成，改手指请从 SVG 路径或离线原稿调整。每向挥剑 SVG 为 5 列 12 行。 |
| [Spine Unity 4.1](导出/SpineUnity41.zip) | 已有匹配的 spine-unity 4.1 时导入。JSON、atlas.txt 和 4 页 PMA 纹理放在一起，保留原尺寸，Max Size 4096，关闭 NPOT 缩放。播放 Idle_E、Slash_E 等片段，先以零混合复查。页宽 4096，高度分别为 4092、3972、4044、2992。无压缩 RGBA32 全驻留约 236 MiB，需在目标平台另测。 |
| [PNG 图集](导出/Sprite8.zip) | 不依赖 Spine。Stand 单图。Slash 带剑光，NoFx 无剑光。每向两页各 3360 × 3456，_0 对应 00–29，_1 对应 30–59。左上起逐行向右，每页 5 列 6 行，格宽 672、高 576，无边距和间隔。两版择一，按方向与状态取图。 |
| [动作坐标](导出/Motion.json) | 60 fps。与初版同画布，脚点从左下计 (336, 112)，归一化 Pivot (0.5, 0.19444444)。坐标表从脚点向右、向下为正，单位为原画像素。gripL、bladeTip 分别为左手握点与剑尖。 |
| [离线原稿与导出](源件/动作绘制与导出.zip) | 仅用于美术工作台。source.cjs 与 cuts.json 保留路径、手指、姿势和时序。复建时在新目录安装 package.json 依赖，Node 24 依次运行 cook.cjs 0 8、用 PowerShell 7 运行 build.ps1，再用 Node 运行 bake.cjs、blit.cjs 和 verify-sprites.cjs。build.ps1 使用公司 SpineCLI。生成工具不放入 Unity。 |

[回读记录](验证/动作回读.json) · [两版位移](验证/位移比较.csv) · [交付哈希](验证/交付SHA256.txt)。SpineCLI 验证 16 段并抽查 88 个姿势。核对 1,496 个骨位置、1,264 个可见附件的大小与位置。PNG 带光、无光共 960 格，逐像素复读与各自原帧一致。离线试招页在 Chrome 检查切向、单帧、关开剑光和收招。尚未在具体 Unity 游戏内验收。原角色来自用户提供的《明日方舟》左乐形象，延续个人练习范围，商用及发布授权未核实。

## 参考核对

检索了游戏 SVG 与 2D 持剑动作。打开 Delapouite 的 [Sword Brandish 原始 SVG](https://game-icons.net/icons/ffffff/000000/1x1/delapouite/sword-brandish.svg) 看拇指横压、指缝与护手相邻位置，打开 Skoll 的 [Open Palm](https://game-icons.net/icons/ffffff/000000/1x1/skoll/open-palm.svg) 看手腕和掌缘的切线。均为图标，只作轮廓观察。前者 SHA-256 为 `fad5f67358426cc86744d70dbda5b5f8b7c40267baa03495174eb97b3fde17b6`。

逐帧打开 [LuizMelo 的 Fantasy Warrior](https://luizmelo.itch.io/fantasy-warrior) 的[连击 GIF](https://img.itch.zone/aW1hZ2UvODUwMzk1LzQ4Mjg0MDMuZ2lm/original/if8j0c.gif)，22 帧，各 100 ms，SHA-256 为 `d45974372f25b19c7f3be469a02f1d953ebf0d09cf8441308840c07586b0c454`。第 0 到 4 帧先拉开双手再让剑切过，第 17 到 21 帧看低位卸力和披风。页面有多名使用者留言，但没有同一机位下手形和八向节奏的专项反馈。[Glionox](https://glionox.itch.io/sword-swings) 与 [It Worked Yesterday](https://it-worked-yesterday.itch.io/pixel-sword-attacks) 的演示侧重武器和刃迹，无法评价肩胯承力。参考只读，均未导入、描摹或分发，不宣称整体外部对标通过。
