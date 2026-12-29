#!/usr/bin/env python3
"""Real Claude Code sessions (haiku): does a file's precedent arrive again after a compaction? usage: live.py <scratch>
Per arm: read, read again, /compact, read, all in one resumed session, with the hook installed by that arm's installer."""
import json
from pathlib import Path
import subprocess
import sys
import uuid

HERE = Path(__file__).resolve().parent
READ = "Use Bash to run exactly: cat src/a.ts\nThen reply with the word ok and nothing else."
FLAGS = ["--setting-sources", "project", "--permission-mode", "bypassPermissions", "--model", "haiku", "--output-format",
         "stream-json", "--verbose", "--include-hook-events", "--strict-mcp-config", "--max-budget-usd", "1"]


def main(scratch):
    rows = []
    for arm in ("before", "after"):
        repo = scratch / arm
        (repo / "src").mkdir(parents=True)
        (repo / "src/a.ts").write_text("x\n")
        (repo / "src/PRECEDENT.md").write_text("## a.ts\n\n### §first — first\n- Decision: d.\n- Forbidden: f.\n")
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        subprocess.run([sys.executable, HERE / "subject" / arm / "skills/build/scripts/install-hooks.py", "--project", repo,
                        "--host", "claude"], check=True, capture_output=True)
        session = str(uuid.uuid4())
        for i, (step, prompt) in enumerate((("read", READ), ("read again", READ), ("compact", "/compact"), ("read", READ))):
            out = HERE / "runs" / f"{arm}-{i + 1}.jsonl"
            out.parent.mkdir(exist_ok=True)
            who = ["--resume", session] if i else ["--session-id", session]
            with open(out, "w") as f:
                subprocess.run(["claude", "-p", prompt, *who, *FLAGS], cwd=repo, stdin=subprocess.DEVNULL, stdout=f,
                               timeout=300)
            events = [json.loads(line) for line in out.read_text().splitlines()]
            hooks = [e for e in events if e.get("subtype") == "hook_response"]
            rows.append({"arm": arm, "step": f"{i + 1} {step}",
                         "delivered": any("§first" in str(e.get("output")) for e in hooks),
                         "hooks": sorted({str(e.get("hook_name")) for e in hooks}),
                         "ran_cat": any(b.get("type") == "tool_use" and "cat src/a.ts" in str(b.get("input"))
                                        for e in events if e.get("type") == "assistant" for b in e["message"]["content"]),
                         "compacted": any(e.get("subtype") == "compact_boundary" for e in events),
                         "cost_usd": next((e.get("total_cost_usd") for e in events if e.get("type") == "result"), None),
                         "version": next((e.get("claude_code_version") for e in events if e.get("subtype") == "init"), None)})
    (HERE / "live.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(json.dumps(r))


main(Path(sys.argv[1]).resolve())
