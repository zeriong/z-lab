# Findings — context-rail 0.4.0, hook and installer, round 3

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`.

## Measured

- **K21 — a patch over three files under long paths stays under 10,000 characters and ends with the whole note.** 0.3.1 went
  over; so did round 2's candidate in the probe Codex wrote.
- **K22 — for the five files of `../precedent-note-0.4.0-r2/`, read or edited, this hook gives exactly the text that those
  runs got.** Their results hold for the shipped hook.
- **K01–K20 as in round 2.** 22 of 22 cases as expected.

## Not measured

As in round 2. Delivery after a real compaction is round 2's L01.

## Decision (SPEC)

Every case as expected: **the candidate ships.**
