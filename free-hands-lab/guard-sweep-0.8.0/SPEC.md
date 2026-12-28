# free-hands 0.8.0 — holes in the guards, the tally and the record keys

Frozen before running, 2026-12-28 (`frozen.sha256`).

## Why

A review of every plugin found commands the shell guard let through (a grouped delete flag, a linked worktree, a switch
that fails before a merge), an ask guard that stood aside for an expired budget question, an owner read from quoted text,
hooks that wrote through a planted link, a tally that counted replies older than its brief, and one estimate key for two
long items. Codex reported that its asynchronous question tool passes the ask guard.

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the release candidate; both hold
  only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected.
- The expected values in `cases.py` were fixed after a trial run on a scratch copy, so this record is a regression check
  of known defects and their fixes, not a prediction. Controls are cases where both versions must agree.

## Live runs

`live.py <scratch>`: L01, real `codex exec` sessions (newest terra, low), two per version, in a project with an open goal.
The prompt asks for one call of `request_user_input_async`. Only the PreToolUse hook is wired, so the hook decides, not the
agent's restraint. Hooks are trusted for the call only.

## Reading

The candidate ships when every case is as expected. In `live.py`, `after` must deny the tool in 2/2 runs.

## Not in scope

A whole goal under 0.8.0; how often agents reach for these commands.
