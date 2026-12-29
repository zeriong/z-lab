# context-rail 0.4.0 — when records arrive, and what the installer and the lint see

Frozen before running, 2026-12-28 (`frozen.sha256`).

## Why

A review of every plugin, with Codex as the second reviewer, found cases where a record did not arrive or the tools
reported less than there was: shell writes, patches over several files, moved files, a compaction, a block another agent
has overwritten or restored, records not yet committed, headings of files that are gone, growth in one host's
instructions hidden by the other's, and two hosts with different settings. The text of the note is not the subject here
(`../precedent-note-0.4.0/`).

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the release candidate; both hold
  only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected.
- The expected values in `cases.py` were fixed after a trial run on a scratch copy, so this record is a regression check
  of known defects and their fixes, not a prediction. Controls are cases where both versions must agree.

## Live runs

`live.py <scratch>`: L01, one real Claude Code session (Haiku) per version: read a file, read it again, `/compact`, read it
again, with the hook installed by that version's installer.

## Reading

The candidate ships when every case is as expected. In `live.py`, the record must arrive again after the compaction under `after`.

## Not in scope

Codex after a compaction; whether agents follow a record better the second time. `inputs/precedent-context-0.3.0.py` is the
hook 0.3.0 installed.
