# JVKE · this is what heartbreak feels like

[下载 V2.0 成片 · 1080p60](https://github.com/SomeVincentZyuMaths/jvke-heartbreak-feels-like-pv/releases/download/v2.0/JVKE-this-is-what-heartbreak-feels-like-v2.0-1080p60.mp4) · [四款高清封面](https://github.com/SomeVincentZyuMaths/jvke-heartbreak-feels-like-pv/releases/tag/v2.0) · [绿蛇循环动图](https://github.com/SomeVincentZyuMaths/jvke-heartbreak-feels-like-pv/releases/download/v1.2/snake-loop.gif) · [简体中文 SRT](subtitles/heartbreak.zh-CN.srt) · [English SRT](subtitles/heartbreak.en.srt) · [背景提示词](prompt/image/)

| 黑胶唱片 | 副歌里的 snake |
| :---: | :---: |
| [![唱片中心的绿蛇和开头的钢琴缩谱](docs/covers/04-vinyl.jpg)](https://github.com/SomeVincentZyuMaths/jvke-heartbreak-feels-like-pv/releases/download/v2.0/04-vinyl.jpg) | [![白花和绿蛇之间的绿色韵脚，下方是钢琴与混音频谱](docs/covers/02-snake.jpg)](https://github.com/SomeVincentZyuMaths/jvke-heartbreak-feels-like-pv/releases/download/v2.0/02-snake.jpg) |
| **绯红花枝** | **撕开的心** |
| [![绯红画布上的英文歌名与绿蛇](docs/covers/01-vermilion.jpg)](https://github.com/SomeVincentZyuMaths/jvke-heartbreak-feels-like-pv/releases/download/v2.0/01-vermilion.jpg) | [![米色纸上的破碎花心](docs/covers/03-torn-heart.jpg)](https://github.com/SomeVincentZyuMaths/jvke-heartbreak-feels-like-pv/releases/download/v2.0/03-torn-heart.jpg) |

点击预览可下载 1920 × 1080 的 JPG 原图。黑胶唱片取自尾奏 **02:32.00**，副歌画面取自 **00:58.90**。

## B 站投稿简介

```text
JVKE《this is what heartbreak feels like》｜绯红编曲谱

把封面里的绿蛇藏进了韵脚。00:24 蛇头抬起，和英文 snake、中文的“蛇”一起发光。

听听开头钢琴声之间的鸟鸣。01:14 四次喘息推开四道光环。02:09 伴奏骤停，独留一声 snake，接着八次重击从中央向两侧展开。

原唱 JVKE
词曲 ZVC / JVKE / Aidan Penn Peterson
中文译词 开学恨苦
钢琴谱 PianoBlox Sheets · Hard（1,049 个音符），其余声部来自录音分轨分析。
https://pianoblox.com/generated/songs/this-is-what-heartbreak-feels-like/hard.json

GitHub
https://github.com/SomeVincentZyuMaths/jvke-heartbreak-feels-like-pv

音乐、歌词、译词、封面与谱面版权归各自权利人所有。
```

## V2.0 里能看见的编曲细节

听到 **02:08.76** 时，留意判定线下方的两行。伴奏骤停，频谱迅速变暗，绿色的立体声轨收窄。接下来的一声 *snake* 独自亮起。到 **02:09.84**，连续八次重击把红绿两侧的波形从中央推开。

| 时间 | 录音与画面 |
| --- | --- |
| 00:00–00:07、02:31 左右 | 鸟鸣夹在钢琴声之间，细窄的高频纹理从判定线经过。片头四个单音各在唱片外沿激起一圈光，尾奏回到同一张唱片。 |
| 00:24–00:29 | 伴奏层层加厚，鼓组连击两下后让出人声。画面两侧的频谱弧线随之收短。 |
| 00:41.7、02:13.4 | 接近 F5（约 700 Hz）的高音逐渐增强。对照两次“高音渐强”标记，可以听见全奏进入前的变化。 |
| 01:13.68–01:14.55 | *I can’t breathe* 的尾音里能听见四次短促的喘息。四道细线与歌词背后的光环使用同一组时间点。 |

### 怎么读新增的两行

**听觉细节**把混音的短时频谱铺在判定线两侧，越高的位置对应越高的频率，越亮代表该频段越强。鸟鸣、双击、叠声等 36 处文字标记来自逐段试听。脚本在四个喘息区间里分别以 10 毫秒为单位寻找气声峰值，并为片头、喘息和尾奏的微弱声音提高显示增益。[时间标记与频谱计算](src/v2.0/listening.py) · [呼吸光环和唱片](src/v2.0/night.glsl)

**立体声 L−R**显示左右声道差值的一半在短时间内的起伏。居中的声音在相减后抵消，两侧不同的声音会让绿线变宽。叠唱、混响、乐器声像都可能影响这条线，单凭它无法判断和声人数。画面两侧的弧线各自读取对应声道的 96 个频带，谱面上方的整曲波形则把左、右声道的能量分别画在中线上下。[谱面与声道绘制](src/v2.0/details.glsl)

**其余伴奏**在原有谐波纹理上加了两条线。金线跟踪较高音区的突出频率，绿线跟踪较低音区。它们来自分离出的伴奏，可能跟到乐器的泛音。上下两行钢琴仍对应下文的公开钢琴谱。[高低音区峰值跟踪](src/analysis/analyze.py) · [画面布局](src/v2.0/render.py)

## V1.2 的绿蛇与钢琴

**00:24.06**，第一句 *Guess my lover was a snake* 唱到最后一个词时，蛇头抬到最高处，舌尖探出，盘在树干上的那一圈仍扣着树皮。按 110 BPM 算，每 8 拍约 4.36 秒。前 4 拍抬头，后 4 拍沿原路回落，两个转折点的速度自然降到零。左边的花枝轻轻摆动。[绿蛇局部 GIF](https://github.com/SomeVincentZyuMaths/jvke-heartbreak-feels-like-pv/releases/download/v1.2/snake-loop.gif)

V1.1 整幅画上从 (412, 550) 开始的 512 × 512 区域是这段动画的底稿。先用 GPT Image 补画蛇身挡住的树枝和红色油彩，把返回的 1254 × 1254 静态图保存到 `cover/v1.2/clean-branch.png`。再从原画提取绿蛇，按蛇头、颈部和蛇腹分别控制位移。成片以 60 fps 逐帧计算，独立的 GIF 用同一套动画导出，含 109 帧。[补画提示词](prompt/image/04-clean-branch.txt) · [提取蒙版与节拍](src/v1.2/motion.py) · [背景动画](src/v1.2/garden.glsl) · [动图导出](src/v1.2/loop.py)

**00:25 左右**，鼓组进入时可以观察上下两行钢琴。人声向上展开，贝斯和鼓组在钢琴下方分配空间，钢琴两行的高度和位置固定。音条直接画到最终画面，和网格、谱面歌词一起每帧向左移动 3 像素。音条边缘用三次采样平滑，琴键和判定线在松键后用 0.13 秒淡出。[声部布局](src/v1.2/painting.py) · [音符与判定线](src/v1.2/events.glsl)

## V1.1 的两幅画

下图取自两版成片 **00:24.05** 的左上角，每侧都是原尺寸的 454 × 320 像素。左边是 V1，右边是 V1.1。

![同一时刻的花瓣、花蕊和油彩笔触对比，左为原封面取景，右为单独重绘的花枝](docs/preview/petals.png)

V1 取景时放大了封面上方的一小簇白花。V1.1 用 GPT Image 2 分两次重绘，右边取整幅画里的蛇，左边单独用花枝特写。两侧各自缓慢移动，画面中间压暗，让浅色歌词留在深红底上。唱到 *snake* 时，着色器依据绿色与红、蓝通道的差值提取蛇身，随单词的时间包络点亮鳞片。[背景着色器](src/v1.1/night.glsl) · [歌词与画面时钟](src/v1/cinema.py)

| 编辑参考图 | 提示词原文 | 本地输出 |
| --- | --- | --- |
| 3000 × 3000 单曲封面 | [整幅画](prompt/image/01-restored.txt) | `cover/v1.1/restored.png` |
| 同一封面从左上角坐标 (690, 0) 裁出的 1380 × 1380 区域 | [花枝特写](prompt/image/02-branch.txt) | `cover/v1.1/branch.png` |

两次图片编辑均使用 `gpt-image-2` 和 `quality=high`，接口实际返回两张 1254 × 1254 的 PNG。花瓣和笔触由模型依照参考图补绘，每次生成的细节会有差异。

## 跟着画面听

- **00:07.49** 第一行人声进入。上方双语歌词提前 0.25 秒渐显，谱面上的英文词提前约 0.48 秒从判定线右侧出现。英文逐词亮起，中文按照对应短语同步变色。[入场动画](src/v1/instruments.py) · [韵脚选择](src/v1/typography.py)
- **00:24、00:59、02:27** 可以同时看英文 *snake*、中文“蛇”和右上角的蛇身。其他重点韵脚也会从绯红切到绿色。[高亮和眩光](src/v1/reflow.glsl)
- **00:25 左右** 鼓组切入。四盏灯沿 110 BPM 的四拍循环亮起，谱面会给正在演奏的声部让出空间。底部 192 个频带覆盖 20 Hz 到 20 kHz。[音轨折叠](src/v1/arrangement.py) · [频谱](src/v1/spectrum.py)

### 钢琴谱和分轨从哪里来

钢琴高低音区与右下角键盘使用 PianoBlox Sheets 公开的 Hard 版钢琴改编谱，共 1,049 个音符。谱面标注来源为 `user-provided`，原 MIDI 文件名为 `candidate-1-hard.mid`，文件中没有列出个人编谱者。[谱面页面](https://pianoblox.com/sheets/this-is-what-heartbreak-feels-like) · [逐音文件 hard.json](https://pianoblox.com/generated/songs/this-is-what-heartbreak-feels-like/hard.json)

分析脚本遍历 `playbackTimeline.events` 中每个事件的 `keyTimings`。谱面用 `summary.bpm` 的 120 作为时间换算基准。把谱面与录音的音高分布对齐后，整条钢琴轨前移 5.02 秒。节拍灯采用录音的 110 BPM。[谱面解析及对齐](src/analysis/analyze.py) · [判定线与音条](src/v1.2/events.glsl)

| 逐音数据 | 画面中的对应关系 |
| --- | --- |
| `startBeat + delayBeats` | 换算成秒并减去 5.02，决定音头到达判定线的时刻 |
| `durationBeats` | 延音长度及琴键亮起的时长 |
| `midi` | 音高、琴键与音区，60 及以上进入高音区 |
| `velocity` | 音符力度，影响音条和发光强度 |

用 HTDemucs 将录音拆成人声、贝斯、鼓和其余伴奏。人声与贝斯显示估计音高，鼓轨根据不同频段的瞬态标记底鼓、军鼓和镲，其余伴奏显示谐波纹理。成片音频使用原混音。[分轨脚本](src/analysis/separate.py)

## B 站双语字幕

两份 UTF-8 SRT 共用 63 句时间轴，从 00:07.490 到 02:27.780。英文共 305 个词。字幕按实际演唱区间导出，片头、句间休止与末尾出处页留空。网易云逐词 YRC 提供英文时间，双语 LRC 和中文短语映射决定译文高亮。[中文](subtitles/heartbreak.zh-CN.srt) · [英文](subtitles/heartbreak.en.srt) · [校时](src/analysis/timing.py) · [导出](src/v1/export_subtitles.py)

## 本地重渲染

Windows 环境需要 uv、FFmpeg、FFprobe、OpenGL 3.3、Georgia 和 Noto Serif SC。Git 保存源代码、提示词、字幕和预览图。复现时请准备对应的素材版本。

- 录音放在 `music/heartbreak.mp3`，封面放在 `cover/heartbreak.jpg`，两张重绘图按上表存放，补绘的无蛇底图放在 `cover/v1.2/clean-branch.png`。
- 在 `lyric/` 下放入 `heartbreak.en.lrc`、`heartbreak.zh.lrc` 和 `heartbreak.yrc`。
- 在 `score/` 下放入 `hard.json`。分析脚本也可按上面的链接下载并校验该版本的 SHA-256。

在项目根目录运行以下命令。前三步生成歌词时序、临时分轨和 `score/arrangement.npz`，已有匹配的分析结果时可从导出字幕开始。

```powershell
$work = Join-Path 'D:/temp/codex' (Get-Item .).Name
New-Item -ItemType Directory -Path score -Force
uv run --python 3.12 src/analysis/timing.py
uv run --python 3.13 src/analysis/separate.py "$work/stems"
uv run --python 3.12 src/analysis/analyze.py $work
uv run --python 3.12 src/v1/export_subtitles.py
$env:OPENBLAS_NUM_THREADS = '1'
uv run --python 3.12 src/v2.0/render.py
uv run --python 3.12 src/v2.0/covers.py
```

V2.0 直接从原曲计算新增频谱和声道差。若只想检查画面，可以运行 `uv run --python 3.12 src/v2.0/render.py --stills 3.2 74.25 129.41 130.97`，静帧写入 `$work/v2.0/`。

成片以 1920 × 1080、60 fps 输出到 `output/v2.0/`，末尾留 4 秒展示出处。渲染完成后会在 Windows 资源管理器中选中视频。若直接使用 Release 中的 MP4 制作封面，先保存为 `output/v2.0/JVKE - this is what heartbreak feels like (V2.0 1080p60).mp4`。封面原图写入 `output/v2.0/covers/`，缩略图写入 `docs/covers/`。[V2.0 渲染入口](src/v2.0/render.py) · [封面脚本](src/v2.0/covers.py)

独立动图可用 `uv run --python 3.12 src/v1.2/loop.py` 生成，写入 `cover/v1.2/snake-loop.gif`。[V1.2 成片与动图](https://github.com/SomeVincentZyuMaths/jvke-heartbreak-feels-like-pv/releases/tag/v1.2) · [V1.2 渲染入口](src/v1.2/render.py) · [V1.1 渲染入口](src/v1.1/render.py) · [V1 渲染入口](src/v1/render.py)

## 原曲与署名

JVKE 演唱，词曲 ZVC / JVKE / Aidan Penn Peterson，中文译词为开学恨苦。原曲、录音、歌词、译词、封面美术和钢琴改编谱的版权归各自原作者或权利人所有。[网易云音乐](https://music.163.com/song?id=1936117399) · [Apple Music](https://music.apple.com/us/song/1613552734) · [PianoBlox Sheets](https://pianoblox.com/sheets/this-is-what-heartbreak-feels-like)
