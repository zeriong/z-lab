# Findings — context-rail 0.4.0, hook, installer and lint

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. Live runs: `live.json`, `runs/`. Claude
Code 2.1.358, Haiku.

## Measured

- **K01, K02, K05, K11 — shell writes, every file of a patch and a moved file get the record reminder.** 0.3.1 gave it for
  none of the shell writes or the move, and only for the first file of a patch.
- **K04, L01 — after a compaction the record arrives again.** In a real session 0.3.1 delivered it on the first read and
  not after `/compact`; 0.4.0 delivered it both times, and not on an unchanged second read. One session per version.
- **K12, K16 — a block another agent overwrote arrives again, also when the old decision is restored.**
- **K06 — an edit in another repository without a rail no longer gets this project's record line.**
- **K07, K08 — an unmodified older hook is upgraded, a locally edited one is refused** (control).
- **K09, K13 — the lint counts uncommitted records and fails on names no hook delivers and on paths that are gone.**
- **K14, K15 — growth in one host's instructions and two hosts with different settings are failures**; 0.3.1's tools passed
  both.
- K03 (control) agrees. 16 of 16 cases as expected.

## Not measured

Delivery after a compaction on Codex, which has no such event here; whether agents follow a record better the second time.

## Decision (SPEC)

Every case as expected and the live condition met: the candidate passes this round.

Codex's release review then found four more defects. **The candidate that ships is `../hook-sweep-0.4.0-r3/`.**
