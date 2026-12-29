"""context-rail 0.3.1 (before) and 0.4.0 (after): what the hook, the installer and the record check do. The paragraph
after the sections is not the subject here (../precedent-note-0.4.0/)."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
RECORD = "# Decision records\n\n## {name}\n\n### §{slug} — {slug}\n- Since: 2026-09-01\n- Decision: d.\n- Forbidden: f.\n"


class Project:
    def __init__(self, subject, tmp, name="repo"):
        self.build, self.root = subject / "skills/build", tmp / name
        for folder, file, slug in (("src", "a.ts", "first"), ("lib", "b.ts", "second")):
            (self.root / folder).mkdir(parents=True)
            (self.root / folder / file).write_text("x\n")
            (self.root / folder / "PRECEDENT.md").write_text(RECORD.format(name=file, slug=slug))
        self.run("git", "init", "-q")
        self.run("git", "add", "-A")
        self.session = f"{subject.name}-{tmp.name}"
        self.install()

    def run(self, *args, stdin=None, cwd=None):
        return subprocess.run([str(a) for a in args], cwd=cwd or self.root, input=stdin, text=True, capture_output=True)

    def install(self, *more):
        return self.run(sys.executable, self.build / "scripts/install-hooks.py", "--project", self.root, "--host",
                        "claude", *more)

    def script(self, name, *args):
        return self.run(sys.executable, self.build / name, *args)

    def event(self, tool, tool_input, name="PostToolUse", **more):
        payload = {"hook_event_name": name, "session_id": self.session, "cwd": str(self.root), "tool_name": tool,
                   "tool_input": tool_input, **more}
        out = self.run(sys.executable, self.root / ".claude/hooks/precedent-context.py", stdin=json.dumps(payload)).stdout
        return json.loads(out)["hookSpecificOutput"]["additionalContext"] if out.strip() else ""

    def bash(self, command):
        return self.event("Bash", {"command": command})


def reminded(command):
    """[sections of the file arrived, the text beyond what a plain read gets mentions the record file]"""
    def case(subject, tmp):
        read = Project(subject, tmp, "read").bash("cat src/a.ts")
        p = Project(subject, tmp, "edit")
        p.session += "-edit"
        text = p.bash(command)
        return ["§first" in text, "in the same change" in text.replace(read.split("### §first")[-1], "")
                and len(text) > len(read)]
    return case


def after_compaction(subject, tmp):
    p = Project(subject, tmp)
    p.bash("cat src/a.ts")
    p.event("", {}, name="SessionStart", source="compact")
    return "§first" in p.bash("cat src/a.ts")


def patch(subject, tmp):
    text = Project(subject, tmp).event("apply_patch", {"command": "*** Begin Patch\n*** Update File: src/a.ts\n@@\n-x\n+y\n"
                                       "*** Update File: lib/b.ts\n@@\n-x\n+y\n*** End Patch\n"})
    return ["src/PRECEDENT.md" in text, "lib/PRECEDENT.md" in text]


def outside(subject, tmp):
    p = Project(subject, tmp)
    other = tmp / "other"
    other.mkdir()
    (other / "c.ts").write_text("x\n")
    p.run("git", "init", "-q", cwd=other)
    return "PRECEDENT.md" in p.event("Edit", {"file_path": str(other / "c.ts")})


def upgrade(edited):
    def case(subject, tmp):
        p = Project(subject, tmp)
        hook = p.root / ".claude/hooks/precedent-context.py"
        shutil.copy(HERE / "inputs/precedent-context-0.3.0.py", hook)
        if edited:
            hook.write_text(hook.read_text() + "# local change\n")
        return p.install().returncode
    return case


def lint_untracked(subject, tmp):
    p = Project(subject, tmp)
    (p.root / "PRECEDENT.md").write_text(RECORD.format(name="src/a.ts", slug="third"))
    out = json.loads(p.script("scripts/records-lint.py", "--project", p.root).stdout)
    return [out["records"], bool(out["orphan_headings"] or out.get("unreached_names"))]


def not_a_repository(subject, tmp):
    p = Project(subject, tmp)
    (tmp / "plain").mkdir()
    return p.script("assets/precedent-context.py", "--max-output", tmp / "plain").returncode


def moved(subject, tmp):
    p = Project(subject, tmp)
    return "src/PRECEDENT.md" in p.event("apply_patch", {"command": "*** Begin Patch\n*** Update File: old/a.ts\n"
                                                        "*** Move to: src/a.ts\n@@\n-x\n+y\n*** End Patch\n"})


def overwritten(subject, tmp):
    """[an unchanged record is delivered again, a block another agent overwrote is delivered again]"""
    p = Project(subject, tmp)
    p.bash("cat src/a.ts")
    again = "§first" in p.bash("cat src/a.ts")
    record = p.root / "src/PRECEDENT.md"
    record.write_text(record.read_text().replace("Decision: d.", "Decision: the other host's new decision."))
    return [again, "new decision" in p.bash("cat src/a.ts")]


def restored(subject, tmp):
    """A decision A is replaced by B and later restored to A, with a read each time: is A delivered the second time?"""
    p = Project(subject, tmp)
    record = p.root / "src/PRECEDENT.md"
    first = record.read_text()
    p.bash("cat src/a.ts")
    record.write_text(first.replace("Decision: d.", "Decision: the other host's new decision."))
    p.bash("cat src/a.ts")
    record.write_text(first)
    return "Decision: d." in p.bash("cat src/a.ts")


def stale_path(subject, tmp):
    p = Project(subject, tmp)
    record = p.root / "src/PRECEDENT.md"
    record.write_text(record.read_text().replace("## a.ts", "## old/a.ts"))
    return p.script("scripts/records-lint.py", "--project", p.root).returncode


def nested_growth(subject, tmp):
    """CLAUDE.md shrinks, a new src/AGENTS.md appears: exit"""
    p = Project(subject, tmp)
    (p.root / "CLAUDE.md").write_text("# project\n" + "rule\n" * 40)
    p.run("git", "add", "CLAUDE.md")
    before = tmp / "before.json"
    before.write_text(p.script("scripts/resident-size.py", "--project", p.root).stdout)
    (p.root / "CLAUDE.md").write_text("# project\n")
    (p.root / "src/AGENTS.md").write_text("# rules\n")
    return p.script("scripts/resident-size.py", "--project", p.root, "--compare", before).returncode


def hosts_differ(subject, tmp):
    p = Project(subject, tmp)
    p.install("--extensions", "ts")
    p.run(sys.executable, p.build / "scripts/install-hooks.py", "--project", p.root, "--host", "codex", "--extensions", "ts")
    (p.root / ".codex/context-rail.json").write_text('{"extensions": ["ts"], "recordFile": "WHY.md"}')
    return p.run(sys.executable, p.build / "scripts/install-hooks.py", "--project", p.root, "--host", "both",
                 "--check").returncode


CASES = [
    ("K01", "`cat > src/a.ts <<EOF` → [sections, record reminder]", reminded("cat > src/a.ts <<'EOF'\ny\nEOF"),
     [True, False], [True, True]),
    ("K02", "`sed -i '' s/x/y/ src/a.ts` → [sections, record reminder]", reminded("sed -i '' s/x/y/ src/a.ts"),
     [True, False], [True, True]),
    ("K03", "`cat src/a.ts` → [sections, record reminder] (control)", reminded("cat src/a.ts"), [True, False],
     [True, False]),
    ("K04", "read, compaction, read again → the sections arrive again", after_compaction, False, True),
    ("K05", "a patch over two governed files → [first record named, second record named]", patch, [True, False],
     [True, True]),
    ("K06", "an edit in another repository that has no rail → told to record there", outside, True, False),
    ("K07", "installing over an unmodified 0.3.0 hook → exit", upgrade(False), 2, 0),
    ("K08", "installing over a locally edited hook → exit (control)", upgrade(True), 2, 2),
    ("K09", "lint with a new, uncommitted record that names a file a nearer record governs → [records, reported]",
     lint_untracked, [2, False], [3, True]),
    ("K10", "`--max-output` outside a repository → exit", not_a_repository, 0, 2),
    ("K11", "a Codex patch moves a file into a governed directory → its new record is named", moved, False, True),
    ("K12", "[unchanged record read again, a block the other host overwrote read again] → delivered", overwritten,
     [False, False], [False, True]),
    ("K16", "a decision replaced by another agent and then restored, a read after each → the restored one is delivered",
     restored, False, True),
    ("K13", "lint of a heading whose path is gone → exit", stale_path, 0, 1),
    ("K14", "resident size: CLAUDE.md shrinks more than a new, uncommitted src/AGENTS.md adds → exit", nested_growth, 0, 1),
    ("K15", "`--host both --check` when the hosts name different record files → exit", hosts_differ, 0, 1),
]
