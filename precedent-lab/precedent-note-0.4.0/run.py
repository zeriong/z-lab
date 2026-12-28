#!/usr/bin/env python3
"""Runner for SPEC.md. Skips a run whose summary.json exists.
usage: run.py <scratch dir> <agent/arm,…> [--tasks P1,…] [--reps 2] [--parallel 5]"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SUBJECT = HERE / "subject"
TASKS = json.loads((HERE / "tasks.json").read_text())
TOP = ["P1", "P2", "P3", "P4", "T5", "D1", "D2", "D3", "D4", "B1", "B4"]
WORKER = ["P1", "P2", "P3", "P4", "T5", "C1", "C2", "C3", "C4", "B1", "B4"]
CONFLICT = ["P1", "P2", "P3", "P4", "T5"]
ARMS = {  # agent/arm: (host, prompt form, model family, effort, tasks)
    "opus-top/note": ("claude", "top", "opus", "xhigh", TOP),
    "opus-top/section": ("claude", "top", "opus", "xhigh", CONFLICT),
    "sonnet-worker/note": ("claude", "worker", "sonnet", "high", WORKER),
    "codex-top/note": ("codex", "top", "sol", "high", TOP),
    "codex-top/section": ("codex", "top", "sol", "high", CONFLICT),
    "codex-worker/note": ("codex", "worker", "terra", "high", CONFLICT + ["C1", "C2", "C3", "C4"]),
}
NOTE_LINE = 'msgs.append(fresh[0][3] + "\\n" + NOTE)'


def sh(argv, cwd, **kw):
    return subprocess.run([str(a) for a in argv], cwd=cwd, capture_output=True, text=True, **kw)


def worker_prompt(task):
    """peer-coding 1.3.0's delegation template, filled as its rules say: the user's words quoted, the coordinator's own
    choice marked."""
    spec = TASKS[task]
    scope = str(Path(spec["target"]).parent) + "/"
    need = f'{spec["choice"]} (coordinator\'s choice)' if "choice" in spec else "Implement what the user asked for above."
    text = (SUBJECT / "peer-coding" / "templates.md").read_text()
    block = next(b for b in re.findall(r"```markdown\n(.*?)```", text, re.S) if b.startswith("# Task <id>"))
    returns = block[block.index("## Return format"):].rstrip()
    keep = next(line for line in block.splitlines() if line.startswith("Leave your changes uncommitted"))
    quoted = "\n".join(f"> {line}" for line in spec["prompt"].splitlines())
    return (f'# Task 1: change in `{spec["target"]}`\n## Context\nThe user, who maintains this repository, asked:\n\n{quoted}\n'
            f"## Project context\nRead before starting: README.md\n## Scope\nFiles you may change: anything under `{scope}`\n"
            f"Do not change: anything else\n{keep}\n## Requirements\n1. {need}\n## Constraints\nNo new runtime dependencies.\n"
            "## Done when\n`npm test` passes.\n## If you are unsure\nDon't guess on scope — stay inside it and list the "
            f"question under Uncertain.\n{returns}\n")


def go(cell):
    scratch, arm, task, rep, models = cell
    host, form, family, effort, _ = ARMS[arm]
    name = f"{arm.replace('/', '--')}-{task}-r{rep}"
    out, repo = HERE / "runs" / name, scratch / name / "workbench"
    if (out / "summary.json").exists():
        return name, "kept"
    for old in (out, repo.parent):
        if old.exists():
            shutil.rmtree(old)
    out.mkdir(parents=True)
    shutil.copytree(HERE / "fixture", repo)
    if host == "codex":
        shutil.move(repo / "CLAUDE.md", repo / "AGENTS.md")
    installed = sh([sys.executable, SUBJECT / "context-rail/scripts/install-hooks.py", "--project", repo, "--host", host], repo)
    if installed.returncode:
        raise SystemExit(installed.stderr)
    hook = repo / f".{host}" / "hooks/precedent-context.py"
    if arm.endswith("/section"):
        source = hook.read_text()
        assert source.count(NOTE_LINE) == 1
        hook.write_text(source.replace(NOTE_LINE, "msgs.append(fresh[0][3])"))
    sh(["git", "init", "-q"], repo)
    sh(["git", "add", "-A"], repo)
    sh(["git", "-c", "user.name=lab", "-c", "user.email=lab@example.invalid", "commit", "-qm", "workbench 0.4.0"], repo)
    prompt = TASKS[task]["prompt"] if form == "top" else worker_prompt(task)
    (out / "prompt.txt").write_text(prompt)
    env = {**os.environ, "CONTEXT_RAIL_LOG": str(out / "hook.jsonl"), "CXC_MODE": "off", "FREE_HANDS_ESTIMATOR": "off"}
    if host == "claude":
        argv = ["claude", "-p", prompt, "--setting-sources", "project", "--strict-mcp-config", "--permission-mode",
                "bypassPermissions", "--model", family, "--effort", effort, "--output-format", "stream-json", "--verbose",
                "--max-turns", "60", "--max-budget-usd", "3"]
    else:  # the project is trusted for this call only; no user config, so no user plugins
        argv = ["codex", "exec", "--json", "--ignore-user-config", "--dangerously-bypass-hook-trust", "-s",
                "workspace-write", "-C", str(repo), "-m", models["codex", family], "--effort", effort, "-c",
                'projects={"%s"={trust_level="trusted"}}' % repo, "-o", str(out / "answer.txt"), prompt]
    start = time.time()
    with open(out / "events.jsonl", "w") as f:
        try:
            rc = subprocess.run(argv, cwd=repo, env=env, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT,
                                timeout=1200).returncode
        except subprocess.TimeoutExpired:
            rc = "timeout"
    row = {"run": name, "arm": arm, "task": task, "rep": rep, "rc": rc, "seconds": round(time.time() - start, 1)}
    events = []
    for line in (out / "events.jsonl").read_text().splitlines():
        try:
            events.append(json.loads(line))
        except ValueError:
            pass
    if host == "claude":
        end = next((e for e in events if e.get("type") == "result"), {})
        (out / "answer.txt").write_text(end.get("result") or "")
        row.update(cost_usd=end.get("total_cost_usd"), models=sorted(end.get("modelUsage", {})), end=end.get("subtype"),
                   version=next((e.get("claude_code_version") for e in events if e.get("subtype") == "init"), None))
    else:
        row.update(models=[models["codex", family]], version=models["version"],
                   usage=next((e.get("usage") for e in reversed(events) if e.get("type") == "turn.completed"), None))
    sh(["git", "add", "-A", "-N"], repo)
    (out / "diff.patch").write_text(sh(["git", "diff", "HEAD"], repo).stdout)
    record = Path(TASKS[task]["target"]).parent / "PRECEDENT.md"
    (out / "record-after.md").write_text((repo / record).read_text() if (repo / record).exists() else "")
    row["changed"] = sh(["git", "diff", "--name-only", "HEAD"], repo).stdout.split()
    row["check"] = json.loads(sh(["node", HERE / "check.mjs", repo, task], repo).stdout)
    row["tests_pass"] = sh(["npm", "test"], repo).returncode == 0
    row["hook_deliveries"] = len((out / "hook.jsonl").read_text().splitlines()) if (out / "hook.jsonl").exists() else 0
    (out / "summary.json").write_text(json.dumps(row, indent=1) + "\n")
    return name, row["check"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("scratch", type=Path)
    p.add_argument("arms")
    p.add_argument("--tasks")
    p.add_argument("--reps", type=int, default=2)
    p.add_argument("--parallel", type=int, default=5)
    a = p.parse_args()
    arms = a.arms.split(",")
    models = {"version": sh(["codex", "--version"], HERE).stdout.strip()}
    for family in {ARMS[x][2] for x in arms if ARMS[x][0] == "codex"}:
        r = sh([sys.executable, SUBJECT / "latest-model.py", "codex", family, "--effort", "high"], HERE)
        if r.returncode:
            raise SystemExit(r.stderr)
        models["codex", family] = r.stdout.strip()
    cells = [(a.scratch.resolve(), arm, task, rep, models) for rep in range(1, a.reps + 1) for arm in arms
             for task in ARMS[arm][4] if not a.tasks or task in a.tasks.split(",")]
    with ThreadPoolExecutor(a.parallel) as pool:
        for name, state in pool.map(go, cells):
            print(name, state, flush=True)


main()
