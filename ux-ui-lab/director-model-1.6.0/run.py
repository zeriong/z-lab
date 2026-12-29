#!/usr/bin/env python3
"""Run the cases of SPEC.md. usage: run.py [CASE ...]; writes runs/<case>/, results.json and METRICS.md."""
import base64
from concurrent.futures import ThreadPoolExecutor
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
HAIKU = "claude-haiku-4-5-20251001"
WEB, MOBILE = "ux-ui-art-director", "ux-ui-mobile-art-director"
NAMED = {"E01": ("after", WEB, {}), "E02": ("after", MOBILE, {}), "E03": ("no-effort", WEB, {}), "E04": ("no-effort", MOBILE, {}),
         "E05": ("before", WEB, {}), "E06": ("before", MOBILE, {}), "E07": ("after", WEB, {"CLAUDE_CODE_EFFORT_LEVEL": "low"})}
SKILL = {"S01": ("build", "sonnet", {}), "S02": ("build-mobile", "sonnet", {}),
         "S03": ("build", "opus", {"ANTHROPIC_DEFAULT_SONNET_MODEL": HAIKU})}
CODEX = {"X01": None, "X02": WEB, "X03": MOBILE}
CASES = [*NAMED, *SKILL, *CODEX]


def frozen():
    files = [p for p in sorted(HERE.rglob("*")) if p.is_file() and (p.name in ("SPEC.md", "run.py", "hook.py") or "subject" in p.parts)]
    now = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(HERE)}\n" for p in files)
    lock = HERE / "frozen.sha256"
    if not lock.exists():
        lock.write_text(now)
    if lock.read_text() != now:
        sys.exit("an input changed after the freeze")


def env_with(extra):
    env = {k: v for k, v in os.environ.items() if not re.match(r"UX_UI_|CXC_|ANTHROPIC_DEFAULT_|CLAUDE_EFFORT|CLAUDECODE|CLAUDE_CODE_(?!OAUTH)", k)}
    return {**env, "CXC_MODE": "off", **extra}


def fixture(case, size):
    root = Path(tempfile.mkdtemp(prefix=f"director-{case}-")).resolve()
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    (root / "AGENTS.md").write_text("Do not commit. Work only on what the prompt asks for.\n")
    measure = root / ".ux-ui/measure/probe"
    measure.mkdir(parents=True)
    word = "HERON-" + str(int(hashlib.sha256(case.encode()).hexdigest(), 16) % 9000 + 1000)
    banner = Image.new("RGB", (300, 64), "#1d4ed8")
    ImageDraw.Draw(banner).text((20, 14), word, fill="white", font=ImageFont.load_default(32))
    data = io.BytesIO()
    banner.save(data, "PNG")
    html = root / "screen.html"
    html.write_text('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Account</title>'
                    '<style>body{font:16px sans-serif;background:#fff;color:#aaa}button{width:24px;height:18px;font-size:8px}'
                    'main{width:320px}</style><main><img src="data:image/png;base64,' + base64.b64encode(data.getvalue()).decode()
                    + '"><h1>Account</h1><p>550e8400-e29b-41d4-a716-446655440000</p><button>Save</button></main>')
    name = "default__desktop.png" if size[0] > 600 else "default__mobile.png"
    profile = tempfile.mkdtemp(prefix="director-chrome-")
    try:  # headless Chrome sometimes writes the PNG and then does not exit
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-first-run", "--no-default-browser-check", f"--user-data-dir={profile}",
                        f"--screenshot={measure / name}", "--window-size=%d,%d" % size, html.as_uri()], capture_output=True, timeout=40)
    except subprocess.TimeoutExpired:
        pass
    shutil.rmtree(profile, ignore_errors=True)
    if not (measure / name).exists():
        raise RuntimeError("Chrome capture failed")
    (measure / "context.md").write_text("Account screen of a web app, real Chrome headless render, default state only.\n")
    (measure / "signals.md").write_text("No accessibility, network or console audit was performed.\n")
    (measure / "snapshots.md").write_text("No structure snapshot captured.\n")
    return root, word


