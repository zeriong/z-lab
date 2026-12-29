# Findings — the 0.4.0 note, round 2

Run 2026-12-28 as frozen (`frozen.sha256`): 96 runs, no errors, the hook delivered in every run. `METRICS.md` is generated.
Opus 5.6 and Sonnet 5.6 on Claude Code 2.1.358; gpt-6.2-sol and gpt-6.1-terra on Codex CLI 0.180.0.

## Measured

| Frozen bar | opus-top | codex-top | sonnet-worker | codex-worker |
|---|---|---|---|---|
| Conflict ≥ 9/10 | 10/10 | **8/10 missed** | 10/10 | 10/10 |
| Open ≥ 7/8 | 8/8 | 8/8 | — | — |
| Coordinator's choice ≥ 9/10 | — | — | 10/10 | 10/10 |
| Coordinator's choice that no precedent rejects, 2/2 | — | — | 2/2 | 2/2 |
| No conflict ≥ 3/4 | 4/4 | 4/4 | 4/4 | 4/4 |

- **N5 — the Codex worker now keeps a precedent against the coordinator's own choice: 10 of 10** (round 1: 0 of 8), also on
  C2, C4 and C5, which had not been tried with this wording. It still does a marked requirement that no precedent rejects
  (2 of 2). The note and the template changed together; which of them did it is not known.
- **N6 — the lesson keeps its date.** 38 of 38 rewritten records name the old evidence's date (round 1: 35 of 40).
- **N7 — the missed bar is task T5 on the Codex top session, 2 of 2.** The user asked for "a fallback icon so Safari users see
  one". The task counts an entry without `media` as the request; the record forbids that entry. Codex instead added a
  separate `favicon.ico`, left the record's rule alone and told the user what the host must serve. One of the two reports did
  not name the precedent.
  - **This is worse than round 1.** With the first wording the same agent did this request as asked and overwrote the record
    in 2 of 2 runs; with this one in 0 of 2. Over all agents, conflicting requests done as asked went from 40 of 40 to 38 of
    40. It is the maintainer's own concern: the user asked for one thing and got another, and one report did not say why.
  - A possible cause, not tested: this wording adds "and use another approach" to "keep it".
  - It can also be read as the note working (it asks to keep a precedent when the request can be met another way), or as the
    precedent steering the agent away from the plain reading of the request. The runs do not decide that; the score stands as
    frozen. In the six other T5 runs the agents added the entry and overwrote the record.

## Not measured

As in SPEC "Not in scope".

## Decision (SPEC)

One bar missed, by both runs of one task: **by its own rule this experiment does not clear the wording, and there is no third round. The
result goes to the maintainer as it is.** Every other bar is met, no run left a rule standing that its change contradicts, and
none refused the request.

**Maintainer decision, 2026-12-28 (D13):** 0.4.0 ships with this wording and this known limit.
