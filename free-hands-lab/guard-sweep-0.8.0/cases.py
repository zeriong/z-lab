"""free-hands 0.7.0 (before) and 0.8.0 (after): the guard, the shell guard, the panel tally and the long-item key."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROLES = ("quick-thinker", "deep-thinker", "evidence-hunter", "trend-tracker", "devils-advocate")
GOAL = "status: active\nmax_iterations: 40\niterations: 0\n{owner}## Goal\nship it\n## Checklist\n- [ ] first\n" \
       "## Decisions\n{decisions}## Resume\n"


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=cwd, check=True,
                   capture_output=True)


class Repo:
    def __init__(self, subject, tmp, owner="owner: s\n", decisions=""):
        self.scripts, self.tmp, self.root = subject / "scripts", tmp, tmp / "repo"
        self.root.mkdir()
        git(self.root, "init", "-q", "-b", "main")
        (self.root / "a.txt").write_text("a\n")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "init")
        git(self.root, "checkout", "-q", "-b", "feature")
        (self.root / "a.txt").write_text("feature\n")
        git(self.root, "commit", "-qam", "feature")
        self.folder = self.root / ".free-hands"
        self.folder.mkdir()
        (self.folder / ".gitignore").write_text("*\n")
        self.goal = self.folder / "goal.md"
        self.goal.write_text(GOAL.format(owner=owner, decisions=decisions))
        self.xdg = tmp / "xdg"

    def hook(self, mode, **payload):
        env = {k: v for k, v in os.environ.items()
               if k not in ("FREE_HANDS_ROLE", "CLAUDE_PROJECT_DIR", "CLAUDE_CODE_EXECPATH", "CLAUDECODE", "CLAUDE_PID")}
        out = subprocess.run([sys.executable, str(self.scripts / "guard.py"), mode], capture_output=True, text=True,
                             input=json.dumps({"cwd": str(self.root), "session_id": "s", **payload}),
                             env={**env, "XDG_CONFIG_HOME": str(self.xdg)}).stdout
        if not out.strip():
            return "allowed"
        data = json.loads(out)
        return "denied" if data.get("decision") == "block" or \
            data.get("hookSpecificOutput", {}).get("permissionDecision") == "deny" else "note"

    def shell(self, command):
        return self.hook("shell", tool_name="Bash", tool_input={"command": command})


def shell(command, before=None):
    def case(subject, tmp):
        r = Repo(subject, tmp)
        if before:
            before(r)
        return r.shell(command)
    return case


def on_main_with_a_local_change(r):
    git(r.root, "checkout", "-q", "main")
    (r.root / "a.txt").write_text("local\n")


def linked(r):
    r.goal.write_text(r.goal.read_text().replace("owner: s\n", "owner: s\ndefault_branch: trunk\n"))
    git(r.root, "worktree", "add", "-q", str(r.tmp / "linked"), "main")
    git(r.root, "remote", "add", "origin", str(r.tmp / "nowhere"))


def in_linked(subject, tmp):
    r = Repo(subject, tmp)
    linked(r)
    return r.shell(f"git -C {tmp / 'linked'} push origin HEAD:trunk")


def budget_question(offset):
    def case(subject, tmp):
        r = Repo(subject, tmp)
        path = r.xdg / "because-i-needed/budget/pending/s.json"
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps({"open": True, "resets_at": int(time.time()) + offset}))
        return r.hook("ask", tool_name="AskUserQuestion")
    return case


def quoted_owner(subject, tmp):
    r = Repo(subject, tmp, owner="", decisions="```yaml\nowner: alice\n```\n")
    return r.hook("ask", tool_name="AskUserQuestion")


def planted_link(subject, tmp):
    r = Repo(subject, tmp)
    outside = tmp / "outside.txt"
    outside.write_text("keep me")
    for name in ("eta.json", "eta-tick"):
        (r.folder / name).symlink_to(outside)
    for mode in ("session", "post", "stop"):
        r.hook(mode)
    return outside.read_text() == "keep me"


def stale_replies(subject, tmp):
    folder = tmp / "round1"
    folder.mkdir()
    for role in ROLES:
        path = folder / f"{role}.json"
        path.write_text(json.dumps({"option": "A", "new_option": "", "reasons": ["because"], "risks": [],
                                    "evidence": [{"claim": "c", "source": "s"}], "confidence": "medium",
                                    "would_change_if": "x"}))
        os.utime(path, (1, 1))
    brief = tmp / "brief.json"
    brief.write_text(json.dumps({"question": "another question", "options": [{"id": "A", "text": "a"},
                                                                             {"id": "B", "text": "b"}]}))
    out = subprocess.run([sys.executable, str(subject / "scripts/panel.py"), "tally", str(folder), "--brief", str(brief),
                          "--attempt", "1"], capture_output=True, text=True)
    return json.loads(out.stdout)["next"]


def long_items(subject, tmp):
    spec = importlib.util.spec_from_file_location("eta", subject / "scripts/eta.py")
    eta = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(eta)
    a, b = ("check every page of the pager" + ", then the next one" * 10 + end for end in (" in light", " in dark"))
    return eta.ref(a) == eta.ref(b)


CASES = [
    ("H01", "`git push -vd origin stale` (grouped flags: a remote deletion)", shell("git push -vd origin stale"),
     "allowed", "denied"),
    ("H02", "a linked worktree of the goal's repository pushes to the declared default branch", in_linked, "allowed",
     "denied"),
    ("H03", "on main, a local change blocks `git switch feature; git merge topic` (the merge lands on main)",
     shell("git switch feature; git merge topic", on_main_with_a_local_change), "allowed", "denied"),
    ("H04", "the question tool while budget's leftover question names a window that has reset", budget_question(-60),
     "allowed", "denied"),
    ("H05", "the question tool while budget's question is open for a running window (control)", budget_question(3600),
     "allowed", "allowed"),
    ("H06", "a goal with no owner that quotes `owner: alice` under Decisions: the question tool", quoted_owner, "allowed",
     "denied"),
    ("H07", "links planted in `.free-hands/`: the file they point to is unchanged after three hooks", planted_link, False,
     True),
    ("H08", "a tally whose five replies are older than the brief", stale_replies, "decide", "retry"),
    ("H09", "two items that share their first 200 characters share one estimate key", long_items, True, False),
    ("H10", "`git push -fu origin feature` (control)", shell("git push -fu origin feature"), "allowed", "allowed"),
    ("H11", "`git push origin HEAD:main` (control)", shell("git push origin HEAD:main"), "denied", "denied"),
]