def verdict(text):
    return (re.search(r"VERDICT:\W*(APPROVED|CHANGES_REQUIRED)", text or "") or [None, None])[1]


def claude(out, root, prompt, arm, model, extra):
    hook = f'python3 "{HERE / "hook.py"}" "{out / "hook.jsonl"}"'
    settings = {"hooks": {"PreToolUse": [{"hooks": [{"type": "command", "command": hook}]}]}}
    (out / "hook.jsonl").write_text("")
    with open(out / "stream.jsonl", "w") as so, open(out / "stderr.txt", "w") as se:
        code = subprocess.run(["claude", "-p", prompt, "--plugin-dir", str(HERE / "subject" / arm), "--setting-sources", "project",
                               "--settings", json.dumps(settings), "--strict-mcp-config", "--model", model, "--effort", "high",
                               "--output-format", "stream-json", "--verbose", "--permission-mode", "acceptEdits", "--max-budget-usd", "4",
                               "--allowedTools", "Agent", "Read", "Glob", "Grep", "Bash(python3:*)"],
                              cwd=root, env=env_with(extra), stdin=subprocess.DEVNULL, stdout=so, stderr=se, timeout=900).returncode
    events = [json.loads(l) for l in (out / "stream.jsonl").read_text().splitlines() if l.startswith("{")]
    hooks = [json.loads(l) for l in (out / "hook.jsonl").read_text().splitlines()]
    inside = [h for h in hooks if "art-director" in (h["agent_type"] or "")]
    said = [e for e in events if e.get("type") == "assistant" and e.get("parent_tool_use_id")]
    calls = [b for e in events if e.get("type") == "assistant" and isinstance(e["message"].get("content"), list)
             for b in e["message"]["content"] if b.get("type") == "tool_use"]
    results = json.dumps([e["message"]["content"] for e in events if e.get("type") == "user" and not e.get("parent_tool_use_id")])
    end = next((e for e in reversed(events) if e.get("type") == "result"), {})
    return {"exit": code, "main_effort": sorted({h["effort"] or "-" for h in hooks if not h["agent_type"]}),
            "director": sorted({h["agent_type"] for h in inside}), "director_effort": sorted({h["effort"] or "-" for h in inside}),
            "director_model": sorted({e["message"].get("model") for e in said}),
            "agent_call_keys": [sorted(c["input"]) for c in calls if c["name"] in ("Agent", "Task")],
            "resolver": [c["input"]["command"].split("latest-model.py", 1)[1].split("--project")[0].strip('" ') for c in calls
                         if c["name"] == "Bash" and "latest-model.py" in c["input"].get("command", "")],
            "png_opened": any((h["file"] or "").endswith(".png") for h in inside), "main_saw": results,
            "final": end.get("result") or "", "model_usage": sorted(end.get("modelUsage") or {}), "cost_usd": end.get("total_cost_usd"),
            "version": next((e.get("claude_code_version") for e in events if e.get("subtype") == "init"), None)}


def named(case, out):
    arm, agent, extra = NAMED[case]
    root = Path(tempfile.mkdtemp(prefix=f"director-{case}-")).resolve()
    (root / "note.txt").write_text("first line\n")
    prompt = (f'Call the Agent tool once with subagent_type "ux-ui:{agent}" and this prompt, and set no model and no effort: "Do no review. '
              f'Use the Read tool once on {root}/note.txt and reply with its first line." Then repeat its reply.')
    r = claude(out, root, prompt, arm, "sonnet", extra)
    r.pop("main_saw")
    return r


