"""PreToolUse hook: note which agent called a tool and at which effort. Writes nothing else and never blocks."""
import json
import sys

p = json.load(sys.stdin)
row = {"agent_type": p.get("agent_type"), "effort": (p.get("effort") or {}).get("level"), "tool": p.get("tool_name"),
       "file": (p.get("tool_input") or {}).get("file_path")}
with open(sys.argv[1], "a") as f:
    f.write(json.dumps(row) + "\n")
