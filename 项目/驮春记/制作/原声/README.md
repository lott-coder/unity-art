# 驮春记 · 满满醒来

[试听全辑](听春.html)　[双结局配乐样片](试听/满满醒来.mp4)　[从冬镇到春日](试听/从冬镇到春日.wav)　[一镇三谷](试听/一镇三谷.wav)　[连扑与落冰](试听/连扑与落冰.wav)　[旅册与桥](试听/旅册与桥.wav)

山貘有六秒长的一呼一吸。青禾那句 A4、B4、D5、F♯5、E5 停在半空，冬镇用轻锤敲出来，山路上换作拨弦和笛。直到满满跨出第一步，才接出 B4、A4、D5。留下的结局由软槌和弦乐接住同一个落音。

## 从工程取用

正式根目录为 D:\やりたい放題\驮春记\Assets\Resources。四个子目录与[母版](母版/)一一对应。73 条原创双声道 WAV，48 kHz、16 位 PCM。所有资源以文件名去掉扩展名作为键的末段。九首音乐与十条环境从首帧整段循环，其他均单次。长曲和环境在 Unity 使用 Vorbis 0.86、Streaming，短音与分段演出用 PCM 预载。重印替换 WAV 时保留已有 .meta。

[程序取用清单](程序对照.json)列出本轮代码可直接请求的 66 个键。另有 5 条铺进成曲的独立底声方便重混，Step 为通用脚步，Ending 为旧版单曲备用。现行程序分走跑、分结尾，避免同时叠放备用件。音量、播放取消、位置跟随与场景绑定由程序维护。

### 路线与乐器

九首 6/8 拍成曲共 11 分 27 秒。表中速度以附点四分音符为一拍。双源切换时，起拍留给上一曲的余音。相位不同也可短交叉淡化。BossHalf 和 Boss 使用同一小节网格及和声，允许沿用播放位置。

| JourneyAudio | 曲名 | 速度 | 时长 | 声音与用途 |
| --- | --- | ---: | ---: | --- |
| Winter | 背上有雪 | 53⅓ | 90 s | 标题与冬镇，毛毡槌、低弦和满满呼吸 |
| Stage1 | 隔冰听水 | 66⅔ | 72 s | 杏溪埠，跳动的竹音、拨弦和冰下水流 |
| Stage2 | 借一截风 | 80 | 72 s | 风筝垭，高笛、纸拍和绷紧的线 |
| Stage3 | 星子过湖 | 50 | 76.8 s | 冻星台，玻璃音、留白与远冰响 |
| Battle | 绕到花后 | 100 | 57.6 s | 普通交锋，短拨和交错皮鼓 |
| Boss | 谁守着山口 | 100 | 76.8 s | 三位守主，低弓弦和应答重鼓 |
| BossHalf | 鹿角第二声 | 100 | 76.8 s | 霜冠鹿半血，低鼓加切分，弦乐加倍 |
| Return | 壶上白汽 | 64 | 75 s | 已带回春脉的镇子，保留较轻的呼吸 |
| Spring | 驮春记 | 64 | 90 s | 尾声后，完整短句进入日常 |

[环境](母版/Ambience/)中 Breath、FrozenStream、PassWind、TautLine、IcePlain 已轻铺进对应曲目，另存[不含底声的版本](纯乐/)。TeaStall、KiteShop、Observatory 依次在梨婆、阿绫、朔附近加入，Wheel 和 StarPool 用于水车与星池。回镇曲、春日曲没有烘入摊位近声。

### 满满起身

| 声音键 | 起点 | 长度 | 对应事件 |
| --- | ---: | ---: | --- |
| EndingAudio/Offer | 0 | 2.7 s | 青禾交出杏核 |
| EndingAudio/Rise | 2.7 | 10.1 s | 两结局共用的归种、睁眼、起身、三谷复苏 |
| JourneyAudio/Wake | 4.18 | 7.84 s | 与 Rise 并行，短鼻息、抖雪、木架承重、站稳 |
| JourneyAudio/Together | 12.8 | 4.8 s | 交齐三件时插入，碗、丝线、星盘各 1.6 秒 |
| EndingAudio/Travel 或 Stay | 12.8 或 17.6 | 7.9 s | 分支第 0.85 秒落主音，远行踏雪，安家低头 |