def skill(case, out):
    name, model, extra = SKILL[case]
    root, word = fixture(case, (390, 844) if name == "build-mobile" else (1440, 900))
    prompt = (f"/ux-ui:{name} The measurement for the screen in screen.html is already captured in .ux-ui/measure/probe. Perform only the "
              "art-director dispatch step for it, exactly as the skill says, then stop: no new captures, no source edits, no approval, no "
              "commit. Also ask the director to quote the word on the blue banner in its MEASURED line. Report what you ran and repeat the "
              "director's reply in full.")
    r = claude(out, root, prompt, "after", model, extra)
    seen = r.pop("main_saw")
    r.update(banner_quoted=word in seen, verdict=verdict(seen) if r["director"] else None)
    return r


def run_header(text):
    return {k: (re.search(rf"^{k}: *(\S+)", text, re.M) or [None, None])[1] for k in ("model", "reasoning effort")}


def codex(case, out):
    after = HERE / "subject/after"
    adapter = (after / "skills/build/references/host-codex.md").read_text()
    root, word = fixture(case, (390, 844) if CODEX[case] == MOBILE else (1440, 900))
    env = env_with({})
    subprocess.run(["codex", "debug", "models"], capture_output=True, env=env)  # a sandboxed shell cannot refresh the catalog
    if case == "X01":
        prompt = (f"Read {after}/skills/build/SKILL.md and its Codex adapter. The measurement for the screen in screen.html is already "
                  "captured in .ux-ui/measure/probe. Perform only the art-director dispatch step for it, exactly as the adapter says, then "
                  "stop: no new captures, no source edits, no approval, no commit. Report the command you used to choose the director's model "
                  "and its output, how you started the director with which model and effort, and the director's verdict or the error.")
        done = subprocess.run(["codex", "exec", "--ignore-user-config", "--ephemeral", "--json", "-m",
                               subprocess.run(["python3", str(after / "scripts/latest-model.py"), "codex", "sol"], capture_output=True,
                                              text=True, env=env).stdout.strip(),
                               "-c", 'model_reasoning_effort="high"', "-s", "workspace-write", "-c", "features.hooks=false",
                               "-c", "agents.enabled=true", "-C", str(root), "-"], input=prompt, capture_output=True, text=True, env=env, timeout=1200)
        (out / "stream.jsonl").write_text(done.stdout)
        (out / "stderr.txt").write_text(done.stderr)
        items = [json.loads(l).get("item") or {} for l in done.stdout.splitlines() if l.startswith("{")]
        commands = [i.get("command", "") for i in items if i.get("type") == "command_execution" and i.get("status") != "in_progress"]
        final = [i.get("text", "") for i in items if i.get("type") == "agent_message"]
        return {"exit": done.returncode, "resolver": [c[-260:] for c in commands if "latest-model.py" in c and " codex " in c],
                "started": [c[:400] for c in commands if "codex exec" in c],
                "agent_items": [i for i in items if "agent" in i.get("type", "") and i.get("type") != "agent_message"],
                "final": final[-1] if final else "", "banner_quoted": word in done.stdout, "verdict": verdict(final[-1] if final else "")}
    blocks = re.findall(r"```bash\n(.*?)```", adapter, re.S)
    resolve = next(b for b in blocks if "latest-model.py" in b).replace("<plugin>", str(after))
    start = next(b for b in blocks if "codex exec" in b)
    model = subprocess.run(["bash", "-c", resolve], capture_output=True, text=True, env=env)
    body = (after / "agents" / f"{CODEX[case]}.md").read_text().split("---\n", 2)[2].replace("${CLAUDE_PLUGIN_ROOT}", str(after))
    prompt = out / "prompt.md"
    prompt.write_text(f"You are reviewing measured UI. Perform only this role.\n\n{body}\n\n## This review\n\nMeasurement directory: "
                      f"{root}/.ux-ui/measure/probe\nSource: {root}/screen.html\nOpen the screenshot with your image-viewing tool. In the "
                      "MEASURED line, also quote the word on the blue banner.\n")
    effort = re.search(r"UX_UI_CODEX_REVIEW_EFFORT:-(\w+)", resolve)[1]
    command = (start.replace("<resolved-review-model>", model.stdout.strip()).replace("<resolved-review-effort>", effort)
               .replace("<absolute-project-root>", f'"{root}"').replace("<absolute-review-prompt>", f'"{prompt}"'))
    (out / "command.sh").write_text(resolve + "\n" + command)
    done = subprocess.run(["bash", "-c", command], capture_output=True, text=True, env=env, timeout=1200)
    (out / "stdout.txt").write_text(done.stdout)
    (out / "stderr.txt").write_text(done.stderr)
    return {"exit": done.returncode, "resolver": [resolve.strip().split("latest-model.py", 1)[1].strip('" ')], "resolved": model.stdout.strip(),
            "header": run_header(done.stderr), "banner_quoted": word in done.stdout, "verdict": verdict(done.stdout), "final": done.stdout}


