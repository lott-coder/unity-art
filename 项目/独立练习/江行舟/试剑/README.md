# 渡口试剑 · 江行舟

[双击试玩](渡口试剑.html)　[看一轮演示](试玩演示.mp4)　[Unity 原生动作包](Unity/JiangXingzhou.unitypackage)　[美术及网页源件](制作/渡口试剑源件.zip)

用 Chrome 或 Edge 打开 HTML。场景、人物和声音都在这一个文件里，断网可玩。先向右靠近竹桩，等脚下的圈亮起，按 J 出剑。到另一排斩断第二根。最后靠近悬灯下方的金圈，面向灯，按空格起跳，升起后按 J。三处目标可以任意顺序完成，完成后自动轮换三套布置。

| 操作 | 键盘 | 触屏 |
| --- | --- | --- |
| 水平 X | A、D 或左右键 | 摇杆左右 |
| 纵深 Z | W 往远处，S 往近处，或上下键 | 摇杆上下 |
| 高度 Y | 空格起跳，自动落地 | 跃 |
| 斩击 | J，跳起后按 J 为空中斩 | 斩 |
| 显示实时坐标 | C | 右上角三轴图标 |
| 暂停、重置、静音、全屏 | Esc、R、M、F | 右上角对应按钮 |

地面中心为 X、Z 原点。跳跃只改变角色高度，地面光圈显示落点。走向远处时人物缩小并被近处物件遮挡，跳起不会改变所在排。出剑沿最近一次左右朝向，纵深相差超过 75 个场地单位会挥空。悬灯需在空中挥剑且接触时高度超过 88。坐标是本场景的逻辑单位。

## Unity 中使用

导入 [JiangXingzhou.unitypackage](Unity/JiangXingzhou.unitypackage)，将 `Assets/JiangXingzhou/JiangXingzhou.prefab` 拖入场景。默认播放 Idle。根物件有 SpriteRenderer 和 Animator，使用 Unity 默认精灵材质。包内无运行脚本，不依赖 Spine。移动、跳跃高度、前后遮挡、朝向和命中由接入方控制。可用 Animator.Play 按下表选择状态。非循环片结束后需切回移动或待机。

| 状态 | 时长，按 60 Hz | 用法 |
| --- | --- | --- |
| Idle | 74 拍 | 原地循环，围巾和发梢随风 |
| Run、RunAway、RunNear | 各 32 拍 | 横向、背向镜头、朝向镜头循环。Run 原画向右，向左用 SpriteRenderer.flipX。前后跑恢复原朝向 |
| Jump | 45 拍 | 完整的预备、上升、收腿、下落和落地，根位置不变 |
| Rise、Fall、Land | 18、18、5 拍 | 需按物理状态切换时单独使用。避免和 Jump 叠放 |
| Slash、AirSlash | 26、23 拍 | 横向地面斩与空中斩。横剑接触分别从第 11、9 拍开始，从 0 计 |

36 张 RGBA 精灵使用 768 × 544 固定画布，240 PPU，左下原点的脚点为 (384, 44)。Full Rect、Bilinear、Clamp、无 mipmap、无纹理压缩。按全量常驻 RGBA32 估算约 57.4 MiB，尚未做目标机性能测量。[逐帧时序](制作/times.txt)与[原画锚点](制作/map.json)可用于重新切片和比较。动作采用整帧重绘，兼顾正背转面、遮挡翻转和空中收腿。没有骨骼绑定及连续的八向转身。

## 制作与复查

- 依据[江行舟原立绘](../导出/JiangXingzhou.png)新绘动作、秋江渡口和道具，使用内置 imagegen，留存[生成指令](制作/Prompts.md)。音效离线合成。解压源件可编辑原图、动作表、音效和网页，构建方式见包内 README。已从压缩包重建并核对 HTML 字节一致。外部作品只读观察，无外部角色或音乐移植。
- 用 [Chrome 本地文件测试](验证/Checks.txt)复核键盘、斜向、边界、换排、跳跃、地面和空中命中、暂停重置、换轮及模拟触屏。先前举剑时竹桩就断了，已推迟到[横剑接触](验证/06Slash.jpg)。[背向跑](验证/02Away.jpg)、[迎面跑](验证/03Near.jpg)、[跳跃与落点](验证/05Jump.jpg)、[挑灯](验证/08AirSlash.jpg)、[触屏布局](验证/10Touch.jpg)。演示采用浏览器按键回放，按固定步长每秒取 30 帧，声音按实际事件时点离线合成。未在手机真机验证。
- [Unity 2021.3.53f1 复读](验证/FramesChecked.txt)对预制体逐片采样，10 段共 305 个采样点和源图均匹配。核对最终包内 51 个资源及目录条目的文件和 meta。网页的练习场、剑光、输入及计分单独保存在试玩源件里。没有改动既有工程。
- 参考筛选时查看 [SuperTux v0.7.0 的跳跃序列配置](https://github.com/SuperTux/supertux/blob/v0.7.0/data/images/creatures/tux/tux.sprite#L187-L218)、第 0 和第 5 张原图及[升降切换](https://github.com/SuperTux/supertux/blob/v0.7.0/src/object/player.cpp#L2227-L2230)。角色按竖直速度切换前三张和后五张，[原评审](https://github.com/SuperTux/supertux/pull/2333)未覆盖本次持剑纵深跑和跳斩。[Spineboy 4.2.22 的动作数据](https://github.com/EsotericSoftware/spine-runtimes/blob/4.2/examples/spineboy/export/spineboy-pro.json)可查脚步事件，角色比例和持械方式不同。两者仅供排查动作时序。另核对《反拍街区》凌的 Run.anim 与 Actors.cs 的地面和高度分离方式，未把其他项目的轴约定套入本次场景。缺少同风格、同镜头且有针对性多人反馈的质量标杆，保留本次功能和画面实测结论。
