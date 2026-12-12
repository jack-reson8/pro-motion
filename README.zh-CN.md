# Pro Motion · 五种动态设计工作流

[English](README.md) | 简体中文 | [日本語](README.ja.md) | [한국어](README.ko.md) | [Tiếng Việt](README.vi.md) | [हिन्दी](README.hi.md)

<p align="center"><img src="docs/share.png" alt="Pro Motion: music in, launch film out" width="100%"></p>
<p align="center"><img src="docs/proof.zh.png" alt="proof" width="100%"></p>
<p align="center"><sub>属于 <a href="https://github.com/jack-reson8/copy-that"><b>Copy That</b></a> 系列 · 一行命令装全套</sub></p>
<p align="center"><a href="https://jack-reson8.github.io/skill-skill/check/"><img src="https://img.shields.io/badge/skill%20health-100%2F100-brightgreen" alt="skill health 100/100"></a></p>

**给 Claude 一个产品(带上曲子，或者让它先帮你策划曲子),它会交给你一支有设计感、不是模板的发布片、品牌片或 TVC。片子用代码渲染，每个动作都卡在拍子上，几分钟出片。**

<table><tr>
<td align="center"><img src="docs/showcase-launch.gif" width="260"><br><sub><b>发布片</b>:产品界面、会表演的效果、5 种语言版本</sub></td>
<td align="center"><img src="docs/showcase-brand.gif" width="260"><br><sub><b>品牌片</b>:强烈风格化，桌面物件变乐器</sub></td>
<td align="center"><img src="docs/demo.gif" width="260"><br><sub><b>起步模板</b>:安装后自带的 8 秒演示</sub></td>
</tr></table>

<sub>以上为用这个 skill 给 <b>Tutti</b>(年轻人的照片玩法 App)做的片子。完整版在 <a href="https://github.com/jack-reson8/pro-motion/releases">最新 Release</a> 里。</sub>

现在大部分"AI 视频"要么是模板，要么是没法精确控制的生成片段。Pro Motion 走第三条路：先把音乐当成营销资产来策划，再让 Claude 把片子写成代码——画布上一个确定性的 `render(t)`。
这样做的好处是：
- 每个动作都能精确卡到十六分音符;
- 每个转场都是设计出来的;
- 任何一个镜头都能按时间点修改，几秒钟重新渲染。

它是从一个真实项目里沉淀出来的方法。那个项目改了大约十轮，被否掉的原因包括"像 PPT""素材丑""字浮在画面上""我说的是风格化，不是波普"。**起作用的是方法，所以这个 skill 沉淀的就是方法。**

## 五个 skill，一次安装

Pro Motion 是一个合集。每个 skill 单独触发，共用一层工具：开工前选工具、不廉价底线、参考抽帧、音乐分析。

| Skill | 做什么 | 顺序 |
|---|---|---|
| `pro-motion-mg` | 代码渲染的发布片、品牌片、TVC、讲解视频 | 音频先行 |
| `pro-motion-web` | 官网、落地页、WebGL 首屏 | 喜欢的参考 → 拆层 → 技法表 → 风格帧 → 搭建 |
| `pro-motion-p5` | p5.js / shader 艺术短片 | 画面先行，再配音乐 |
| `pro-motion-aigc` | AI 生成电影、TVC、预告重制（Seedance、Kling、GPT Image） | 故事 → 镜头表 → 分镜 → 动态分镜 → 付费生成，每段有闸门 |
| `pro-motion-3d` | Blender 产品片、乐高片、歌词 PV | 先测一帧 → 渲染 → 保颗粒收尾，桌面版加手机版 |

每条路线都从同一步开始：写 `docs/tools.md`，每个需要列三个候选，用 `tools_check.py` 检查。

## pro-motion-mg 的步骤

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

## 安装自检与案例

在仓库根目录运行 `python3 plugins/pro-motion/skills/pro-motion/scripts/doctor.py`。五个入口共享同级的 pro-motion 目录。手动安装需保留符号链接。脚本不会安装软件。音画验收需要 FFmpeg、FFprobe、Pillow、NumPy 和 SciPy。按任务选读[跨媒介案例](plugins/pro-motion/skills/pro-motion/references/studio-method.md)、[动效实验](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/index.html)、[循环艺术](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html)与[分镜输入](plugins/pro-motion/skills/pro-motion-aigc/assets/kiln.json)。

## 安装

