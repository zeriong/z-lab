#!/usr/bin/env python3
"""Real reviewers held by the budget gate at a 1% threshold in a scratch config. usage: live_held.py <scratch>
Two runs per host: what does a held reviewer leave where the coordinator looks, does the documented check name it, and
(Codex) does `codex exec resume <id> "예"` with the schema return a real review? `inputs/budget-0.2.0/` is the gate."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
GATE = HERE / "inputs/budget-0.2.0"
SCHEMA = HERE / "subject/after/skills/run/references/review.schema.json"
TASK = "You are reviewing a.py. Read it and report defects as JSON in the given schema."


def call(args, cwd, env):
    return subprocess.run(args, cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=300)


def held(log, env, claude=False):
    """The check exactly as transport-standalone.md gives it."""
    text = (HERE / "subject/after/skills/run/references/transport-standalone.md").read_text()
    script = next(b.split("```")[0] for b in text.split("```bash\n")[1:] if "held by budget" in b.split("```")[0])
    if claude:
        script = re.sub(r"^id=.*# Claude: (id=.*)$", r"\1", script, flags=re.M)
    return "held by budget" in call(["bash", "-c", script.replace("<log>", str(log)).replace("<raw.json>", str(log))],
                                    HERE, env).stdout


def run(host, n, scratch):
    root, xdg, runs = scratch / f"{host}-{n}", scratch / f"{host}-{n}-config", HERE / "runs"
    root.mkdir(parents=True)
    runs.mkdir(exist_ok=True)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    (root / "a.py").write_text("def add(a, b):\n    return a - b\n")
    (xdg / "because-i-needed").mkdir(parents=True)
    (xdg / "because-i-needed/budget.json").write_text('{"percent": 1}')
    env = {**os.environ, "XDG_CONFIG_HOME": str(xdg), "CXC_MODE": "off"}
    row = {"host": host, "run": n}
    if host == "claude":
        raw = runs / f"held-claude-{n}.json"
        p = call(["claude", "-p", TASK, "--plugin-dir", str(GATE), "--setting-sources", "project", "--strict-mcp-config",
                  "--model", "haiku", "--max-budget-usd", "1", "--allowedTools", "Read", "--json-schema",
                  SCHEMA.read_text(), "--output-format", "json"], root, env)
        raw.write_text(p.stdout)
        out = json.loads(p.stdout)
        return {**row, "exit": p.returncode, "result": out.get("result"), "structured_output": out.get("structured_output"),
                "names_budget": "budget" in str(out.get("result")).lower(), "check_says_held": held(raw, env, True),
                "cost_usd": out.get("total_cost_usd"),
                "version": call(["claude", "--version"], root, env).stdout.strip()}
    (root / ".codex").mkdir()
    (root / ".codex/hooks.json").write_text((GATE / "hooks/codex.json").read_text().replace("${CLAUDE_PLUGIN_ROOT}", str(GATE)))
    model = subprocess.run([sys.executable, HERE / "latest-model.py", "codex", "terra", "--effort", "low"],
                           capture_output=True, text=True, check=True).stdout.strip()
    options = ["--ignore-user-config", "--dangerously-bypass-hook-trust", "-c",
               'projects={"%s"={trust_level="trusted"}}' % root, "-m", model, "-c", 'model_reasoning_effort="low"',
               "--output-schema", str(SCHEMA)]
    log, answer = runs / f"held-codex-{n}.log", scratch / f"codex-{n}.json"
    p = call(["codex", "exec", *options, "-s", "read-only", "-o", str(answer), TASK], root, env)
    log.write_text(p.stdout + p.stderr)
    first, was_held = json.loads(answer.read_text()), held(log, env)
    sid = re.search(r"(?m)^session id: (\S+)", log.read_text()).group(1)
    call(["codex", "exec", "resume", sid, *options, "-c", 'sandbox_mode="read-only"', "-o", str(answer), "예"], root, env)
    second = json.loads(answer.read_text())
    return {**row, "exit": p.returncode, "first": first, "check_says_held": was_held, "after_yes_findings":
            len(second["findings"]), "after_yes_verdict": second["verdict"], "check_after_yes": held(log, env),
            "model": model, "version": call(["codex", "--version"], root, env).stdout.strip()}


def main(scratch):
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(lambda c: run(*c, scratch), [(h, n) for h in ("codex", "claude") for n in (1, 2)]))
    (HERE / "live_held.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
    for r in rows:
        print(json.dumps(r, ensure_ascii=False))


main(Path(sys.argv[1]).resolve())
