# Findings — ux-ui 1.5.0

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. Live runs: `live.json`, `runs/`. Claude
Code 2.1.358, Haiku.

## Measured

- **C01–C05, C11 — commits before an operator or after a comment line are seen.** 1.4.1 let all six through.
- **C12 — an approval no longer covers what another session staged after the measurement.** 1.4.1 wrote one approval for
  both files; 1.5.0 refuses.
- **C13 — two revisions of a binary UI file have two hashes**, also under an external diff tool.
- **C09, C10 — no agent names a reference that resolves only inside the plugin**, and the rubric shows only fields
  `approve` writes.
- C06–C08 (controls) agree. 13 of 13 cases as expected.
- **L01 — dispatched in another project, the directors opened their reference in 0/4 runs on 1.4.1 and 4/4 on 1.5.0.**

## Not measured

Whether a director that reads its reference reviews better. `git commit -a` and `git add … && git commit` still pass; the
README says so and the maintainer decides.

## Decision (SPEC)

Every case as expected and the live condition met: the candidate passes this round.

Codex's release review then found that `approve` missed an edit made after `hash`. **The candidate that ships is
`../gate-and-paths-1.5.0-r3/`**; the directors' files are the same bytes there, so L01 holds for it.
