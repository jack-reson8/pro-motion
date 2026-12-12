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
import shlex

HOME = pathlib.Path.home()
BUNDLE = pathlib.Path(__file__).resolve().parent.parent / "skills"


def bundled(path):
    return BUNDLE / path if BUNDLE.is_dir() else HOME / ".claude/skills" / path


SCRIPTS = {
    "web": bundled("pro-motion-web/scripts/web_gate.py"),
    "film": bundled("pro-motion/scripts/film_gate.py"),
    "aigc": bundled("pro-motion-aigc/scripts/ai_film_gate.py"),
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
        if script in (SCRIPTS["web"], SCRIPTS["film"], SCRIPTS["aigc"]):
            return False, f"missing gate: {script}. Install all five skills and their shared core."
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
        return False, f"gate error ({e})"


def check_critic_review(root, route):
    files = {"web": "site", "ad": "ad", "launch": "launch", "film": "film",
             "aigc": "ai-film", "p5": "p5", "3d": "3d"}
    paths = [root / "docs" / files[route] / "critic-review.md"]
    if route != "web":
        paths.append(root / "docs/critic-review.md")
    path = next((p for p in paths if p.is_file()), None)
    if not path:
        return False, f"Missing {route} review: {paths[0]}"
    text = path.read_text(encoding="utf-8", errors="replace")
    verdicts = re.findall(r"(?im)^[ \t]*VERDICT[ \t]*:[ \t]*(PASS|FAIL)[ \t]*$", text)
    if not verdicts or verdicts[-1].upper() != "PASS":
        return False, f"{path}: latest standalone VERDICT must be PASS after review."
    return True, ""


def research_commit(command, cwd):
    """Only a plain git commit whose entire staged change is research material."""
    try:
        words = shlex.split(command)
    except ValueError:
        return False
    if words[:2] != ["git", "commit"] or any(c in command for c in ";&|\n"):
        return False
    if words[2:] and not (len(words) == 4 and words[2] in ("-m", "--message")):
        return False
    result = subprocess.run(["git", "diff", "--cached", "--no-renames", "--name-only", "-z"],
                            cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    paths = result.stdout.strip(b"\0").split(b"\0")
    return result.returncode == 0 and all(
        p.startswith((b"docs/", b"refs/", b"stills/")) and
        p.lower().endswith((b".md", b".txt", b".json", b".png", b".jpg", b".webp"))
        for p in paths)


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
    render = False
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
        is_ship = bool(SHIP_RE.search(cmd))
        render = bool(re.search(r"render-fast\.js\s+[^;&|]*\.mp4\b", cmd)) and "--stills" not in cmd
        if not is_ship and not render:
            sys.exit(0)
        if is_ship and research_commit(cmd, cwd):
            sys.exit(0)
        target_path = cwd
    else:
        sys.exit(0)

    root = find_project_root(target_path)

    # Detect which skill workflow governs this project via marker folders/files
    has_web = (root / "docs/site").is_dir()
    has_ad = (root / "docs/ad").is_dir() or (root / "docs/ads").is_dir()
    has_launch = (root / "docs/launch").is_dir() or (root / "docs/ledger.md").is_file()
    has_film = (root / "docs/film").is_dir() or any((root / p).is_file() for p in
        ("shot-map.md", "shotmap.md", "docs/shotmap.md"))
    has_p5 = (root / "docs/scene.md").is_file() or (root / "docs/p5").is_dir()
    has_3d = (root / "docs/3d").is_dir()
    has_aigc = (root / "docs/ai-film").is_dir() or (root / "docs/aigc").is_dir() or (root / "prompts/shots.json").is_file()

    if not any((has_web, has_ad, has_launch, has_film, has_aigc, has_p5, has_3d)):
        sys.exit(0)  # Not a governed craft project; do not interfere

    # 1. Enforce Independent Critic Review on every ship / deploy / commit
    if is_ship:
        for route, active in (("web", has_web), ("ad", has_ad), ("launch", has_launch),
                              ("film", has_film), ("aigc", has_aigc), ("p5", has_p5), ("3d", has_3d)):
            if active:
                ok, msg = check_critic_review(root, route)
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

    if has_aigc and is_ship:
        ok, out = run_gate(SCRIPTS["aigc"], [str(root), "--stage", "ship"], root)
        if not ok:
            block(f"pro-motion-aigc gate failed (`ai_film_gate.py`):\n{out}")
    if has_film and not (has_p5 or has_3d or has_aigc) and (is_ship or render):
        ok, out = run_gate(SCRIPTS["film"], [str(root)], root)
        if not ok:
            block(f"pro-motion film gate failed (`film_gate.py`):\n{out}")

    sys.exit(0)


if __name__ == "__main__":
    main()
