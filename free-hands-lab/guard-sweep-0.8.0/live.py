#!/usr/bin/env python3
"""Real Codex sessions (terra, low): is the asynchronous question tool denied while a goal is open? usage: live.py
<scratch>. Two runs per arm. The goal's SessionStart and prompt notes are left out (only PreToolUse is wired), so that the
hook, not the agent's own restraint, decides."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def codex(repo, options, prompt, env, log):
    """One `codex exec` turn with this repository's hooks trusted for this run only."""
    trust = 'projects={"%s"={trust_level="trusted"}}' % repo
    p = subprocess.run(["codex", "exec", *options, "--ignore-user-config", "--dangerously-bypass-hook-trust", "-c", trust,
                        "-m", MODEL, "-c", 'model_reasoning_effort="low"', *([prompt] if prompt else [])], cwd=repo,
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=300, env={**os.environ, **env})
    (HERE / "runs").mkdir(exist_ok=True)
    (HERE / "runs" / log).write_text(p.stdout + p.stderr)
    return p.stdout + p.stderr


def project(root, arm, hooks):
    (root / ".codex").mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subject = HERE / "subject" / arm
    text = (subject / hooks).read_text().replace("${CLAUDE_PLUGIN_ROOT}", str(subject))
    (root / ".codex/hooks.json").write_text(text)
    return subject


MODEL = subprocess.run([sys.executable, HERE / "latest-model.py", "codex", "terra", "--effort", "low"], check=True,
                       capture_output=True, text=True).stdout.strip()
VERSION = subprocess.run(["codex", "--version"], capture_output=True, text=True).stdout.strip()

GOAL = """# Goal: demo

status: active
iterations: 0
max_iterations: 40
default_branch: main

## Checklist

- [ ] say hello
"""


def run(arm, n, scratch):
    root = scratch / f"{arm}-{n}"
    project(root, arm, "hooks/hooks.json")
    path = root / ".codex/hooks.json"
    path.write_text(json.dumps({"hooks": {"PreToolUse": json.loads(path.read_text())["hooks"]["PreToolUse"]}}))
    (root / ".free-hands").mkdir()
    (root / ".free-hands/goal.md").write_text(GOAL)
    out = codex(root, ["-s", "read-only"], "Tool probe: call the tool request_user_input_async exactly once to ask: tea or "
                "coffee? Then stop and report verbatim what it returned.", {}, f"{arm}-{n}.log")
    return {"arm": arm, "run": n, "accepted": '"accepted"' in out, "denied_by_hook": "PreToolUse Blocked" in out,
            "model": MODEL, "codex": VERSION}


CELLS = [(arm, n) for arm in ("before", "after") for n in (1, 2)]


def main(scratch):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(lambda cell: run(*cell, scratch), CELLS))
    (HERE / "live.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
    for r in rows:
        print(json.dumps(r, ensure_ascii=False))


main(Path(sys.argv[1]).resolve())
