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


def nearer_and_back(subject, tmp):
    """Read under src/PRECEDENT.md, a nearer record appears, read, it goes away, read: does the first one arrive again?"""
    p = Project(subject, tmp)
    (p.root / "src/ui").mkdir()
    (p.root / "src/ui/c.ts").write_text("x\n")
    record = p.root / "src/PRECEDENT.md"
    record.write_text(record.read_text() + "\n## ui/c.ts\n\n### §above — above\n- Decision: above.\n")
    seen = [p.bash("cat src/ui/c.ts")]
    near = p.root / "src/ui/PRECEDENT.md"
    near.write_text("## c.ts\n\n### §near — near\n- Decision: near.\n")
    seen.append(p.bash("cat src/ui/c.ts"))
    near.unlink()
    seen.append(p.bash("cat src/ui/c.ts"))
    return ["§above" in seen[0], "§near" in seen[1], "§above" in seen[2]]


def long_record(folder, blocks):
    """[something arrived, all of it under 10,000 characters] for a record with many sections of one file"""
    def case(subject, tmp):
        p = Project(subject, tmp)
        (p.root / folder).mkdir()
        (p.root / folder / "d.ts").write_text("x\n")
        (p.root / folder / "PRECEDENT.md").write_text("".join(
            f"## d.ts\n\n### §k{i} — k\n- Decision: {'d' * 60}\n\n" for i in range(blocks)))
        text = p.event("Read", {"file_path": str(p.root / folder / "d.ts")})
        return [bool(text), len(text) < 10000]
    return case


def confirmed_format(subject, tmp):
    """The user confirms another record file and labels for a new rail: [saved for both hosts, the hook reads that file]"""
    p = Project(subject, tmp)
    (p.root / "src/PRECEDENT.md").unlink()
    (p.root / "src/WHY.md").write_text("## a.ts\n\n### §why — why\n- 결정: 유지.\n")
    subprocess.run([sys.executable, str(subject / "skills/build/scripts/install-hooks.py"), "--project", str(p.root),
                    "--host", "both", "--record-file", "WHY.md", "--field-labels", "결정,금지"], capture_output=True)
    saved = []
    for host in ("claude", "codex"):
        path = p.root / f".{host}" / "context-rail.json"
        saved.append(json.loads(path.read_text()).get("recordFile") if path.exists() else None)
    return [saved == ["WHY.md", "WHY.md"], "§why" in p.bash("cat src/a.ts")]


def long_paths(subject, tmp):
    """One patch edits three files under long paths, each with 400 sections: [under 10,000 characters, the end arrives]"""
    p = Project(subject, tmp)
    (p.root / ".claude/context-rail.json").write_text('{"bodyCap": 7000}')
    lines = []
    for i in range(3):
        folder = p.root / f"{i}{'x' * 190}" / ("y" * 190) / ("z" * 190)
        folder.mkdir(parents=True)
        (folder / "d.ts").write_text("x\n")
        (folder / "PRECEDENT.md").write_text("".join(
            f"## d.ts\n\n### §k{n} — k\n- Decision: {'d' * 60}\n\n" for n in range(400)))
        lines.append(f"*** Update File: {(folder / 'd.ts').relative_to(p.root)}\n@@\n-x\n+y\n")
    text = p.event("apply_patch", {"command": "*** Begin Patch\n" + "".join(lines) + "*** End Patch"})
    return [len(text) < 10000, text.endswith("called for it.")]


def same_as_the_note_run(subject, tmp):
    """Does this hook give the files of ../precedent-note-0.4.0-r2/ the text that its hook gave them?"""
    files = ["src/auth/token.mjs", "src/head/icons.mjs", "src/layout/shell.css", "src/tabs/tab-keys.mjs", "scripts/check.sh"]
    given = []
    for i, hook in enumerate((subject / "skills/build/assets/precedent-context.py",
                              HERE / "inputs/precedent-context-note-run.py")):
        root = tmp / str(i) / "workbench"
        shutil.copytree(HERE / "inputs/fixture", root)
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        given.append([subprocess.run([sys.executable, str(hook)], capture_output=True, text=True, cwd=root, input=json.dumps(
            {"hook_event_name": "PostToolUse", "session_id": f"{subject.name}-{tmp.name}-{i}", "cwd": str(root),
             "tool_name": tool, "tool_input": {"file_path": str(root / f)}})).stdout for f in files for tool in ("Read", "Edit")])
    return given[0] == given[1] and all(given[1])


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
    ("K17", "a nearer record appears and goes away, a read after each → [first, nearer, first again]", nearer_and_back,
     [True, True, False], [True, True, True]),
    ("K18", "a record too long to fit, under a folder named `{id}` → [arrives, under 10,000 characters]",
     long_record("{id}", 200), [False, True], [True, True]),
    ("K19", "a record with 400 sections of one file → [arrives, under 10,000 characters]", long_record("many", 400),
     [True, False], [True, True]),
    ("K20", "a new rail with a confirmed record file `WHY.md` → [saved for both hosts, the hook delivers it]",
     confirmed_format, [False, False], [True, True]),
    ("K21", "one patch over three files under long paths → [under 10,000 characters, the note's end arrives]", long_paths,
     [False, False], [True, True]),
    ("K22", "the files of `../precedent-note-0.4.0-r2/` get the text that its runs got", same_as_the_note_run, False, True),
    ("K13", "lint of a heading whose path is gone → exit", stale_path, 0, 1),
    ("K14", "resident size: CLAUDE.md shrinks more than a new, uncommitted src/AGENTS.md adds → exit", nested_growth, 0, 1),
    ("K15", "`--host both --check` when the hosts name different record files → exit", hosts_differ, 0, 1),
]
