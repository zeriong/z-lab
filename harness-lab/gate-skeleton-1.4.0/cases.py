"""harness 1.3.0 (before) and 1.4.0 (after): the review-gate.sh skeleton of SKILL.md, run in a small repository."""
import re
import subprocess

FETCH = "export const Bad = () => { fetch('/api'); return null }\n"


class Repo:
    def __init__(self, subject, tmp):
        self.root = tmp
        text = (subject / "skills/build/SKILL.md").read_text()
        block = next(b for b in re.findall(r"```bash\n(.*?)```", text, re.S) if "Phase 4 output" in b)
        self.git("init", "-q", "-b", "main")
        (tmp / "src/components").mkdir(parents=True)
        self.write("gate.sh", block)
        self.commit("src/clean.ts", "export {}\n")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.git("checkout", "-q", "-b", "work")

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=self.root,
                       check=True, capture_output=True)

    def write(self, name, text):
        (self.root / name).write_text(text)

    def commit(self, name, text):
        self.write(name, text)
        self.git("add", "-A")
        self.git("commit", "-qm", name)

    def gate(self, *args):
        p = subprocess.run(["bash", "gate.sh", "--mode=refs-only", *args], cwd=self.root, capture_output=True, text=True)
        return p.returncode, p.stdout


def beside_a_commit(how):
    def case(subject, tmp):
        r = Repo(subject, tmp)
        if how == "unstaged":
            r.commit("src/components/page.tsx", "export {}\n")
            r.git("update-ref", "refs/remotes/origin/main", "HEAD")
        r.commit("src/clean.ts", "export const a = 1\n")
        r.write("src/components/page.tsx", FETCH)
        if how == "staged":
            r.git("add", "-A")
        return r.gate()[0]
    return case


def committed(subject, tmp):
    r = Repo(subject, tmp)
    r.commit("src/components/page.tsx", FETCH)
    return r.gate()[0]


def comments(subject, tmp):
    r = Repo(subject, tmp)
    r.write("src/long.ts", "const a = 1\n" * 270 + "  // note\n" * 5)
    r.git("add", "-A")
    return r.gate()[0]


def rule(name):
    def case(subject, tmp):
        r = Repo(subject, tmp)
        r.commit("src/components/page.tsx", FETCH)
        return r.gate(f"--rule={name}")[0]
    return case


def no_common_commit(subject, tmp):
    r = Repo(subject, tmp)
    r.git("checkout", "-q", "--orphan", "other")
    r.git("commit", "-qm", "unrelated history")
    return r.gate()[0]


def without_base(*args):
    def case(subject, tmp):
        r = Repo(subject, tmp)
        r.commit("src/components/page.tsx", FETCH)
        return r.gate("--base=origin/gone", *args)[0]
    return case


def empty_warning(subject, tmp):
    r = Repo(subject, tmp)
    r.git("remote", "add", "origin", ".")  # a fetch that works, so nothing is worth a warning
    r.commit("src/clean.ts", "export const a = 1\n")
    return any(line.strip() == "WARN:" for line in r.gate()[1].splitlines())


CASES = [
    ("G01", "a clean commit on the branch and an unstaged `fetch(` in a component → exit", beside_a_commit("unstaged"),
     0, 1),
    ("G02", "the same with the change staged → exit", beside_a_commit("staged"), 0, 1),
    ("G03", "the same with the file untracked → exit", beside_a_commit("untracked"), 0, 1),
    ("G04", "the violation committed on the branch (control) → exit", committed, 1, 1),
    ("G05", "270 code lines and 5 indented comment lines, cap 270 → exit", comments, 1, 0),
    ("G06", "`--rule=file-length-cap` with a layer violation → exit", rule("file-length-cap"), 1, 0),
    ("G07", "`--rule=typo` → exit", rule("typo"), 1, 2),
    ("G08", "no common commit with the base ref → exit", no_common_commit, 0, 2),
    ("G10", "the violation is committed and the base ref does not exist → exit", without_base(), 0, 2),
    ("G11", "`--rule='layer-separation file-length-cap'` with a layer violation → exit",
     rule("layer-separation file-length-cap"), 1, 2),
    ("G12", "as G10 with `--local`, which asks for uncommitted changes only → exit", without_base("--local"), 2, 0),
    ("G09", "no warnings, yet an empty `WARN:` line is printed", empty_warning, True, False),
]
