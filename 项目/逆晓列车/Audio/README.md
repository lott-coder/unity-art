# 逆晓列车 · 原声母版

六首音乐合计 6 分 36 秒。全套为本项目原创的音符、编曲、合成器、冲击与拟音设计。声音从振荡器、共振模式、包络与噪声构建，未读取外部音频、MIDI、预置音色库或采样包。使用的通用计算工具没有运行时依赖。已交付的 WAV 可直接独立播放。

## 试听

- [音乐剪辑](Preview/DawnRail_Music.wav) 从 0、6、12、18、24、30 秒依次进入驾驶室、夜港、云海、日冕、首领、日出。全长 42 秒，最后保留尾声收束。
- [动作剪辑](Preview/DawnRail_Action.wav) 包括车轮与风声、菜单、跳落、挥击与接触、弹反换轨、不可弹与闪避、四技能、破势、终结、天明、收票、站钟和通关。第 3.590 秒截击，3.690–3.8775 秒留白，随后上行车笛。试听剪辑仅展示音色与建议混合方式。
- `Print` 保存原始 PCM16 WAV。交付目录为 `D:\Learning\Unity\逆晓列车\Assets\Resources\DawnRail\Audio`。交付键、游戏事件和混音约定见目标工程 `Assets/DawnRail/Art/Audio/README.md`。

## 编辑

- `MIDI` 中每曲一份标准 MIDI 1 型文件，960 PPQ，每轨按音色命名，包含八小节段落标记。DAW 可改旋律、时值和配器。通用 MIDI 回放的音色会与原创合成器不同。合成版以源谱为准，修改导出 MIDI 不会反向改写源谱。
- `Source/score.py` 保存逐小节旋律、和弦与配器，旋律的 `音高:时值` 使用 MIDI 音高和八分音符数。单独音高表示一枚八分音符，x 表示休止。每组 8 小节，主速度为每分钟 160 拍。
- `Source/band.py` 包含合成乐器、鼓组、空间与混音，`Source/studio.py` 为采样、滤波、导出工具。`Source/foley.py` 按秒编排各音效的触发时间、增益和声音层。弹反截音后添加半拍精确零值。固定种子用于重复渲染。
- 本次使用 Python 3.14 和 `Source/requirements.txt` 所列工具。编辑前备份当前母版。以下命令在 Source 内执行，会覆盖对应的 Print 与 MIDI 文件。可用独立 Python 环境运行。

```powershell
python -m pip install -r requirements.txt
python foley.py
python score.py
```

单曲可用 `python score.py NightHarbor`。可选参数依次为 Cab、NightHarbor、CloudSea、Corona、Boss、Sunrise。确认允许更新工程中的对应音频后才执行发布。发布仅复制音频并为新文件建立导入设置，保留已有 GUID。单独执行 audit.py 会重做试听剪辑并只读校验目标工程。

```powershell
$audio = 'D:\Learning\Unity\逆晓列车\Assets\Resources\DawnRail\Audio'
python publish.py $audio
python audit.py $audio
```

## 验证与界限

- `Audit.csv` 保存每个 WAV 的资源键、声道、帧数、时长、循环标记、采样峰值、4 倍过采样峰值估算、GUID 和 SHA-256。立体声文件另有响度、左右相关性和循环首尾样本差值。7 个循环均检查首尾，5 段循环音乐另做拼接试听。
- 52 个成品均已按哈希和 GUID 校验。最高 4 倍过采样估算峰值约 −2.31 dBTP。弹反共 13,800 帧，其中 4,800 帧为截音段，末尾 9,000 帧全零。六份 MIDI 的时长均与对应 WAV 相同。
- `UnityImport.csv` 记录已查到的 Unity 工程副本导入日志及 artifact ID，日志是本机临时记录。导入成功仅证明识别与处理完成。未在游戏内操作 Play，运行时音量、事件排程、压低其他声音、暂停与切曲由程序联调。
