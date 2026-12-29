# harness 1.4.0 — the generated gate must not report OK for what it did not check

Frozen before running, 2026-12-28 (`frozen.sha256`).

## Why

The `review-gate.sh` skeleton of SKILL.md passed when it had checked nothing: with a commit on the branch it skipped
uncommitted changes, and without a common commit or an existing base it ended with OK. `--rule` did not select a rule.
The skeleton is taken out of each version's SKILL.md and run as it stands in a small repository.

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the release candidate; both hold
  only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected.
- The expected values in `cases.py` were fixed after a trial run on a scratch copy, so this record is a regression check
  of known defects and their fixes, not a prediction. Controls are cases where both versions must agree.

## Reading

The candidate ships when every case is as expected.

## Not in scope

A gate a real builder run generates from the new text; gates already generated in users' projects.
