#!/usr/bin/env python3
"""Deterministic PreToolUse Hard Gate for pro-motion, pro-launch & advertisement skills.

How it works (Claude Code / compatible Agent PreToolUse protocol):
- Reads JSON payload from stdin: {"tool_name": "...", "tool_input": {...}, "cwd": "..."}
- Exit 0: allow tool execution
- Exit 2: HARD BLOCK tool execution and feed stderr back to the model as mandatory correction

Emergency manual override (user only): set CRAFT_GATE_BYPASS=1 in environment.
"""
import json
import os
import pathlib
import re
import subprocess
import sys

HOME = pathlib.Path.home()
SCRIPTS = {
    "web": HOME / ".claude/skills/pro-motion-web/scripts/web_gate.py",
    "film": HOME / ".claude/skills/pro-motion/scripts/film_gate.py",
    "aigc": HOME / ".claude/skills/pro-motion-aigc/scripts/ai_film_gate.py",
    "ad": HOME / ".claude/skills/advertisement/scripts/ad_gate.py",
    "launch": HOME / ".claude/skills/pro-launch/scripts/phase_gate.py",
}

SHIP_RE = re.compile(
    r"\b(wrangler\s+(?:deploy|pages\s+deploy)|vercel\s+--prod|netlify\s+deploy|git\s+commit)\b",
    re.IGNORECASE,
)
CODE_WRITE_RE = re.compile(
    r"(^|/)(site\d*/|web/|landing/|src/|app/|public/|pages/|components/|ads/|render\.|index\.html|style\.css|app\.js)",
    re.IGNORECASE,
)
DOC_PATH_RE = re.compile(r"(^|/)(docs/|refs/|style-frames/|README|SKILL\.md|hooks/)", re.IGNORECASE)


def find_project_root(start: pathlib.Path) -> pathlib.Path:
    cur = start if start.is_dir() else start.parent
    for _ in range(8):
        if (cur / ".git").exists() or (cur / "docs").is_dir():
            return cur
        if cur.parent == cur:
            break
        cur = cur.parent
    return start if start.is_dir() else start.parent


def block(reason: str) -> None:
    sys.stderr.write(
        "\n[CRAFT GATE HARD BLOCK — PreToolUse]\n"
        f"{reason}\n"
        "You MUST satisfy the gate artifact/review before writing deliverables or deploying.\n"
    )
    sys.exit(2)


def run_gate(script: pathlib.Path, args: list[str], cwd: pathlib.Path) -> tuple[bool, str]:
    if not script.exists():
        return True, ""
    try:
        p = subprocess.run(
            [sys.executable, str(script), *args],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=15,
        )
        out = (p.stdout + "\n" + p.stderr).strip()
        return p.returncode == 0, out
    except Exception as e:
        return True, f"gate skipped ({e})"


def check_critic_review(root: pathlib.Path) -> tuple[bool, str]:
    """Ensure independent Critic subagent review exists and passed before shipping."""
    candidates = [
        root / "docs/critic-review.md",
        root / "docs/site/critic-review.md",
        root / "docs/ad/critic-review.md",
        root / "docs/launch/critic-review.md",
    ]
    found = next((p for p in candidates if p.exists()), None)
    if not found:
        return False, (
            "Missing independent Critic review (`docs/critic-review.md` or `docs/site/critic-review.md`).\n"
            "Dispatch a fresh Critic subagent (with NO builder history — only ref screenshots + our output + checklist) "
            "and write ≥3 concrete gaps + `VERDICT: PASS` before shipping."
        )
    txt = found.read_text(encoding="utf-8", errors="ignore")
    if not re.search(r"VERDICT\s*:\s*PASS\b", txt, re.IGNORECASE):
        return False, f"Independent Critic review in {found.name} does not contain `VERDICT: PASS`. Fix all gaps first."
    return True, ""


def main() -> None:
    if os.environ.get("CRAFT_GATE_BYPASS") == "1":
        sys.exit(0)

    raw = sys.stdin.read().strip()
    if not raw:
        sys.exit(0)
    try:
        event = json.loads(raw)
    except Exception:
        sys.exit(0)

    tool = event.get("tool_name") or event.get("tool") or ""
    inp = event.get("tool_input") or event.get("input") or {}
    cwd = pathlib.Path(event.get("cwd") or os.getcwd()).resolve()

    # Determine action type & target path
    is_write = tool in ("Write", "Edit", "MultiEdit", "write_file", "edit_file")
    is_bash = tool in ("Bash", "run_command")

    target_path = None
    is_ship = False
    if is_write:
        fp = inp.get("file_path") or inp.get("path") or inp.get("Path") or ""
        if not fp or DOC_PATH_RE.search(fp):
            sys.exit(0)  # Always allow writing docs, refs, style-frames, technique sheets
        if not CODE_WRITE_RE.search(fp):
            sys.exit(0)
        target_path = pathlib.Path(fp)
        if not target_path.is_absolute():
            target_path = (cwd / target_path).resolve()
    elif is_bash:
        cmd = inp.get("command") or inp.get("CommandLine") or ""
        if not SHIP_RE.search(cmd):
            sys.exit(0)
        is_ship = True
        target_path = cwd
    else:
        sys.exit(0)

    root = find_project_root(target_path)

    # Detect which skill workflow governs this project via marker folders/files
    has_web = (root / "docs/site").is_dir()
    has_ad = (root / "docs/ad").is_dir() or (root / "docs/ads").is_dir()
    has_launch = (root / "docs/launch").is_dir() or (root / "docs/ledger.md").is_file()
    has_film = (root / "docs/film").is_dir() or (root / "shot-map.md").is_file()
    has_aigc = (root / "docs/aigc").is_dir() or (root / "prompts/shots.json").is_file()

    if not any((has_web, has_ad, has_launch, has_film, has_aigc)):
        sys.exit(0)  # Not a governed craft project; do not interfere

    # 1. Enforce Independent Critic Review on every ship / deploy / commit
    if is_ship:
        ok, msg = check_critic_review(root)
        if not ok:
            block(msg)

    # 2. Enforce Skill-specific Gate Scripts
    if has_web:
        args = [str(root)] + (["--ship"] if is_ship else [])
        ok, out = run_gate(SCRIPTS["web"], args, root)
        if not ok:
            block(f"pro-motion-web gate failed (`web_gate.py`):\n{out}")

    if has_ad:
        args = [str(root)] + (["--ship"] if is_ship else [])
        ok, out = run_gate(SCRIPTS["ad"], args, root)
        if not ok:
            block(f"advertisement gate failed (`ad_gate.py`):\n{out}")

    if has_launch:
        ok, out = run_gate(SCRIPTS["launch"], [str(root)], root)
        if not ok:
            block(f"pro-launch gate failed (`phase_gate.py`):\n{out}")

    if has_aigc:
        ok, out = run_gate(SCRIPTS["aigc"], [str(root)], root)
        if not ok:
            block(f"pro-motion-aigc gate failed (`ai_film_gate.py`):\n{out}")
    elif has_film:
        ok, out = run_gate(SCRIPTS["film"], [str(root)], root)
        if not ok:
            block(f"pro-motion film gate failed (`film_gate.py`):\n{out}")

    sys.exit(0)


if __name__ == "__main__":
    main()