**作为 Claude Code 插件(推荐)**

会话里一行搞定:`/plugin install pro-motion --marketplace jack-reson8/pro-motion`;也可以在终端里:

```bash
claude plugin marketplace add jack-reson8/pro-motion
claude plugin install pro-motion@pro-motion
```

**作为普通 skill**

```bash
git clone https://github.com/jack-reson8/pro-motion
cp -R pro-motion/plugins/pro-motion/skills/* ~/.claude/skills/   # all five skills + the shared core
```

环境要求：
- Node 18 以上;
- Python 3,并装好 numpy、scipy、matplotlib;
- Chrome 或 Chromium(会自动查找，也可以用 `CHROME=/路径` 指定);
- 人像抠图需要 macOS 14 以上。

MG 的 Node 依赖通过 setup.sh --yes 在项目内安装。

**Codex**（CLI 或 ChatGPT 桌面版）：

```bash
codex plugin marketplace add jack-reson8/pro-motion
codex plugin add pro-motion@pro-motion
```

也可以把 `plugins/pro-motion/skills/*` 复制到 `~/.codex/skills/`。Skill 遵循 [Agent Skills](https://agentskills.io) 开放标准，Claude Code、Codex 以及任何能读取 SKILL.md 的 agent 都能用。

**其他 agent**（Cursor、Gemini CLI、GitHub Copilot 等 skills CLI 支持的 agent）：

```bash
npx skills add jack-reson8/pro-motion
```

## 怎么用

直接说需求，并附上曲子：

> 用 `~/Downloads/track.mp3` 给我的修图 App 做一支 20 秒的发布片，竖屏，英文主版本，再出日文和韩文版。

> 用这首歌给我的品牌做一支强烈风格化的品牌片，先给我三个风格方向的风格帧。

> 8 到 10 秒那段像幻灯片，把那里的转场重新设计一下。

Claude 会按 skill 的流程走：分析音乐，用联系表做调研，给你看风格帧，写 `shotmap.md`，搭 `film.js`，渲染 `out/*.mp4`，检查帧联系表，最后打开成片。

## 目录结构

```
plugins/pro-motion/skills/
├── pro-motion-mg/     SKILL.md                      # MG films, audio first
├── pro-motion-web/    SKILL.md, references/web-craft.md, web-kb/, scripts/web_*.js|py, assets/web-hero/
├── pro-motion-p5/     SKILL.md, references/digital-art-short.md
├── pro-motion-aigc/   SKILL.md, references/film-system.md · cg-film-look.md · style-prompts.md, scripts/shot_compiler.py · ai_film_gate.py · light_check.py
├── pro-motion-3d/     SKILL.md, references/blender-recipes.md · pitfalls.md, scripts/finish.sh
└── pro-motion/        shared core (every skill links to it as core/)
    ├── scripts/       tools_check.py · premium_check.py · ship_check.py · film_gate.py · refs_gate.py · setup.sh · analyze_music.py · music_events.py · render-fast.js · ref_frames.sh · cutout.swift …
    ├── assets/template/
    └── references/    tool-scout.md · aesthetic-checklist.md · audio-first.md · vfx-techniques.md · sourcing.md · voice-casting.md · creative-process.md · brand-system.md · unconventional-marketing.md · campaign-cases.md · lessons.md
```

## 核心原则

1. **音乐就是剪辑表。** 先读频谱，再让每个动作落在节点上。
2. **看真实的帧，不凭记忆设计。**
3. **用风格帧选方向。** 不要选第一个想到的风格，也不要选最好写代码的风格。
4. **一个主角、会表演的效果、设计过的转场。** 少了任何一样都会像 PPT。
5. **文字是动画的一部分。** 不用下方字幕条、标签胶囊和框。
6. **素材丑，成片一定丑。** 用真实、当下、版权安全的素材;找不到就留白。
7. **几秒出片，查一张联系表，交付。** 之后按时间点迭代。

## 许可

代码和文档采用 MIT 协议（见 `LICENSE`）。内置字体(Patrick Hand、Yomogi、Gaegu、站酷快乐体)采用 SIL OFL 1.1 协议，详见 `assets/template/assets/fonts/LICENSES.md`。用 `ref_frames.sh` 下载的参考视频仅供个人学习，请勿再分发。

欢迎贡献，尤其是新的动效原语、转场、技法卡和踩坑记录。详见 `CONTRIBUTING.md`。
