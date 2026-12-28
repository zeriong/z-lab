# context-rail 0.4.0, round 2 — the hook and the installer after the release review

Frozen before running, 2026-12-28 (`frozen.sha256`). Follows `../hook-sweep-0.4.0/`, whose candidate was changed afterwards.

## Why

Codex's release review found four defects in the first candidate:

- the memory of what an agent was given was kept per record file, so after a nearer record had come and gone the first
  one was not given again;
- a record too long to fit was lost whole when its path held braces (`src/{id}/…`), and with hundreds of sections of one
  file the list of line ranges pushed the text over the 10,000-character limit;
- a new rail had no way to save another record file name or other labels that the user had confirmed, so the hook kept
  looking for `PRECEDENT.md`.

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the final release candidate; both
  hold only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected.
- K01–K16 repeat round 1; K17–K20 are new. The expected values were fixed after a trial run on a scratch copy: a
  regression check, not a prediction. Controls are cases where both versions must agree. For K20, 0.3.1 has no such option.
- The hook in `subject/after/` is the one that `../precedent-note-0.4.0-r2/` runs.

## Live runs

`live.py <scratch>` repeats round 1's L01: one real Claude Code session (Haiku) per version: read a file, read it again,
`/compact`, read it again.

## Reading

The candidate ships when every case is as expected. In `live.py`, the record must arrive again after the compaction under
`after`.

## Not in scope

As in round 1: Codex after a compaction; whether agents follow a record better the second time.
