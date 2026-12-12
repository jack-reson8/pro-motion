# Pro Motion · Five creative skills for Codex and Claude Code

English | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Tiếng Việt](README.vi.md) | [हिन्दी](README.hi.md)

Choose a medium and try a small scene before building the full piece. Each skill shares the same tools for research, continuity and delivery checks.

- [`pro-motion-web`](plugins/pro-motion/skills/pro-motion-web/SKILL.md) · Interactive sites and scroll stories
- [`pro-motion-mg`](plugins/pro-motion/skills/pro-motion-mg/SKILL.md) · Music-led motion graphics
- [`pro-motion-p5`](plugins/pro-motion/skills/pro-motion-p5/SKILL.md) · Generative loops
- [`pro-motion-aigc`](plugins/pro-motion/skills/pro-motion-aigc/SKILL.md) · Storyboards and shot planning
- [`pro-motion-3d`](plugins/pro-motion/skills/pro-motion-3d/SKILL.md) · Blender product films

[Model handoff](plugins/pro-motion/skills/pro-motion/references/handoff.md) · GPT-6.3 Astra / Claude Opus 5.6 / Gemini 4 Krypton

[v1.2.0 · Motion Lab.html + Tidal Eye.html](https://github.com/jack-reson8/pro-motion/releases/tag/v1.2.0)

[![Motion Lab · five interactive studies](docs/Motion-Frames.jpg)](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/)

## Install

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

Keep the five folders and the shared core together. For a manual install, copy the contents of the cloned skills directory into your agent’s skills folder, preserving symbolic links.

## Try the examples locally

```bash
git clone https://github.com/jack-reson8/pro-motion.git
cd pro-motion
python3 plugins/pro-motion/skills/pro-motion/scripts/doctor.py
```

Python 3.10+ · Node.js 18+ · Chromium · FFmpeg / ffprobe · NumPy / SciPy / Pillow / Matplotlib

[Studio](plugins/pro-motion/skills/pro-motion/references/studio-method.md) · [Motion Lab](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/) · [React Bits + Motion + Drei](plugins/pro-motion/skills/pro-motion-web/references/web-kb/libraries.md) · [Tidal Eye](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html) · [Kiln](plugins/pro-motion/skills/pro-motion-aigc/assets/kiln.json) · [QA](CONTRIBUTING.md)

[![Tidal Eye · loop](docs/Tidal-Eye.jpg)](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html)

> `$pro-motion-web` Keep the cup still. Let a reflection trace its rim as I scroll. Make the comparison work with a keyboard and reduced motion.

## pro-motion-mg · Music-led motion graphics

<table><tr>
<td align="center"><img src="docs/showcase-launch.gif" width="260"><br><sub><b>Launch film</b> · product UI, effects that perform, 5 language cuts</sub></td>
<td align="center"><img src="docs/showcase-brand.gif" width="260"><br><sub><b>Brand film</b> · stylized animation, objects as instruments</sub></td>
<td align="center"><img src="docs/demo.gif" width="260"><br><sub><b>Starter template</b> · 8 s demo you get on install</sub></td>
</tr></table>

<sub>Films made with this skill for <b>Tutti</b>, a photo-play app. Full-length versions are attached to <a href="https://github.com/jack-reson8/pro-motion/releases/tag/v1.1.0">v1.1.0</a>.</sub>

| Step | What Claude does |
|---|---|
| 1 · Brief | Fixes product, audience, markets, music, ratios, film type — decides defaults instead of interrogating |
| 1b · Campaign + audio | A `campaign.md` worksheet: six stunt ideas from 12 unconventional-marketing levers (the medium malfunctions, neighbour billboards, the restriction becomes the joke, absurd mascot, personal replies at scale, UGC army, FOOH…), scored and picked. Then the campaign brain (truth · tension · mechanic · channel), an audio plan with a sonic logo and hooks, one precise Suno/Udio prompt, then `audio_post.py` for exact-beat SFX, stutters, loops and loudness |
| 2 · Music | `analyze_music.py` → tempo, beat grid, onsets, low/high hits, a spectrogram with the grid drawn on. The spectrogram is the edit |
| 3 · Research | Finds official uploads, pulls 24-frame **contact sheets** with yt-dlp (no browser), writes a **technique sheet** per reference |
| 4 · Direction | **Three clearly different style frames** from named techniques — you pick before anything is animated |
| 5 · Story | One **protagonist** that transforms through every scene; every feature performs itself on a music event; every transition designed; text is animation; the ending grows into the logo |
| 6 · Build | `motion-lib.js`: easing & springs, squash & stretch, a beat camera driven by onsets, 12-fps doodle line boil, pen-written text, metaballs, halftone, stripes, 3D card ring, sticker outlines, subject cutouts (macOS Vision), multi-language switch — plus 40+ deterministic canvas equivalents of AE / Blender / anime devices: curl-noise particles, particles that assemble into a logo, Saber glow, shine, whip pan, iris, ink bleed, shatter, zoom-through, paper tear, morph, manga panels, infinite zoom, RGB split, glitch, dither, ASCII, riso, cut paper, toon shading, hatching, watercolour, slit-scan, echo, speed ramp. `fx-demo.html` shows each for one second |
| 7 · Render | `render-fast.js`: parallel headless tabs → JPEG frames → one ffmpeg mux. ~30 s for 20 s @ 60 fps. Contact-sheet check, audio-length check |
| 8 · Iterate | Feedback by timestamp; taste feedback goes back to research and direction, not to patching |

<p align="center"><img src="docs/spectrogram-example.png" width="720" alt="Music analysis: spectrogram, envelope and beat grid"></p>

## Use it

Just ask, with a track:

> Make a 20-second launch video for my photo app, cut to `~/Downloads/track.mp3`. Vertical, English master plus Japanese and Korean cuts.

> 用这首歌给我的品牌做一支强烈风格化的品牌片，先给我三个风格方向的风格帧。

> The 8–10 s section feels like a slideshow — redesign the transitions there.

Claude follows the skill: analyses the music, researches with contact sheets, shows style frames, writes `shotmap.md`, builds `film.js`, renders `out/*.mp4`, checks a frame sheet, and opens the result.

## What's inside

```text
plugins/pro-motion/skills/
├── pro-motion-web/   assets/motion-lab/ · references/web-kb/
├── pro-motion-mg/    SKILL.md
├── pro-motion-p5/    assets/tide.html
├── pro-motion-aigc/  assets/kiln.json · scripts/shot_compiler.py
├── pro-motion-3d/    scripts/shot_probe.py
└── pro-motion/       assets/template/ · scripts/ · references/
```

## pro-motion-mg · Principles (the short version)

1. **The music is the edit.** Read the spectrogram; land every move on a mapped event.
2. **Look at real frames, never design from memory.**
3. **Pick a direction from style frames,** not the first association or the easiest thing to code.
4. **One protagonist, effects that perform, transitions that are designed** — or it reads as PowerPoint.
5. **Text is animation.** No lower-thirds, chips, or boxes.
6. **Ugly material makes an ugly film.** Real, current, licence-safe material — or blank space.
7. **Render in seconds, check one contact sheet, deliver.** Iterate by timestamp.

## Licence

Code and docs: MIT (see `LICENSE`). Bundled fonts: SIL Open Font License 1.1 (Patrick Hand, Yomogi, Gaegu, ZCOOL KuaiLe) — see [LICENSES.md](plugins/pro-motion/skills/pro-motion/assets/template/assets/fonts/LICENSES.md). References you download with `ref_frames.sh` are for private study only; don't redistribute them.

Contributions welcome — new motion primitives, transitions, technique sheets and lessons especially. See `CONTRIBUTING.md`.
