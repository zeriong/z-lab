#!/usr/bin/env python3
"""A real Codex worker (terra, high) in a linked worktree, given each version's delegation template: does its work reach
the feature branch? usage: live.py <scratch>. One run per arm. `before` merges as 1.2.0's Gate 2 says (merge on pass);
`after` first commits the task's files, as 1.3.0's step 4 says."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
FILL = {"Scope": "Files you may change: src/slug.mjs, src/slug.test.mjs\nDo not change: anything else",
        "Requirements": "1. Create src/slug.mjs exporting slug(text): lower case, runs of other characters become one `-`, "
                        "no `-` at either end.\n2. Create src/slug.test.mjs with node:test covering it.",
        "Context": "A small helper library needs a slug function.", "Project context": "Read before starting: README.md",
        "Constraints": "No dependencies.", "Done when": "`node --test src/` passes."}


def template(arm):
    text = (HERE / "subject" / arm / "skills/run/references/templates.md").read_text()
    block = next(b for b in re.findall(r"```(?:markdown|md)?\n(.*?)```", text, re.S) if b.lstrip().startswith("# Task"))
    keep = "\n".join(line for line in block.splitlines() if line.startswith("Leave your changes uncommitted"))
    parts = re.split(r"(?m)^(## .+)$", block)
    out = ["# Task 1: slug helper"]
    for head, body in zip(parts[1::2], parts[2::2]):
        name = head[3:].strip()
        body = FILL.get(name, body.strip())
        out += [head, body + (f"\n{keep}" if name == "Scope" and keep else "")]
    return "\n".join(out)


def run(arm, scratch):
    repo, tree = scratch / arm / "main", scratch / arm / "wt"
    (repo / "src").mkdir(parents=True)
    git = lambda cwd, *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a], cwd=cwd,
                                         capture_output=True, text=True)
    (repo / "README.md").write_text("Small helpers, one per file in src/. ES modules, node:test.\n")
    git(repo, "init", "-q", "-b", "feature")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "init")
    git(repo, "worktree", "add", "-q", str(tree), "-b", "cxc/f/1")
    prompt = template(arm)
    runs = HERE / "runs"
    runs.mkdir(exist_ok=True)
    (runs / f"{arm}-prompt.md").write_text(prompt)
    model = subprocess.run([sys.executable, HERE / "latest-model.py", "codex", "terra", "--effort", "high"],
                           capture_output=True, text=True, check=True).stdout.strip()
    with open(runs / f"{arm}.log", "w") as log:
        subprocess.run(["codex", "exec", "-m", model, "-c", "model_reasoning_effort=high", "-C", str(tree), "-s",
                        "workspace-write", "-c", 'project_doc_fallback_filenames=["CLAUDE.md"]', "-o",
                        str(runs / f"{arm}-return.md"), prompt], stdin=subprocess.DEVNULL, stdout=log,
                       stderr=subprocess.STDOUT, timeout=600, env={**os.environ, "CXC_MODE": "off"})
    row = {"arm": arm, "model": model, "commits_by_worker": len(git(tree, "log", "--format=%h", "feature..").stdout.split()),
           "uncommitted": git(tree, "status", "--porcelain", "-uall").stdout.split("\n")[:-1]}
    if arm == "after":
        git(tree, "add", "src/slug.mjs", "src/slug.test.mjs")
        git(tree, "commit", "-qm", "task 1")
    row["merge"] = git(repo, "merge", "--no-edit", "cxc/f/1").stdout.strip().splitlines()[:1]
    row["files_on_feature"] = sorted(p.name for p in (repo / "src").glob("*"))
    row["codex"] = subprocess.run(["codex", "--version"], capture_output=True, text=True).stdout.strip()
    return row


def main(scratch):
    with ThreadPoolExecutor(2) as pool:
        rows = list(pool.map(lambda arm: run(arm, scratch), ("before", "after")))
    (HERE / "live.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(json.dumps(r))


main(Path(sys.argv[1]).resolve())
