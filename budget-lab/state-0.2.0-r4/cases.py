"""budget 0.1.1 (before) and 0.2.0 (after): what an open question and an expired window do."""
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import subprocess
import sys
import time

NOW = int(time.time())
WEEK = 7 * 86400
OFF = 'python3 "/x/budget/0.2.0/scripts/budget.py" off'


class Host:
    def __init__(self, subject, tmp):
        self.scripts, self.tmp = subject / "scripts", tmp
        self.xdg = tmp / "xdg"
        self.sessions = tmp / "codex/sessions/2026/10/14"
        self.sessions.mkdir(parents=True)
        self.own = self.sessions / "rollout-own.jsonl"
        self.payload = {"session_id": "s", "transcript_path": str(self.own)}
        self.env = {**os.environ, "XDG_CONFIG_HOME": str(self.xdg)}

    def rollout(self, *records):
        self.own.write_text("".join(json.dumps({"timestamp": f"2026-10-14T0{i}:00:00Z", "payload": {"rate_limits": {
            "primary": {"used_percent": used, "window_minutes": minutes, "resets_at": resets}}}}) + "\n"
            for i, (used, minutes, resets) in enumerate(records)))

    def run(self, script, *args, stdin=""):
        return subprocess.run([sys.executable, str(self.scripts / script), *args], input=stdin, env=self.env,
                              capture_output=True, text=True).stdout

    def gate(self, mode, **more):
        out = self.run("gate.py", mode, stdin=json.dumps({**self.payload, **more}))
        if not out.strip():
            return "no effect"
        spec = json.loads(out)["hookSpecificOutput"]
        return spec.get("permissionDecision") or ("continue" if "chose to continue" in spec["additionalContext"]
                                                  else "do not run tools")

    def open_question(self):
        path = self.xdg / "because-i-needed/budget/pending/s.json"
        return path.exists() and json.loads(path.read_text()).get("open") is True

    def ask(self):
        self.run("budget.py", "set", "80")
        self.rollout((90, 10080, NOW + 3 * 86400))
        assert self.gate("pretool") == "deny"


def off(subject, tmp):
    h = Host(subject, tmp)
    h.ask()
    h.run("budget.py", "off")
    return [h.open_question(), h.gate("prompt", prompt="next task")]


def next_window(subject, tmp):
    h = Host(subject, tmp)
    h.ask()
    h.rollout((3, 10080, NOW + 3 * 86400 + WEEK))
    return [h.gate("pretool"), h.open_question(), h.gate("prompt", prompt="next task")]


def raised(subject, tmp):
    h = Host(subject, tmp)
    h.ask()
    h.run("budget.py", "set", "95")
    return [h.gate("prompt", prompt="next task"), h.open_question()]


def expired(subject, tmp):
    h = Host(subject, tmp)
    h.run("budget.py", "set", "80")
    h.rollout((99, 10080, NOW - 60))
    return h.gate("pretool")


def short_window_last(subject, tmp):
    h = Host(subject, tmp)
    h.run("budget.py", "set", "80")
    h.rollout((99, 10080, NOW + 86400), (1, 300, NOW + 3600))
    return h.gate("pretool")


def status(subject, tmp):
    h = Host(subject, tmp)
    path = h.xdg / "because-i-needed/budget/usage.json"
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"kind": "seven_day", "used": 99, "resets_at": NOW - 60, "host": "codex"}))
    return "99%" in str(json.loads(h.run("budget.py", "status", "--json")).get("detail"))


def manage(subject, tmp):
    """The user asks to turn budget off while its question is open: [its command, any other command]"""
    h = Host(subject, tmp)
    h.ask()
    h.gate("prompt", prompt="$budget:mode off")
    return [h.gate("pretool", tool_name="Bash", tool_input={"command": c})
            for c in (f'python3 "{h.scripts}/budget.py" off', "ls")]


def unasked(subject, tmp):
    h = Host(subject, tmp)
    h.ask()
    return h.gate("pretool", tool_name="Bash", tool_input={"command": f'python3 "{h.scripts}/budget.py" off'})


def lower_reading(subject, tmp):
    h = Host(subject, tmp)
    h.ask()
    h.rollout((45, 10080, NOW + 3 * 86400))
    return [h.gate("prompt", prompt="next task"), h.open_question()]


def after_prompt(prompt, *commands):
    """What each budget.py command does while the question is open and the user has just typed the prompt"""
    def case(subject, tmp):
        h = Host(subject, tmp)
        h.ask()
        h.gate("prompt", prompt=prompt)
        return [h.gate("pretool", tool_name="Bash", tool_input={"command": f'python3 "{h.scripts}/budget.py" {c}'})
                for c in commands]
    return case


def sub(tmp, i):
    (tmp / str(i)).mkdir()
    return tmp / str(i)


def module(hours, command="ls", *prompt):
    def case(subject, tmp):
        at = (datetime.now(timezone.utc) + timedelta(hours=hours)).isoformat().replace("+00:00", "Z")
        out = subprocess.run(["node", str(Path(__file__).with_name("module.mjs")), str(subject / "hooks/register.ts"),
                              "90", at, command, *prompt], capture_output=True, text=True)
        return json.loads(out.stdout)["asked"]
    return case


