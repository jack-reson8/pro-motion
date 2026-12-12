# Pro Motion · Motion graphics, interactive web, generative art, AI film and Blender

English | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Tiếng Việt](README.vi.md) | [हिन्दी](README.hi.md)

<p align="center"><img src="docs/share.png" alt="Pro Motion: music in, launch film out" width="100%"></p>
<p align="center"><img src="docs/proof.png" alt="Frames from the film made with Pro Motion" width="100%"></p>
<p align="center"><sub>Part of <a href="https://github.com/jack-reson8/copy-that"><b>Copy That</b></a> · install the whole set in one line</sub></p>
<p align="center"><a href="https://jack-reson8.github.io/skill-skill/check/"><img src="https://img.shields.io/badge/skill%20health-100%2F100-brightgreen" alt="skill health 100/100"></a></p>

**Give Claude a product (and a track, or let it plan one). Get a launch film, brand film or TVC that is designed, not templated — rendered in code, cut to the beat, in minutes.**

<table><tr>
<td align="center"><img src="docs/showcase-launch.gif" width="260"><br><sub><b>Launch film</b> · product UI, effects that perform, 5 language cuts</sub></td>
<td align="center"><img src="docs/showcase-brand.gif" width="260"><br><sub><b>Brand film</b> · stylized animation, objects as instruments</sub></td>
<td align="center"><img src="docs/demo.gif" width="260"><br><sub><b>Starter template</b> · 8 s demo you get on install</sub></td>
</tr></table>

<sub>Films made with this skill for <b>Tutti</b>, a photo-play app. Full-length versions are attached to the <a href="https://github.com/jack-reson8/pro-motion/releases">latest release</a>.</sub>

Most "AI video" today is either a template (3D phone + App Store badge) or a generated clip you can't direct. Pro Motion takes a third path: **the music is planned as a marketing asset first, then Claude writes the film as code** — a deterministic `render(t)` on a canvas — so every hit lands on the music to the 16th note, every transition is designed, and any shot can be changed by timestamp and re-rendered in seconds.

It is the method distilled from a real project that went through ~10 rounds of "this looks like a PowerPoint", "the material is ugly", "the text floats on top", "I said stylized, not pop art" — until the cuts were accepted. **The method made the difference, so the method is what this skill encodes.**

## Five skills, one install

Pro Motion is a collection. Each skill triggers on its own; they share one core of tools (tool scouting, the never-cheap floor, reference contact sheets, music analysis).

| Skill | Makes | Order |
|---|---|---|
| `pro-motion-mg` | launch, brand and TVC films, explainers, rendered in code | audio first |
| `pro-motion-web` | official sites, landing pages, WebGL heroes | liked reference → layer dump → technique sheet → style frame → build |
| `pro-motion-p5` | p5.js / shader art shorts | picture first, music fitted after |
| `pro-motion-aigc` | AI generated films, TVCs, trailer remakes (Seedance, Kling, GPT Image) | story → shot list → board → animatic → paid generation, with stage gates |
| `pro-motion-3d` | Blender / Cycles product films, LEGO films, lyric PVs | one-frame speed test → render → grain-safe finish, desktop + phone |

Every route starts the same way: a `docs/tools.md` with three candidates per need, checked by `tools_check.py`.

## pro-motion-mg, step by step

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

## Check the installation and try a study

From the repository root run `python3 plugins/pro-motion/skills/pro-motion/scripts/doctor.py`. Keep the five skill folders beside their shared core and preserve symlinks on manual installs. Checks are read-only. Media QA uses FFmpeg, FFprobe, Pillow, NumPy and SciPy. Explore [one brief across five media](plugins/pro-motion/skills/pro-motion/references/studio-method.md), the [scroll lab](plugins/pro-motion/skills/pro-motion-web/assets/motion-lab/index.html), [Tidal eye](plugins/pro-motion/skills/pro-motion-p5/assets/tide.html) or [Kiln](plugins/pro-motion/skills/pro-motion-aigc/assets/kiln.json). Open the downloaded HTML examples locally.

## Install

**As a Claude Code plugin (recommended)**

In a session: `/plugin install pro-motion --marketplace jack-reson8/pro-motion` — or from the shell:

```bash
claude plugin marketplace add jack-reson8/pro-motion
claude plugin install pro-motion@pro-motion
```

**As a plain skill**

```bash
git clone https://github.com/jack-reson8/pro-motion
cp -R pro-motion/plugins/pro-motion/skills/* ~/.claude/skills/   # all five skills + the shared core
```

Requirements: Node 18+, Python 3 with `numpy scipy matplotlib`, Chrome/Chromium (auto-detected, or `CHROME=/path`). Subject cutouts need macOS 14+. The MG setup script installs project-local Node dependencies with --yes.

**Codex** (CLI or the ChatGPT desktop app):

```bash
codex plugin marketplace add jack-reson8/pro-motion
codex plugin add pro-motion@pro-motion
```

Or copy `plugins/pro-motion/skills/*` into `~/.codex/skills/`. The skill follows the open [Agent Skills](https://agentskills.io) standard, so it works in Claude Code, Codex and any agent that reads SKILL.md.

**Other agents** (Cursor, Gemini CLI, GitHub Copilot and other agents supported by the skills CLI):

```bash
npx skills add jack-reson8/pro-motion
```

## Use it

Just ask, with a track:

> Make a 20-second launch video for my photo app, cut to `~/Downloads/track.mp3`. Vertical, English master plus Japanese and Korean cuts.

> 用这首歌给我的品牌做一支强烈风格化的品牌片，先给我三个风格方向的风格帧。

> The 8–10 s section feels like a slideshow — redesign the transitions there.

Claude follows the skill: analyses the music, researches with contact sheets, shows style frames, writes `shotmap.md`, builds `film.js`, renders `out/*.mp4`, checks a frame sheet, and opens the result.

## What's inside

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

## Principles (the short version)

1. **The music is the edit.** Read the spectrogram; land every move on a mapped event.
2. **Look at real frames, never design from memory.**
3. **Pick a direction from style frames,** not the first association or the easiest thing to code.
4. **One protagonist, effects that perform, transitions that are designed** — or it reads as PowerPoint.
5. **Text is animation.** No lower-thirds, chips, or boxes.
6. **Ugly material makes an ugly film.** Real, current, licence-safe material — or blank space.
7. **Render in seconds, check one contact sheet, deliver.** Iterate by timestamp.

## Licence

Code and docs: MIT (see `LICENSE`). Bundled fonts: SIL Open Font License 1.1 (Patrick Hand, Yomogi, Gaegu, ZCOOL KuaiLe) — see `assets/template/assets/fonts/LICENSES.md`. References you download with `ref_frames.sh` are for private study only; don't redistribute them.

Contributions welcome — new motion primitives, transitions, technique sheets and lessons especially. See `CONTRIBUTING.md`.
