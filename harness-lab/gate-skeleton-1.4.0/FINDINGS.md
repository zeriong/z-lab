# Findings — harness 1.4.0

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. ## Measured

- **G01–G03 — uncommitted changes are checked beside commits.** With a clean commit on the branch, 1.3.0's skeleton
  reported OK for an unstaged, a staged and an untracked violation; 1.4.0's fails on each.
- **G08, G10 — nothing checked is no longer OK.** Without a common commit or with a base ref that does not exist, 1.3.0
  exits 0; 1.4.0 exits 2. `--local` (G12) asks for the uncommitted changes only.
- **G06, G07, G11 — `--rule` selects one rule**; an unknown name or two names in one exit 2.
- **G05 — indented comment lines no longer count against the length cap**; G09: no empty `WARN:` line.
- G04 (control) agrees. 12 of 12 cases as expected.

## Not measured

A gate that a real builder run writes from the new text. Gates already in users' projects keep the old behavior until the
builder is run again.

## Decision (SPEC)

Every case as expected: **the candidate ships.**
