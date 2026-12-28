# ux-ui 1.5.0, round 3 — UI that the committing call stages itself

Frozen before running, 2026-12-28 (`frozen.sha256`). Follows `../gate-and-paths-1.5.0-r2/`, whose candidate was changed
afterwards.

## Why

The gate looked at the index as it was before the call, so `git commit -am x` and `git add … && git commit` put unapproved UI
into a commit. The maintainer decided on 2026-12-28 that these are blocked too, and that this lab's specimens need an exemption,
because Article 7 used that route for them.

The final candidate builds a copy of the index with the UI files the call would add and hashes that. Paths that a committed
`.gitattributes` marks `ux-ui-exempt` are left out.

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the final release candidate; both
  hold only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected. New in this round:
  cases run six at a time, each in a folder of its own.
- The expected values were fixed after trial runs on scratch copies: a regression check, not a prediction. The first trial
  showed C16, C17 and C31 as unstable: the copy of the index had a new modification time, and git then took a same-size edit
  within the same second for unchanged. Codex's review of the candidate found the inputs of C32, C33 and C34. The candidate was
  fixed before this freeze and the trials repeated.
- C01–C15 repeat round 2. C16–C22 and C32 must be blocked, C23–C29, C33 and C34 must pass, C30 and C31 test the limits of
  the exemption. Every new case except C33 also fails when the gate changes the real index.
- The directors' files did not change, so round 1's live run L01 is not repeated.

## Reading

The candidate ships when every case is as expected.

## Not in scope

What the README lists as unseen: aliases, scripts, `$VAR` paths, other staging commands, a file that the same call writes before
staging it. A mode-only change (`git add --chmod`) is not UI. git before 2.40 has no exemption.
