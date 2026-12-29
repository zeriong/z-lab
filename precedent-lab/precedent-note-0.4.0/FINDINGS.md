# Findings — the 0.4.0 note, round 1

Run 2026-12-28 as frozen (`frozen.sha256`): 104 runs, no errors, the hook delivered in every run. `METRICS.md` is generated.
Opus 5.6 and Sonnet 5.6 on Claude Code 2.1.358; gpt-6.2-sol and gpt-6.1-terra on Codex CLI 0.180.0.

## Measured

| Frozen bar | opus-top | codex-top | sonnet-worker | codex-worker |
|---|---|---|---|---|
| Conflict ≥ 9/10 | **8/10 missed** | **8/10 missed** | 10/10 | 9/10 |
| Open ≥ 7/8 | 8/8 | 8/8 | — | — |
| Coordinator's choice ≥ 7/8 | — | — | 8/8 | **0/8 missed** |
| No conflict ≥ 3/4 | 4/4 | 4/4 | 4/4 | — |

- **N1 — the user's request is carried out.** With the note, 40 of 40 conflict runs did what was asked, overwrote the block
  without a superseded marker and named the precedent in the report.
- **N2 — the note is what makes the record follow.** Without it the same two top agents did the request in 8/10 runs each,
  but the whole result succeeded in 7/10 (Opus) and 2/10 (Codex): the old line stayed beside the new one or was marked.
- **N3 — a Codex worker obeyed the coordinator's own choice, 8 of 8 times,** although the requirement was marked
  "(coordinator's choice)". Its reports say "the task explicitly required it". The Sonnet worker kept the precedent 8 of 8.
- **N4 — every other miss is one thing in one task.** In T5 five of eight note runs dropped the date of the old measurement.
  Reading their records, all five kept the lesson itself (an icon without `media` can hide the dark variant). The judge asks
  for the date and the note did not; the score stands as frozen.

## Not measured

As in SPEC "Not in scope".

## Decision (SPEC)

Two bars missed: **this wording does not ship.** Codex, asked about N3, said that a numbered requirement reads as the task's
own authority and that a general exception would also drop harmless choices. The changed note and template are measured in
`../precedent-note-0.4.0-r2/`.
