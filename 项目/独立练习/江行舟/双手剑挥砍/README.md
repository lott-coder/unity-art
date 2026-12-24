# 江行舟 · 双手剑上步下劈

[打开试招页](上步下劈.html)　[原速三遍](江行舟-双手剑挥砍.mp4)　[无剑光三分之一速](无剑光慢放.mp4)　[关键姿势](挥砍关键姿势.png)

**J** 从持剑架势挥砍一次，收剑后停在起势。空格切换播放和暂停，左右方向键逐帧，点击手部近景可放大。可切换 ¼ 倍、½ 倍、原速和剑光。页面包含全部画面，离线打开即可。

## 动作

沿用[正握跑](../跑步练习/正握/README.md)的江行舟，重画剑、缠柄和左右手。按同一原画坐标，从柄尾到剑尖由 262 增至 451，剑身最宽处约从 12 增至 32。右手靠剑格，左手靠柄尾，握点间隔 56。右手从手背看，左手从拇指和掌心一侧看。[同尺度新旧剑](双剑同尺对照.png)　[双手近景](双手正握.png)

| 帧 | 动作与观察点 |
| --- | --- |
| 00–13 | 双脚支撑，髋向后沉，剑尖先放低。 |
| 14–34 | 抬起前脚，提剑过顶。近侧右肘向后带，视线从两臂之间露出。 |
| 35–40 | 身体前移，前脚落稳，剑尖仍在身后。 |
| 41–51 | 肩、肘、手把刃带下来。第 46 帧剑身接近水平，第 51 帧剑尖最低。 |
| 52–99 | 剑尖小幅回弹，衣摆和巾尾稍晚跟上，再撤前脚回架。 |

机位固定，朝右，整段 100 帧，60 Hz，约 1.67 秒。演示为无目标挥空，未设命中事件、伤害判定或停顿。原速与慢放都是无声的 1920 × 1200 MP4，时长各 5 秒。

## 源件和导出

- [可编辑 Spine Studio C# 工程](源件/Xingzhou_Cleave.spineproj)含 Cleave，29 骨、28 槽。右前臂带 palm，jian 跟随 palm，leftPalm 固定在 jian 的局部坐标 (−56, 0)。grip 和 leftGrip 压在柄前。调左臂时同时复查 leftForearm 末端。arc 为独立剑光槽，40–50 帧可见，51 帧清空。
- [Spine Unity 4.1 资源](导出/SpineUnity41.zip)解压到配有匹配版 spine-unity 的单独目录，保留同名 JSON、atlas.txt、PNG。使用预乘 Alpha，图集 4096 × 3976，按原尺寸导入并关闭非二次幂缩放。建议先单次播放 Cleave。包内不含第三方运行库。
- [透明帧含剑光](导出/CleavePNG.zip)和[纯角色透明帧](导出/CleanPNG.zip)各有 Cleave_00 至 Cleave_99，文件名相同，择一或分目录放置。每张 1152 × 800，RGBA，固定地面原点从左下计为 (464, 48)，归一化 Pivot 为 (0.402778, 0.06)。按 60 张每秒顺序播放，无重复尾帧。根点固定，髋和前脚的上步已画入片段。
- [双手剑 SVG](源件/Greatsword.svg)和[透明 PNG](导出/Greatsword.png)为独立武器。PNG 为 1864 × 384，右手握点从左下计为 (456, 192)，左手为 (232, 192)。[矢量原稿](源件/分件及逐帧SVG.zip)含 434 张分件、100 张整帧和 4 张场景分层。[离线制作包](源件/离线制作.zip)内附复建说明与版本锁定文件，制作工具保留在 Unity 工程外。

## 复查

[试摆修订](验证/举剑与落剑修订.png)左列为初摆，右列为成稿，按同一局部镜头重放第 34、51 帧。高位原先由前臂遮住脸，低位后手贴在膝盖上。把高位握点和肘向后带，低位两手向前上方送，调整前脚与后脚的支撑距离。近侧手臂在提剑和出剑途中仍会短暂经过脸前，蓄力停留时可看清视线。

SpineCLI [重开、校验和抽帧](验证/Spine复验.json)通过。用官方 4.1.56 运行库回读 Unity 导出，每帧细分 16 份，含闭合点共 1,601 次。两握点相对剑柄的最大偏差为 0，左前臂末端距后手中心最大 0.072，后脚尖与前脚支撑段最大偏移分别约 0.013、0.032，剑尖最低距地约 14.30。数值单位为原画像素。完整方向与手指遮挡另看近景。[逐时刻检查](验证/逐时刻检查.json)　[逐帧数据](验证/握点及剑路.csv)　[文件校验值](验证/SHA256.txt)

重新解压离线包、安装锁定依赖、从头复建。两套共 200 张 PNG、导出的骨架 JSON 和图集 PNG、两条视频均与初次生成的成品逐字节一致。Chrome 桌面与窄屏视口已试单次出招、循环、暂停、逐帧、变速、剑光和近景。原速文件解码 300 帧，浏览器实播有少量显示丢帧，逐帧核对应使用试招页或透明帧。未接入《渡口试剑》、旧 Unity 包或 Unity 实机。

## 参考与授权

角色与渡口沿用本系列自有原稿，双手剑、双手、挥砍和剑光为此次原创。只读核对 0 A.D. 的双手剑 [01](https://github.com/0ad/0ad/blob/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/animation/biped/infantry/swordsman/attack_melee_2h_01.dae)、[02](https://github.com/0ad/0ad/blob/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/animation/biped/infantry/swordsman/attack_melee_2h_02.dae)、[03](https://github.com/0ad/0ad/blob/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/animation/biped/infantry/swordsman/attack_melee_2h_03.dae)的手、前臂、胸髋、脚部轨道与[播放配置](https://github.com/0ad/0ad/blob/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/variants/biped/base_swordsman_2hand_ready.xml#L12-L14)，另查 [Spine Hero 4.2.22](https://github.com/EsotericSoftware/spine-runtimes/blob/0cc0803ea7003a51a1939b87262c8bedb4986494/examples/hero/export/hero-pro.json)的手、武器层级和 attack 轨道。外部参考仅用于观察结构与节奏。未移植外部图像、骨架、曲线或事件。尚缺同画风侧视近景的直接多人评审，结论限于本次离线单件复查。
