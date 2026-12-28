# Findings — context-rail 0.4.0, hook and installer, round 2

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. Live run: `live.json`. Claude Code 2.1.358,
Haiku.

## Measured

- **K17 — a record that governs again arrives again.** After a nearer record came and went, 0.3.1 stayed silent.
- **K18, K19 — a record too long to fit arrives, under 10,000 characters.** Under a folder named `{id}` 0.3.1 gave nothing at
  all; with 400 sections of one file its text went over the limit, where Claude Code shows only a preview.
- **K20 — a confirmed record file name and labels are saved for both hosts, and the hook then reads that file.** 0.3.1 had no
  option for it.
- **K01–K16 as in round 1.**
- **L01 — the record arrives again after a real `/compact`:** no on 0.3.1, yes on 0.4.0 (one session each).
- 20 of 20 cases as expected.

## Not measured

Codex after a compaction; whether agents follow a record better the second time.

## Decision (SPEC)

Every case as expected and the live condition met: the candidate passes this round.

Codex's confirmation review then found one more way past the 10,000 characters. **The candidate that ships is
`../hook-sweep-0.4.0-r3/`**; L01 is not repeated there, that code did not change.
