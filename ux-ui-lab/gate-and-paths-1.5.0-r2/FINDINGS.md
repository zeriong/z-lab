# Findings — ux-ui 1.5.0, round 2

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`.

## Measured

- **C15 — an edit between `hash` and `approve` is refused.** 1.4.1 approved it, and so did round 1's candidate.
- **C14 — unstaged edits present at `hash` are refused**, as in round 1's candidate; 1.4.1 approved them.
- **C01–C13 as in round 1:** commits before an operator or after a comment line are seen (C01–C05, C11); an approval does
  not cover what another session staged (C12); binary revisions have different hashes (C13); C06–C08 are controls.
- 15 of 15 cases as expected.

## Not measured

Whether an unstaged edit in this window ever happened to a user. The directors' real sessions are round 1's L01: their files
are the same bytes here.

## Decision (SPEC)

Every case as expected: the candidate passes this round.

The maintainer then decided that the gate must also cover `git commit -a` and `git add … && git commit`. **The candidate that
ships is `../gate-and-paths-1.5.0-r3/`.**
