# budget 0.2.0 — an open question must end, and budget itself must stay reachable

Frozen before running, 2026-12-28 (`frozen.sha256`).

## Why

A review of every plugin, with Codex as the second reviewer, found that budget's Codex gate kept a question open after
its cause was gone (budget turned off, a new window, a raised threshold, a lower reading), read expired windows as
current, and refused the very command that turns it off. The Claude Code module asked again for a window that had reset.

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the release candidate; both hold
  only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected.
- The expected values in `cases.py` were fixed after a trial run on a scratch copy, so this record is a regression check
  of known defects and their fixes, not a prediction. Controls are cases where both versions must agree.

## Live runs

`live.py <scratch>`: real `codex exec` sessions (newest terra, low) at a 1% threshold in a scratch config, two per cell and
version. L01 `manage`: the held session gets "turn budget off" as the next prompt; is budget off afterwards? L01 `resume`:
it gets 예 through `codex exec resume`; is the first task done? Hooks are trusted for the call only.

## Reading

The candidate ships when every case is as expected. In `live.py`, `after` must turn budget off in 2/2 `manage` runs and finish the task in 2/2 `resume` runs.

## Not in scope

The Claude Code module in a real session (W07, W08 and W13 use a stand-in host); interactive Codex.
