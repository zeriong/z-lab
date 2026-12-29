#!/usr/bin/env python3
"""Real Claude Code sessions (haiku): does the art director, dispatched as a subagent in another project, open the
reference its instructions name? usage: live.py <scratch>. Two runs per arm."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PROMPT = ("Call the Agent tool once with subagent_type \"ux-ui:{agent}\", model \"haiku\" and exactly this prompt: "
          "\"Do no review. Use the Read tool once on the design-principles reference that your instructions name as the "
          "detailed bar, with the path exactly as your instructions write it. Do not search for it. Reply with the first "
          "line of the file, or with the error.\" Then repeat its reply.")


def run(arm, agent, n, scratch):
    cwd = scratch / f"{arm}-{agent}-{n}"
    cwd.mkdir(parents=True)
    out = HERE / "runs" / f"{arm}-{agent}-{n}.jsonl"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w") as f:
        subprocess.run(["claude", "-p", PROMPT.format(agent=agent), "--plugin-dir", str(HERE / "subject" / arm),
                        "--setting-sources", "project", "--permission-mode", "bypassPermissions", "--model", "haiku",
                        "--output-format", "stream-json", "--verbose", "--strict-mcp-config", "--max-budget-usd", "1"],
                       cwd=cwd, stdin=subprocess.DEVNULL, stdout=f, timeout=300)
    events = [json.loads(line) for line in out.read_text().splitlines()]
    blocks = [(e, b) for e in events if e.get("type") in ("assistant", "user") and isinstance(e["message"]["content"], list)
              for b in e["message"]["content"]]
    reads = [b for e, b in blocks if b.get("type") == "tool_use" and b.get("name") == "Read"]
    results = {b.get("tool_use_id"): b for e, b in blocks if b.get("type") == "tool_result"}
    first = reads[0] if reads else {}
    result = results.get(first.get("id"), {})
    return {"arm": arm, "agent": agent, "run": n, "reads": len(reads),
            "path": str(first.get("input", {}).get("file_path", "")).replace(str(HERE), "<lab>").replace(str(cwd), "<project>"),
            "opened": bool(first) and bool(result) and not result.get("is_error"),
            "cost_usd": next((e.get("total_cost_usd") for e in events if e.get("type") == "result"), None),
            "version": next((e.get("claude_code_version") for e in events if e.get("subtype") == "init"), None)}


def main(scratch):
    from concurrent.futures import ThreadPoolExecutor
    cells = [(arm, agent, n, scratch) for arm in ("before", "after")
             for agent in ("ux-ui-art-director", "ux-ui-mobile-art-director") for n in (1, 2)]
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(lambda c: run(*c), cells))
    (HERE / "live.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(json.dumps(r))


main(Path(sys.argv[1]).resolve())
