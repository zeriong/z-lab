"""peer-coding 1.2.0 (before) and 1.3.0 (after): worktree-setup.sh when the worktree already has part of a directory."""
import subprocess


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=cwd, check=True,
                   capture_output=True)


def materialize(question):
    def case(subject, tmp):
        main, linked = tmp / "main tree", tmp / "worker tree"
        shared = main / ".claude/skills/shared"
        shared.mkdir(parents=True)
        git(main, "init", "-q")
        (shared / "SKILL.md").write_text("committed")
        (shared / "removed.md").write_text("committed")
        (main / ".gitignore").write_text(".claude/skills/personal/\n.claude-x-codex/\n")
        git(main, "add", "-A")
        git(main, "commit", "-qm", "init")
        (main / ".claude/skills/personal").mkdir()
        (main / ".claude/skills/personal/SKILL.md").write_text("ignored by git")
        (shared / "local.md").write_text("untracked")
        (shared / "SKILL.md").write_text("changed in the main tree")
        (main / ".claude-x-codex").mkdir()
        (main / ".claude-x-codex/context-manifest").write_text("copy .claude/skills\n")
        git(main, "worktree", "add", "-q", str(linked), "-b", "worker")
        (linked / ".claude/skills/shared/removed.md").unlink()
        for _ in range(2):
            subprocess.run(["bash", str(subject / "scripts/worktree-setup.sh"), str(linked)], cwd=main, check=True,
                           capture_output=True)
        return question(linked / ".claude/skills")
    return case


def branch_removed_and_links(question):
    def case(subject, tmp):
        main, linked, outside = tmp / "main tree", tmp / "worker tree", tmp / "outside"
        for name in ("gone/SKILL.md", "shared/SKILL.md"):
            (main / ".claude/skills" / name).parent.mkdir(parents=True, exist_ok=True)
            (main / ".claude/skills" / name).write_text("committed")
        git(main, "init", "-q")
        git(main, "add", "-A")
        git(main, "commit", "-qm", "init")
        git(main, "worktree", "add", "-q", str(linked), "-b", "worker")
        git(linked, "rm", "-rq", ".claude/skills")
        outside.mkdir()
        (linked / ".claude/skills").mkdir(parents=True)
        (linked / ".claude/skills/shared").symlink_to(outside)
        for name in ("gone", "shared"):
            (main / ".claude/skills" / name / "local.md").write_text("untracked")
        (main / ".claude-x-codex").mkdir()
        (main / ".claude-x-codex/context-manifest").write_text("copy .claude/skills/gone\ncopy .claude/skills/shared/local.md\n")
        subprocess.run(["bash", str(subject / "scripts/worktree-setup.sh"), str(linked)], cwd=main, check=True,
                       capture_output=True)
        return question(linked / ".claude/skills", outside)
    return case


def read_only(*args):
    """The script under macOS's sandbox with every file write refused: exit status 0 and some output"""
    def case(subject, tmp):
        git(tmp, "init", "-q")
        p = subprocess.run(["sandbox-exec", "-p", '(version 1)(allow default)(deny file-write*)(allow file-write* (literal '
                            '"/dev/null"))', "bash", str(subject / "scripts" / args[0]), *args[1:]], cwd=tmp,
                           capture_output=True, text=True)
        return p.returncode == 0 and bool(p.stdout.strip()) and "cannot create temp file" not in p.stderr
    return case


def held_check(pending):
    """The check of transport-standalone.md, "Held by budget", on a log with a session id: does it name a held child?"""
    def case(subject, tmp):
        text = (subject / "skills/run/references/transport-standalone.md").read_text()
        block = [b for b in text.split("```bash\n")[1:] if "held by budget" in b.split("```")[0]]
        if not block:
            return "no check"
        (tmp / "x.log").write_text("OpenAI Codex\nsession id: 11111111-2222\nuser\nsession id: 3333\n")
        folder = tmp / "xdg/because-i-needed/budget/pending"
        folder.mkdir(parents=True)
        if pending:
            (folder / "11111111-2222.json").write_text('{"open": true}')
        script = block[0].split("```")[0].replace("<log>", str(tmp / "x.log"))
        return "held by budget" in subprocess.run(["bash", "-c", script], capture_output=True, text=True, env={
            "PATH": "/usr/bin:/bin", "HOME": str(tmp), "XDG_CONFIG_HOME": str(tmp / "xdg")}).stdout
    return case


CASES = [
    ("S01", "a skill git ignores, beside committed skills, reaches the worktree",
     materialize(lambda d: (d / "personal/SKILL.md").exists()), False, True),
    ("S02", "an untracked file inside a committed skill reaches the worktree",
     materialize(lambda d: (d / "shared/local.md").exists()), False, True),
    ("S03", "a file the worktree has keeps the worktree's content (control)",
     materialize(lambda d: (d / "shared/SKILL.md").read_text()), "committed", "committed"),
    ("S04", "a committed file the worktree's branch dropped comes back (control)",
     materialize(lambda d: (d / "shared/removed.md").exists()), False, False),
    ("S05", "the branch removed a whole committed directory: its committed file comes back",
     branch_removed_and_links(lambda d, o: (d / "gone/SKILL.md").exists()), True, False),
    ("S06", "in the same directory, an untracked file reaches the worktree (control)",
     branch_removed_and_links(lambda d, o: (d / "gone/local.md").exists()), True, True),
    ("S07", "the worktree links a directory elsewhere: files written behind the link",
     branch_removed_and_links(lambda d, o: sorted(p.name for p in o.iterdir())), ["local.md"], []),
    ("S08", "`mode.sh status` works where no file may be written", read_only("mode.sh", "status"), False, True),
    ("S09", "`mode.sh status --json` works there", read_only("mode.sh", "status", "--json"), False, True),
    ("S10", "`context-audit.sh` works there", read_only("context-audit.sh"), False, True),
    ("S11", "the documented check on a child with an open budget question", held_check(True), "no check", True),
    ("S12", "the documented check on a child without one (control)", held_check(False), "no check", False),
]