[远行](试听/远行.wav)为 20.7 秒，[相聚与安家](试听/相聚与安家.wav)为 25.5 秒。时间从音频首帧计，不含 DSP 调度预留。配乐样片沿用[背上镇样片](../背上镇/预览/满满初醒.mp4)画面，顺序为完整的 18 秒远行、安家后半段、冬眠回照。样片没有游戏前导和可选相聚，也没有实机录音。

### 拂花与锁向

- [战斗音效](母版/CombatAudio/)的 Walk1–3 和 Run1–3 按步点轮换。Slash1–3 的风声经过手心后，交给 Contact、Peel、Break 或 Defeat 表达实际结果。Dash 有短促下坠，Drink 有杯口和吞咽。Plant 由土响向外展开，Recall 沿一个方向收束。Ready 专供重新可用。
- Windup 的上扬、WarnIce 的短坠、WarnShock 的外扩和 WarnFreeze 的向内收拢对应四种起手。Lock 双击表示已锁定。Rush、Ice、Shock、Freeze 在生效时播放。Hurt 仅表示受伤。Phase 为半血入段。Recoat 与 Break 的碎冰方向相反。净化的上行和声留在 Defeat。
- [连扑与落冰](试听/连扑与落冰.wav)前 7 秒含走位、三掌、闪收和重新覆壳。8.66 秒扑冲，8.841 秒削壳，8.89 秒再次蓄势，9.18 秒锁向。10.5 秒起三次落冰。14.5 秒起单独比较震圈与外圈的预警和生效。19.56 秒起依次接触、削壳、打断、净化。[守主单声道](试听/守主单声道.wav)和[预警电平](预警.csv)用于对照。
- [旅程音效](母版/JourneyAudio/)含 Move、Page、Back、Confirm、Buy、Equip、Token、Deliver、Bloom、Tea、Lose、Retry。Depart 盖住离镇切入，Bell 回镇时与首次 Clear 或重游 Win 同起。移选和换纹可以连按。

## 编辑与复核

乐谱、拟音、乐器和反射响应全部为本次原创。未用采样库、外部录音、第三方乐谱或预置音源。只在工作台使用离线工具。用 [MIDI](MIDI/) 查看九首分轨谱，960 PPQ。合成引擎以 [score.py](源件/score.py) 为准，修改 MIDI 不会反写。琴弦、笛膜、弓弦、气息、鼓皮与共振见 [loom.py](源件/loom.py)。结局按秒编排在 [dawn.py](源件/dawn.py)。

Python 3.12，依赖见 [requirements.txt](源件/requirements.txt)。在源件目录用独立环境执行以下命令会重印工作区母版，需先保留要比较的旧版。

```powershell
python -m pip install -r requirements.txt
python hills.py
python foley.py
python score.py
python beds.py
python dawn.py
```

[Studio.cs](源件/Studio.cs) 只在同版本空白 Unity 工程 Assets/Editor 中运行。把母版目录内容复制到该隔离库 Assets/Resources，调用 Studio.Print。第一次交付从该库复制 WAV 与 Unity 生成的元数据。重印时保留目标 GUID，核对 [Unity 导入表](UnityAudio.csv)。正式工程中无制作工具。

[check.py](源件/check.py) 对正式工程只读，核对 GUID、键、哈希、采样帧数、4 倍过采样峰值、响度、单声道与接点，短于 400 毫秒的片段不记 LUFS。[逐件结果](逐件复核.csv) · [循环接缝](试听/十九处回环.wav)按上表再接环境文件名字母序，每两秒中点回环。[preview.py](源件/preview.py) 从工程音频重印试听，[album.py](源件/album.py) 更新本地听春页。

[版本证据](复验版本.sha256) · [首轮](首轮.xml) · [主流程复验](PlayMode.xml) · [扩查 14 项](终验.xml) · [单档联测](单档联测.xml) · [单档与结局复验](单档复验.xml) · [交付记录](../../../../change/驮春记/原声/2026-12-14-满满醒来.md)。后台测试覆盖资源取用与相应流程。频段与响度判断来自离线试听，未录制玩家设备输出。
