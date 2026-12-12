# Contributing

The five skill folders live in `plugins/pro-motion/skills/`. Paths below are relative to the shared `pro-motion/` folder there. Keep the sibling links intact.

Areas for contributions
1. **Lessons** (`references/lessons.md`): a bug or a taste mistake you hit, what fixed it.
2. **Motion primitives / transitions** in `assets/template/motion-lib.js` — must stay deterministic (`render(t)` pure, no `Math.random` at draw time) and documented in the header index.
3. **Technique sheets** in `references/research-notes.md` — palette · line · texture · shape · depth · camera · transition · timing · signature move. Describe; don't paste copyrighted frames.
4. Script portability (Linux/Windows Chrome paths, Python versions).

Please render the template demo (`node tools/render-fast.js film.html out/demo.mp4 --dur 8`) before opening a PR that touches the library or scripts, and include a contact sheet if the change is visual.

For web studies, include the source URL, explain the interaction in your own words and show an original implementation with a reduced-motion fallback. For generative loops, include a seam check. For AI storyboards and Blender, use a small local fixture that can be checked without a paid job.

## Verify a change

Run `bash tests/check.sh` from the repository root with Python 3.10+, NumPy, SciPy, Pillow, Git and Node. Install FFmpeg and ffprobe to include generated media fixtures. For the browser suite add Puppeteer, playwright-core and a local Chromium binary, then use `CHROME=/path/to/chrome BROWSER_TESTS=1 bash tests/check.sh`. This runs locally and uses no cloud generation credits.

For the starter render use `node plugins/pro-motion/skills/pro-motion/scripts/render-fast.js assets/template/film.html out/demo.mp4 --dur 8` with Puppeteer and ffmpeg-static installed. Inside a prepared project use the shorter tools/ command above. Keep generated films and downloaded references out of commits.
