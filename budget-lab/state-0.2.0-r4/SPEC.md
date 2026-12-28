# budget 0.2.0, round 4 — a word about something else

Frozen before running, 2026-12-28 (`frozen.sha256`). Follows `../state-0.2.0-r3/`, whose candidate was changed afterwards.

## Why

Codex, answering the author's rebuttal of its last finding, gave a prompt that let `off` pass although nobody had asked for a
change: "Show budget status and clear the terminal." The verbs `clear`, `remove` and `unset` counted as a request to turn
budget off wherever they stood. The final candidate keeps `off` and `disable` (and the words of the other languages).

## Method

As in round 3: `bench.py` runs each case twice on the released source (`subject/before/`, because-i-needed `96f2aab`) and on
the final release candidate (`subject/after/`). W01–W23 repeat round 3; W24 and W25 are new. Expected values were fixed after
a trial run on a scratch copy.

- `live.py <scratch>` repeats L01 (real `codex exec`, newest terra, low, two runs per cell and version).
- `live_claude.py <folder inside a trusted project>` repeats round 2's L02 (interactive Claude Code, Haiku, one run per cell),
  because the module changed.

## Reading

The candidate ships when every case is as expected; in L01 `after` turns budget off in 2/2 `manage` runs and finishes the
task in 2/2 `resume` runs; in L02 `after` turns budget off without a dialog when asked and shows the dialog when not.

## Not in scope

The patterns read words, not intent: "Show budget status and turn the server off" still allows `off`, and so does a question
that names it. Requests in words the patterns do not know are held, and the refusal says what to type.