def control(subject, tmp):
    h = Host(subject, tmp)
    h.ask()
    return [h.gate("prompt", prompt="아니오"), h.gate("pretool"), h.gate("prompt", prompt="예"), h.gate("pretool"),
            h.open_question()]


CASES = [
    ("W01", "Codex: question open, `budget off`, then an ordinary prompt → [question open, the prompt's note]", off,
     [True, "do not run tools"], [False, "no effect"]),
    ("W02", "Codex: question open, the next window is at 3% → [next call, question open, next prompt's note]",
     next_window, ["no effect", True, "do not run tools"], ["no effect", False, "no effect"]),
    ("W03", "Codex: question open at 90%, threshold raised to 95 → [next prompt's note, question open]", raised,
     ["do not run tools", True], ["no effect", False]),
    ("W04", "Codex: the newest record is 99% of a window that reset a minute ago → the call", expired, "deny",
     "no effect"),
    ("W05", "Codex: 99% of the 7-day window, then a record with only the 5-hour window → the call", short_window_last,
     "no effect", "deny"),
    ("W06", "`budget.py status` still shows 99% when the stored window has reset", status, True, False),
    ("W07", "Claude Code module (stand-in host): 90% of a window that reset an hour ago → questions asked", module(-1), 1,
     0),
    ("W08", "Claude Code module (stand-in host): 90% of a running window → questions asked (control)", module(1), 1, 1),
    ("W09", "Codex control: 아니오, call, 예, call → effects, question open", control,
     ["do not run tools", "deny", "continue", "no effect", False],
     ["do not run tools", "deny", "continue", "no effect", False]),
    ("W10", "Codex: question open, the user types `$budget:mode off` → [the budget.py command, `ls`]", manage,
     ["deny", "deny"], ["no effect", "deny"]),
    ("W11", "Codex: question open, the agent runs `budget.py off` on its own (control)", unasked, "deny", "deny"),
    ("W12", "Codex: question open at 90%, a newer reading of the same window says 45% → [next prompt's note, question "
     "open]", lower_reading, ["do not run tools", True], ["no effect", False]),
    ("W13", "Claude Code module (stand-in host): the user typed `/budget:mode off`, the call is `budget.py off` → "
     "questions asked", module(1, OFF, "/budget:mode off"), 1, 0),
    ("W14", "Codex: after `$budget:mode status` → [status, off, set 95]", after_prompt("$budget:mode status", "status",
     "off", "set 95"), ["deny", "deny", "deny"], ["no effect", "deny", "deny"]),
    ("W15", "Codex: after `$budget:mode 95` → [set 95, set 100, off]", after_prompt("$budget:mode 95", "set 95", "set 100",
     "off"), ["deny", "deny", "deny"], ["no effect", "deny", "deny"]),
    ("W16", "Codex: after `budget 게이트를 꺼 줘` → [off, set 100]", after_prompt("budget 게이트를 꺼 줘", "off", "set 100"),
     ["deny", "deny"], ["no effect", "deny"]),
    ("W20", "Codex: after `budget를 꺼 줘` → [off, set 100]", after_prompt("budget를 꺼 줘", "off", "set 100"),
     ["deny", "deny"], ["no effect", "deny"]),
    ("W21", "Codex: after `budget을 95로 바꿔줘` → [set 95, off]", after_prompt("budget을 95로 바꿔줘", "set 95", "off"),
     ["deny", "deny"], ["no effect", "deny"]),
    ("W22", "Codex: after `budgetをoffにして`, `把budget关掉` → off", lambda s, t: [
        after_prompt(p, "off")(s, sub(t, i))[0] for i, p in enumerate(("budgetをoffにして", "把budget关掉"))],
     ["deny", "deny"], ["no effect", "no effect"]),
    ("W23", "Claude Code module: the user typed `budget를 꺼 줘`, the call is `budget.py off`", module(1, OFF, "budget를 꺼 줘"),
     1, 0),
    ("W24", "Codex: after `Show budget status and clear the terminal.` → [status, off]", after_prompt(
        "Show budget status and clear the terminal.", "status", "off"), ["deny", "deny"], ["no effect", "deny"]),
    ("W25", "Claude Code module: the same prompt, the call is `budget.py off` (control)", module(
        1, OFF, "Show budget status and clear the terminal."), 1, 1),
    ("W17", "Claude Code module: no prompt about budget, the call is `budget.py off` → questions asked (control)",
     module(1, OFF, "next task"), 1, 1),
    ("W18", "Claude Code module: the user typed `/budget:mode status`, the call is `budget.py off` (control)",
     module(1, OFF, "/budget:mode status"), 1, 1),
    ("W19", "Claude Code module: a task notification says `budget off`, the call is `budget.py off` (control)",
     module(1, OFF, "budget off", "task"), 1, 1),
]
