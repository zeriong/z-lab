"""ux-ui 1.4.1 (before) and 1.5.0 (after): commit commands the gate sees, and the fields the rubric names."""
import json
import re
import subprocess


def gate(command):
    def case(subject, tmp):
        subprocess.run(["git", "init", "-q", str(tmp)], check=True)
        (tmp / "screen.html").write_text("<main>x</main>")
        subprocess.run(["git", "add", "screen.html"], cwd=tmp, check=True)
        payload = json.dumps({"cwd": str(tmp), "tool_input": {"command": command}})
        return subprocess.run(["bash", str(subject / "scripts/ui-commit-gate.sh")], cwd=tmp, input=payload, text=True,
                              capture_output=True).returncode
    return case


def gate_sh(subject, tmp, *args):
    return subprocess.run(["bash", str(subject / "scripts/ui-commit-gate.sh"), *args], cwd=tmp, capture_output=True, text=True)


def stage(tmp, name, data):
    (tmp / name).write_bytes(data)
    subprocess.run(["git", "add", name], cwd=tmp, check=True)


HEREDOC = "git add -A && git commit -m \"$(cat <<'EOF'\nfix: it's done\n\nWhy: it broke\nEOF\n)\""


def commit_call(command, approve=False, exempt=None, product=False, stage_first=False):
    """Exit of the gate for a call in a repository with one commit, `src/a.tsx` and `api.py` edited and nothing staged.
    approve: a.tsx is staged, hashed and approved first. exempt: a.tsx is exempt, "committed" or only "written".
    product: another UI file, never measured, is in the working tree too. stage_first: a.tsx is staged, not approved."""
    def case(subject, tmp):
        def git(*args):
            subprocess.run(["git", "-c", "user.name=lab", "-c", "user.email=lab@example.com", *args], cwd=tmp, check=True)
        git("init", "-q")
        (tmp / "src").mkdir()
        (tmp / "src/a.tsx").write_text("one")
        (tmp / "api.py").write_text("x = 1")
        if exempt == "committed":
            (tmp / ".gitattributes").write_text("src/a.tsx ux-ui-exempt\n")
        git("add", "-A")
        git("commit", "-qm", "init")
        if exempt == "written":
            (tmp / ".gitattributes").write_text("src/a.tsx ux-ui-exempt\n")
        (tmp / "src/a.tsx").write_text("two")
        (tmp / "api.py").write_text("x = 2")
        if approve:
            git("add", "src/a.tsx")
            gate_sh(subject, tmp, "approve", "f", "dir", gate_sh(subject, tmp, "hash").stdout.strip())
        if stage_first:
            git("add", "src/a.tsx")
        if product:
            (tmp / "src/b.tsx").write_text("never measured")
        index = (tmp / ".git/index").read_bytes()
        payload = json.dumps({"cwd": str(tmp), "tool_input": {"command": command}})
        code = subprocess.run(["bash", str(subject / "scripts/ui-commit-gate.sh")], cwd=tmp, input=payload, text=True,
                              capture_output=True).returncode
        return code if (tmp / ".git/index").read_bytes() == index else "the gate changed the index"
    return case


def deleted_after_staging(subject, tmp):
    """A new UI file is staged and then deleted from disk; the call commits a backend file with `git commit -am x`."""
    def git(*args):
        subprocess.run(["git", "-c", "user.name=lab", "-c", "user.email=lab@example.com", *args], cwd=tmp, check=True)
    git("init", "-q")
    (tmp / "api.py").write_text("x = 1")
    git("add", "-A")
    git("commit", "-qm", "init")
    stage(tmp, "gone.tsx", b"never committed")
    (tmp / "gone.tsx").unlink()
    (tmp / "api.py").write_text("x = 2")
    payload = json.dumps({"cwd": str(tmp), "tool_input": {"command": "git commit -am x"}})
    return subprocess.run(["bash", str(subject / "scripts/ui-commit-gate.sh")], cwd=tmp, input=payload, text=True,
                          capture_output=True).returncode


def someone_else_staged(subject, tmp):
    """Measure a.tsx; another session stages b.tsx; approve: did it write an approval for both?"""
    subprocess.run(["git", "init", "-q", str(tmp)], check=True)
    stage(tmp, "a.tsx", b"measured")
    measured = gate_sh(subject, tmp, "hash").stdout.strip()
    stage(tmp, "b.tsx", b"never measured")
    gate_sh(subject, tmp, "approve", "f", "dir", measured)
    return (tmp / ".ux-ui/approvals").exists()


def dirty(when):
    """A staged UI file is edited again, unstaged, before `hash` or between `hash` and `approve`: is it approved?"""
    def case(subject, tmp):
        subprocess.run(["git", "init", "-q", str(tmp)], check=True)
        stage(tmp, "a.tsx", b"staged")
        clean = gate_sh(subject, tmp, "hash").stdout.strip()
        (tmp / "a.tsx").write_bytes(b"what the render showed")
        measured = gate_sh(subject, tmp, "hash").stdout.strip() if when == "before hash" else clean
        gate_sh(subject, tmp, "approve", "f", "dir", measured)
        return (tmp / ".ux-ui/approvals").exists()
    return case


def binary_revisions(subject, tmp):
    """Two revisions of a binary UI file under the user's `diff.external`: do they share one hash?"""
    subprocess.run(["git", "init", "-q", str(tmp)], check=True)
    subprocess.run(["git", "config", "diff.external", "true"], cwd=tmp, check=True)
    seen = []
    for data in (b"\x00\x01one", b"\x00\x01two"):
        stage(tmp, "s.storyboard", data)
        seen.append(gate_sh(subject, tmp, "hash").stdout.strip())
    return seen[0] == seen[1]


