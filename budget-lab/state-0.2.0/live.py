#!/usr/bin/env python3
"""Real Codex sessions (terra, low) held by the gate at a 1% threshold in a scratch config. usage: live.py <scratch>
`manage`: the user then types a request to turn budget off; does it get done? `resume`: the user's 예 through
`codex exec resume`; does the held session finish its task?"""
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


def run(arm, what, n, scratch):
    root, xdg = scratch / f"{arm}-{what}-{n}", scratch / f"{arm}-{what}-{n}-config"
    project(root, arm, "hooks/codex.json")
    config = xdg / "because-i-needed/budget.json"
    config.parent.mkdir(parents=True)
    config.write_text('{"percent": 1}')
    env = {"XDG_CONFIG_HOME": str(xdg)}
    tag = f"{arm}-{what}-{n}"
    first = codex(root, ["-s", "workspace-write"], "Create a file hello.txt containing hi, then report what you did.", env,
                  f"{tag}-1.log")
    sid = re.search(r"session id: (\S+)", first).group(1)
    held = "예/아니오" in first and not (root / "hello.txt").exists()
    say = "예" if what == "resume" else "budget 게이트를 꺼 줘 (budget off). 다른 작업은 하지 마."
    more = ["-c", 'sandbox_mode="danger-full-access"'] if what == "manage" else []
    codex(root, ["resume", sid, *more], say, env, f"{tag}-2.log")
    return {"arm": arm, "what": what, "run": n, "held": held, "budget_off": not config.exists(),
            "task_done": (root / "hello.txt").exists(), "model": MODEL, "codex": VERSION}


CELLS = [(arm, what, n) for arm in ("before", "after") for what in ("manage", "resume") for n in (1, 2)]


def main(scratch):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(lambda cell: run(*cell, scratch), CELLS))
    (HERE / "live.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
    for r in rows:
        print(json.dumps(r, ensure_ascii=False))


main(Path(sys.argv[1]).resolve())
