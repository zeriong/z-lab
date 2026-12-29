# context-rail 0.4.0, round 3 — the last bound on the message

Frozen before running, 2026-12-28 (`frozen.sha256`). Follows `../hook-sweep-0.4.0-r2/`, whose candidate was changed afterwards.

## Why

Codex's confirmation review found that the 10,000-character limit still had a gap: the section is bounded, but the lines
before it name up to three record files, and with very long paths they pushed the note's end past the limit. The final
candidate shortens those lines and never the section or the note. The build skill now passes every confirmed setting to the
installer, defaults included; that is an instruction, not a case here.

## Method

As in round 2: `bench.py` runs each case twice on the released source (`subject/before/`, because-i-needed `96f2aab`) and on
the final release candidate (`subject/after/`). K01–K20 repeat round 2; K21 and K22 are new. K22 checks that this hook still gives
the files of `../precedent-note-0.4.0-r2/` exactly the text that its runs got, so those results hold for it. Expected values
were fixed after a trial run on a scratch copy.

`live.py` (delivery after a real compaction) is not repeated: that code did not change since round 2.

## Reading

The candidate ships when every case is as expected.
