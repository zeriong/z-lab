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
    ("C09", "reference paths in the two agents that resolve only from the plugin root", bare_paths, 4, 0),
    ("C10", "fields the rubric shows in the approval file that `approve` does not write", rubric_fields,
     ["lighthouse", "measuredCells", "remainingMinors"], []),
]
