# Pro Motion · 给 Codex 和 Claude Code 的五个创意 Skill

[English](README.md) | 简体中文 | [日本語](README.ja.md) | [한국어](README.ko.md) | [Tiếng Việt](README.vi.md) | [हिन्दी](README.hi.md)

从一个小场景开始。比如拍一只手作陶杯，网页可以让人拖动比较杯口，影片可以让杯沿随着敲击声振动。五条路线共用参考分析、镜头衔接和交付检查工具。

- [`pro-motion-web`](plugins/pro-motion/skills/pro-motion-web/SKILL.md) · 交互网站与滚动叙事
- [`pro-motion-mg`](plugins/pro-motion/skills/pro-motion-mg/SKILL.md) · 音乐驱动的动态图形影片
- [`pro-motion-p5`](plugins/pro-motion/skills/pro-motion-p5/SKILL.md) · 生成艺术与循环短片
- [`pro-motion-aigc`](plugins/pro-motion/skills/pro-motion-aigc/SKILL.md) · AI 影片分镜与镜头规划
- [`pro-motion-3d`](plugins/pro-motion/skills/pro-motion-3d/SKILL.md) · Blender 产品影片

[跨模型接力](plugins/pro-motion/skills/pro-motion/references/handoff.md) · GPT-6.3 Astra / Claude Opus 5.6 / Gemini 4 Krypton