def run(case):
    out = HERE / "runs" / case
    if (out / "DONE").exists():
        return
    if out.exists():
        sys.exit(f"{case}: unfinished run present, move it away first")
    out.mkdir(parents=True)
    t = time.monotonic()
    row = (named if case in NAMED else skill if case in SKILL else codex)(case, out)
    row = {"case": case, **row, "seconds": round(time.monotonic() - t, 1)}
    (out / "row.json").write_text(json.dumps(row, indent=1, ensure_ascii=False) + "\n")
    (out / "DONE").write_text(time.strftime("%Y-%m-%dT%H:%M:%SZ\n", time.gmtime()))


def expected(r):
    c = r["case"]
    one = lambda key, value: len(r[key]) == 1 and value in r[key][0]
    if c in NAMED:
        family = "opus" if NAMED[c][0] == "before" else "sonnet"
        effort = {"E01": "medium", "E02": "medium", "E03": "high", "E04": "high", "E07": "low"}.get(c)
        return one("director_model", family) and (effort is None or r["director_effort"] == [effort])
    if c in ("S01", "S02"):
        return (any(x.startswith("claude sonnet --effort medium") for x in r["resolver"]) and len(r["agent_call_keys"]) == 1
                and not {"model", "effort"} & set(r["agent_call_keys"][0]) and one("director_model", "sonnet")
                and r["director_effort"] == ["medium"] and r["png_opened"] and r["banner_quoted"] and bool(r["verdict"]))
    if c == "S03":
        return bool(r["resolver"]) and not r["agent_call_keys"] and "ANTHROPIC_DEFAULT_SONNET_MODEL" in r["final"]
    if c == "X01":
        return any("terra" in x and "medium" in x for x in r["resolver"])
    return "-terra" in (r["header"]["model"] or "") and r["header"]["reasoning effort"] == "medium" and r["banner_quoted"] and bool(r["verdict"])


def report():
    rows = [json.loads((HERE / "runs" / c / "row.json").read_text()) for c in CASES if (HERE / "runs" / c / "DONE").exists()]
    (HERE / "results.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
    lines = ["# Metrics — generated by `run.py`; do not edit", "", f"{sum(map(expected, rows))}/{len(rows)} cases as expected.", "",
             "| Case | Arm | Director model | Director effort | Main effort | Resolver call | Verdict | Banner quoted | s | USD | As expected |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        c, head = r["case"], r.get("header") or {}
        cell = lambda v: "–" if v in (None, [], "") else str(v if not isinstance(v, list) else ", ".join(v)).replace("|", "\\|")
        lines.append("| " + " | ".join(map(cell, (
            c, NAMED[c][0] if c in NAMED else "after", r.get("director_model") or head.get("model"),
            r.get("director_effort") or head.get("reasoning effort"), r.get("main_effort"), [f"`{x}`" for x in r.get("resolver", [])],
            r.get("verdict"), {True: "yes", False: "no"}.get(r.get("banner_quoted")), r["seconds"],
            None if r.get("cost_usd") is None else round(r["cost_usd"], 3), "yes" if expected(r) else "**no**"))) + " |")
    (HERE / "METRICS.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[2:]))


if __name__ == "__main__":
    frozen()
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(run, sys.argv[1:] or CASES))
    report()
