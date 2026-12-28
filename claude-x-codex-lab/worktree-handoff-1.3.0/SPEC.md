# peer-coding 1.3.0 — what reaches a worker's worktree, and what comes back

Frozen before running, 2026-12-28 (`frozen.sha256`).

## Why

`worktree-setup.sh` skipped a whole directory when the worktree had one committed file of it, brought back files the branch
had removed and wrote through symlinks. Its scripts used heredocs, which bash 3.2 writes to a temporary file that a
read-only Codex sandbox refuses. A sandboxed Codex worker cannot commit, so merging its branch brought nothing. Codex
reported that a reviewer held by the budget plugin looks like a finished one.

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the release candidate; both hold
  only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected.
- The expected values in `cases.py` were fixed after a trial run on a scratch copy, so this record is a regression check
  of known defects and their fixes, not a prediction. Controls are cases where both versions must agree.

## Live runs

- `live.py <scratch>`: L01, one real Codex worker (newest terra, high) per version with that version's delegation template;
  then the merge as that version's Gate 2 describes it.
- `live_held.py <scratch>`: L02, reviewers held by budget 0.2.0 (`inputs/budget-0.2.0/`) at a 1% threshold in a scratch
  config, two on each host: what they leave, whether the check of transport-standalone.md names them, and what a resumed
  Codex reviewer returns.

## Reading

The candidate ships when every case is as expected. In L01 both files must reach the feature branch under `after`. In L02 the check must name 4/4 held reviewers
and the resumed Codex reviewers must report the planted defect in 2/2 runs.

## Not in scope

A full orchestration run; a coordinator following Gate 2's new steps; Orca. S08–S10 use macOS `sandbox-exec` with every
file write refused, not Codex's own sandbox.