[v1.2.0 · Motion Lab.html + Tidal Eye.html](https://github.com/jack-reson8/pro-motion/releases/tag/v1.2.0)

[![Motion Lab · five interactive studies](docs/Motion-Frames.jpg)](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/)

## 安装

**Codex CLI**

```bash
codex plugin marketplace add jack-reson8/pro-motion
codex plugin add pro-motion@pro-motion
```

**Claude Code**

```bash
claude plugin marketplace add jack-reson8/pro-motion
claude plugin install pro-motion@pro-motion
```

手动安装时，把克隆目录下的五个 Skill 和共享核心一起复制到客户端的 skills 目录，保留符号链接。

## 在本地试用案例

```bash
git clone https://github.com/jack-reson8/pro-motion.git
cd pro-motion
python3 plugins/pro-motion/skills/pro-motion/scripts/doctor.py
```

Python 3.10+ · Node.js 18+ · Chromium · FFmpeg / ffprobe · NumPy / SciPy / Pillow / Matplotlib

[Studio](plugins/pro-motion/skills/pro-motion/references/studio-method.md) · [Motion Lab](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/) · [React Bits + Motion + Drei](plugins/pro-motion/skills/pro-motion-web/references/web-kb/libraries.md) · [Tidal Eye](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html) · [Kiln](plugins/pro-motion/skills/pro-motion-aigc/assets/kiln.json) · [QA](CONTRIBUTING.md)

[![Tidal Eye · loop](docs/Tidal-Eye.jpg)](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html)

> `$pro-motion-web` 保持杯子静止，让一道反光随滚动勾出杯沿。支持键盘比较两只杯子，并为减少动态效果的用户保留静态对照。

## pro-motion-mg · 音乐驱动的动态图形影片

<table><tr>
<td align="center"><img src="docs/showcase-launch.gif" width="260"><br><sub><b>发布片</b>:产品界面、会表演的效果、5 种语言版本</sub></td>
<td align="center"><img src="docs/showcase-brand.gif" width="260"><br><sub><b>品牌片</b>:强烈风格化，桌面物件变乐器</sub></td>
<td align="center"><img src="docs/demo.gif" width="260"><br><sub><b>起步模板</b>:安装后自带的 8 秒演示</sub></td>
</tr></table>

<sub>以上为用这个 skill 给 <b>Tutti</b>(年轻人的照片玩法 App)做的片子。完整版在 <a href="https://github.com/jack-reson8/pro-motion/releases/tag/v1.1.0">v1.1.0</a> 里。</sub>

| 步骤 | Claude 做的事 |
|---|---|
| 1 · 需求 | 定下产品、受众、市场、音乐、画幅、片子类型;缺的信息给出合理默认值，不反复追问 |
| 1b · 营销 + 音频 | 先填 `campaign.md`:从 12 种非常规营销杠杆(媒介「出故障」、邻位广告牌对话、把限制变成梗、荒诞吉祥物、批量点名回复、UGC 军团、假户外 FOOH…)里出 6 个点子，打分选一个;再想清楚传播机制(洞察、冲突、玩法、渠道),再出带听觉 logo 和记忆点的音频方案，写一条精确的 Suno/Udio 提示词，最后用 `audio_post.py` 精修:卡拍音效、结巴、循环、响度 |
| 2 · 音乐 | `analyze_music.py` 算出速度、节拍网格、重音、高低频打点，并画出带网格的频谱图。频谱图就是剪辑表 |
| 3 · 调研 | 找到官方视频，用 yt-dlp 拉 24 帧**联系表**(不用开浏览器),给每个参考写一份**技法卡** |
| 4 · 方向 | 用具体技法组合出**三个明显不同的风格帧**,你选定之后才开始做动画 |
| 5 · 叙事 | 一个**主角**贯穿每个场景，在每场里变形;每个功能在音乐节点上自己"表演";每个转场都有设计;文字本身就是动画;结尾长成 logo |
| 6 · 制作 | `motion-lib.js`:缓动和弹簧、挤压拉伸、每秒 12 帧的手绘线抖动、笔写文字、黏液融合、半调网点、条纹、3D 卡片环、贴纸描边、人像抠图(macOS Vision)、多语言切换;另有 40+ 个 AE / Blender / 动画 OP 手法的确定性 canvas 实现：节拍镜头、curl 噪声粒子、粒子聚成 logo、Saber 光剑、甩镜、光圈、墨水晕开、碎裂、穿洞、撕纸、形变、漫画分格、无限缩放、色散故障、抖动像素、ASCII、孔版套印、剪纸、卡通渲染、排线、水彩、狭缝扫描、残影、变速。`fx-demo.html` 每个效果演示 1 秒 |
| 7 · 渲染 | `render-fast.js`:多个无头浏览器标签并行出帧，再一次合成音频。20 秒 60 帧约 30 秒出片;之后抽帧检查画面、检查音频长度 |
| 8 · 迭代 | 反馈按时间点来;审美层面的反馈退回调研和定方向，不在原片上打补丁 |

<p align="center"><img src="docs/spectrogram-example.png" width="720" alt="音乐分析:频谱图、能量包络和节拍网格"></p>

## 怎么用

直接说需求，并附上曲子：

> 用 `~/Downloads/track.mp3` 给我的修图 App 做一支 20 秒的发布片，竖屏，英文主版本，再出日文和韩文版。

> 用这首歌给我的品牌做一支强烈风格化的品牌片，先给我三个风格方向的风格帧。

> 8 到 10 秒那段像幻灯片，把那里的转场重新设计一下。

Claude 会按 skill 的流程走：分析音乐，用联系表做调研，给你看风格帧，写 `shotmap.md`，搭 `film.js`，渲染 `out/*.mp4`，检查帧联系表，最后打开成片。

## 目录结构

```text
plugins/pro-motion/skills/
├── pro-motion-web/   assets/motion-lab/ · references/web-kb/
├── pro-motion-mg/    SKILL.md
├── pro-motion-p5/    assets/tide.html
├── pro-motion-aigc/  assets/kiln.json · scripts/shot_compiler.py
├── pro-motion-3d/    scripts/shot_probe.py
└── pro-motion/       assets/template/ · scripts/ · references/
```

## pro-motion-mg · 核心原则

1. **音乐就是剪辑表。** 先读频谱，再让每个动作落在节点上。
2. **看真实的帧，不凭记忆设计。**
3. **用风格帧选方向。** 不要选第一个想到的风格，也不要选最好写代码的风格。
4. **一个主角、会表演的效果、设计过的转场。** 少了任何一样都会像 PPT。
5. **文字是动画的一部分。** 不用下方字幕条、标签胶囊和框。
6. **素材丑，成片一定丑。** 用真实、当下、版权安全的素材;找不到就留白。
7. **几秒出片，查一张联系表，交付。** 之后按时间点迭代。

## 许可

代码和文档采用 MIT 协议（见 `LICENSE`）。内置字体(Patrick Hand、Yomogi、Gaegu、站酷快乐体)采用 SIL OFL 1.1 协议，详见 [LICENSES.md](plugins/pro-motion/skills/pro-motion/assets/template/assets/fonts/LICENSES.md)。用 `ref_frames.sh` 下载的参考视频仅供个人学习，请勿再分发。

欢迎贡献，尤其是新的动效原语、转场、技法卡和踩坑记录。详见 `CONTRIBUTING.md`。
