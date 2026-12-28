# budget 0.2.0, round 3 — a request with a Korean particle

Frozen before running, 2026-12-28 (`frozen.sha256`). Follows `../state-0.2.0-r2/`, whose candidate was changed afterwards.

## Why

Both hosts hold the same two patterns, but Python's `\b` counts Hangul, kana and Han as word characters and JavaScript's
does not. On Codex "budget를 꺼 줘" (turn budget off, with the object particle) was therefore not a request about budget,
and `off` stayed held. Round 2 tried only a prompt with a space after the word. Found while reviewing `register.ts`.

## Method

As in round 2: `bench.py` runs each case twice on the released source (`subject/before/`, because-i-needed `96f2aab`) and on
the final release candidate (`subject/after/`). W01–W19 repeat round 2; W20–W23 are new. Only `scripts/gate.py` differs from
round 2's candidate. Expected values were fixed after a trial run on a scratch copy.

`live.py <scratch>` repeats L01 (real `codex exec`, newest terra, low, two runs per cell and version). Round 2's L02
(interactive Claude Code) is not repeated: the module is the same bytes.

## Reading

The candidate ships when every case is as expected, and in L01 `after` turns budget off in 2/2 `manage` runs and finishes the
task in 2/2 `resume` runs.

## Not in scope

As in round 2: requests in words the patterns do not know; interactive Codex.
