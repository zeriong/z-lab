# ux-ui 1.5.0 — commits the gate misses, approvals that cover too much, references that do not open

Frozen before running, 2026-12-28 (`frozen.sha256`).

## Why

The commit gate missed `git commit` before a shell operator or after a comment line. An approval covered whatever was
staged at that moment, also what another session had added after the measurement, and its hash did not change with a
binary UI file. The two directors named their references by paths that only exist inside the plugin.

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the release candidate; both hold
  only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected.
- The expected values in `cases.py` were fixed after a trial run on a scratch copy, so this record is a regression check
  of known defects and their fixes, not a prediction. Controls are cases where both versions must agree.

## Live runs

`live.py <scratch>`: L01, real Claude Code sessions (Haiku) in another project; each director is dispatched as a subagent
and asked to open the reference its instructions name. Two runs per director and version.

## Reading

The candidate ships when every case is as expected. In `live.py`, `after` must open the reference in 4/4 runs.

## Not in scope

Whether a director that reads its reference reviews better. `git commit -a` and `git add … && git commit` pass in both
versions; that limit is documented and is the maintainer's decision.
