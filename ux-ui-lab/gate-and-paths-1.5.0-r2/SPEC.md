# ux-ui 1.5.0, round 2 — an edit between the hash and the approval

Frozen before running, 2026-12-28 (`frozen.sha256`). Follows `../gate-and-paths-1.5.0/`, whose candidate was changed
afterwards.

## Why

Codex's release review found one gap in the first candidate: `hash` refused a staged UI file with unstaged edits, but
`approve` did not check again. A file edited after the hash was approved although the render showed something else.

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the final release candidate; both
  hold only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected.
- The expected values were fixed after a trial run on a scratch copy: a regression check, not a prediction. Controls are
  cases where both versions must agree.
- C01–C13 repeat round 1; C14 and C15 are new. The directors and the gate's `hook` path did not change, so round 1's live
  run L01 is not repeated.

## Reading

The candidate ships when every case is as expected.

## Not in scope

As in round 1: `git commit -a` and `git add … && git commit` pass in both versions; that is the maintainer's decision.
