#!/usr/bin/env bash
# Offline repository checks. FFmpeg + ffprobe enable media fixtures.
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
SK=plugins/pro-motion/skills
python3 "$SK/pro-motion/scripts/doctor.py"
python3 - <<'PY'
import json
from pathlib import Path
for path in Path("plugins/pro-motion").rglob("*.py"):
    if "node_modules" not in path.parts:
        compile(path.read_bytes(), str(path), "exec")
for path in [Path(".agents/plugins/marketplace.json"), Path(".claude-plugin/marketplace.json"),
             *Path("plugins/pro-motion").glob("*/plugin.json"),Path("plugins/pro-motion/hooks/hooks.json")]:
    json.loads(path.read_text(encoding="utf8"))
PY
for file in "$SK"/pro-motion/scripts/*.sh "$SK"/pro-motion-3d/scripts/*.sh; do bash -n "$file"; done
for file in "$SK"/pro-motion/scripts/*.js "$SK"/pro-motion/scripts/*.cjs "$SK"/pro-motion-web/assets/motion-lab/*js; do node --check "$file"; done
python3 "$SK/pro-motion/scripts/test_continuity.py"
python3 tests/test_studio.py -v
node "$SK/pro-motion-web/assets/motion-lab/test.cjs"
if [ "${BROWSER_TESTS:-0}" = "1" ]; then
  node "$SK/pro-motion-web/assets/motion-lab/browser.cjs"
  node "$SK/pro-motion/scripts/seek-check.cjs" "$SK/pro-motion-p5/assets/tide.html" --loop
  node "$SK/pro-motion/scripts/seek-check.cjs" "$SK/pro-motion/assets/template/film.html"
fi