def rubric_fields(subject, tmp):
    """Fields of the APPROVED artifact the rubric shows that `approve` does not write."""
    subprocess.run(["git", "init", "-q", str(tmp)], check=True)
    (tmp / "screen.html").write_text("<main>x</main>")
    subprocess.run(["git", "add", "screen.html"], cwd=tmp, check=True)
    gate_sh(subject, tmp, "approve", "f", "dir", gate_sh(subject, tmp, "hash").stdout.strip())
    written = {key for path in tmp.rglob("*.json") if ".git" not in path.parts for key in json.loads(path.read_text())}
    text = (subject / "skills/build/references/review-rubric.md").read_text()
    shown = {key for block in re.findall(r"```json\n(.*?)```", text, re.S) for key in re.findall(r'^\s*"(\w+)":', block, re.M)}
    return sorted(shown - written) if written else "approve wrote nothing"


def bare_paths(subject, tmp):
    """Reference paths in the agents that only resolve from the plugin root."""
    return sum(len(re.findall(r"`skills/", p.read_text())) for p in (subject / "agents").glob("*.md"))


CASES = [
    ("C01", "staged UI change, `git commit;` → gate exit (2 blocks)", gate("git commit;"), 0, 2),
    ("C02", "`git commit&&true`", gate("git commit&&true"), 0, 2),
    ("C03", "`(git commit)`", gate("(git commit)"), 0, 2),
    ("C04", "`git commit>log`", gate("git commit>log"), 0, 2),
    ("C05", "`git commit|cat`", gate("git commit|cat"), 0, 2),
    ("C06", "`git commit -m x` (control)", gate("git commit -m x"), 2, 2),
    ("C07", "`git commit-tree HEAD` (control)", gate("git commit-tree HEAD"), 0, 0),
    ("C08", "`git log --grep commit;` (control)", gate("git log --grep commit;"), 0, 0),
    ("C11", "`git status # here`, newline, `git commit -m x`", gate("git status # here\ngit commit -m x"), 0, 2),
    ("C12", "another session stages a UI file between measuring and approving → approval written", someone_else_staged,
     True, False),
    ("C13", "two revisions of a binary UI file, with an external diff tool configured, share one hash", binary_revisions,
     True, False),
    ("C14", "a staged UI file has unstaged edits when it is hashed → approval written", dirty("before hash"), True, False),
    ("C15", "it gets them between the hash and the approval → approval written", dirty("after hash"), True, False),
    ("C16", "a tracked UI file is edited, not staged: `git commit -am x`", commit_call("git commit -am x"), 0, 2),
    ("C17", "`git add src/a.tsx && git commit -m x`", commit_call("git add src/a.tsx && git commit -m x"), 0, 2),
    ("C18", "`git add -A 2>/dev/null && git commit -m x`", commit_call("git add -A 2>/dev/null && git commit -m x"), 0, 2),
    ("C19", "`git commit -m x src/a.tsx`", commit_call("git commit -m x src/a.tsx"), 0, 2),
    ("C20", "`git add -A && git commit` with the message in a heredoc", commit_call(HEREDOC), 0, 2),
    ("C21", "`cd src && git add . && git commit -m x`", commit_call("cd src && git add . && git commit -m x"), 0, 2),
    ("C22", "approved UI, and another UI file: `git add -A && git commit -m x`",
     commit_call("git add -A && git commit -m x", approve=True, product=True), 0, 2),
    ("C23", "approved UI: `git add -A && git commit -m x`", commit_call("git add -A && git commit -m x", approve=True), 0, 0),
    ("C24", "approved UI: `git commit -am x`", commit_call("git commit -am x", approve=True), 0, 0),
    ("C25", "no UI: `git add api.py && git commit -m x`", commit_call("git add api.py && git commit -m x"), 0, 0),
    ("C26", "no UI: `git commit -m x api.py`", commit_call("git commit -m x api.py"), 0, 0),
    ("C27", "nothing staged, the message is `-a`: `git commit -m -a`", commit_call("git commit -m -a"), 0, 0),
    ("C28", "exempt UI: `git add -A && git commit -m x`", commit_call("git add -A && git commit -m x", exempt="committed"), 0, 0),
    ("C29", "exempt UI, staged and never approved: `git commit -m x`",
     commit_call("git commit -m x", exempt="committed", stage_first=True), 2, 0),
    ("C30", "exempt UI and other UI: `git add -A && git commit -m x`",
     commit_call("git add -A && git commit -m x", exempt="committed", product=True), 0, 2),
    ("C31", "the exemption is written, not committed: `git add -A && git commit -m x`",
     commit_call("git add -A && git commit -m x", exempt="written"), 0, 2),
    ("C32", "a line continuation: `git add \\`, newline, `src/a.tsx && git commit -m x`",
     commit_call("git add \\\n  src/a.tsx && git commit -m x"), 0, 2),
    ("C33", "no UI: a staged UI file was deleted again, `git commit -am x`", deleted_after_staging, 2, 0),
    ("C34", "a dry run stages nothing: `git add -n . && git commit -m x`", commit_call("git add -n . && git commit -m x"), 0, 0),
    ("C09", "reference paths in the two agents that resolve only from the plugin root", bare_paths, 4, 0),
    ("C10", "fields the rubric shows in the approval file that `approve` does not write", rubric_fields,
     ["lighthouse", "measuredCells", "remainingMinors"], []),
]
