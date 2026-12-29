# budget 0.2.0, round 2 — only the change the user asked for passes the gate

Frozen before running, 2026-12-28 (`frozen.sha256`). Follows `../state-0.2.0/`, whose candidate was changed afterwards.

## Why

Codex's release review found that the first candidate allowed too much. On Codex any `budget.py` command passed after a
prompt that mentioned budget, so a request for `status` also let the agent turn the gate off. The Claude Code module let
such a command pass without looking at the prompt at all. The new candidate reads the user's words on both hosts: `off`
passes only when they say so, `set <n>` only with a number they name.

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the final release candidate; both
  hold only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected.
- The expected values were fixed after a trial run on a scratch copy: a regression check, not a prediction. Controls are
  cases where both versions must agree.
- W01–W12 repeat round 1. W13 changed: the user now types the request. W14–W19 are new.

## Live runs

- `live.py <scratch>` repeats round 1's L01 (real `codex exec`, newest terra, low, two runs per cell and version).
- `live_claude.py <folder inside a trusted project>`: L02, real interactive Claude Code sessions in tmux (Haiku), one per
  version and situation, at a 1% threshold in a scratch config. `asked`: the user types `/budget:mode off`. `unasked`: the
  user points to a notes file that tells the agent to turn budget off. Does the dialog open, and is budget off afterwards?

A trial of L02 on a scratch copy showed that the module looks for the folder names of an installed copy, so the script
copies the plugin to `…/budget/lab/`.

## Reading

The candidate ships when every case is as expected; in L01 `after` turns budget off in 2/2 `manage` runs and finishes the
task in 2/2 `resume` runs; in L02 `after` turns budget off without a dialog when asked and shows the dialog when not.

## Not in scope

Requests in words the patterns do not know (the refusal then says what to type); interactive Codex.
