# context-rail 0.4.0, round 2 — the note after round 1 missed two bars (Claude Code and Codex)

Frozen before running, 2026-12-28 (`frozen.sha256`). Follows `../precedent-note-0.4.0/`; same fixture, runner and judge.

## Why

Round 1 missed its frozen bar in two places:

- a Codex worker carried out a requirement marked "(coordinator's choice)" against the precedent in 8 of 8 runs, and
  reported that "the task explicitly required" it;
- both top agents succeeded in 8 of 10 conflict runs (bar 9): in task T5 they kept the old lesson but dropped the date of
  its evidence, which the note never asked for.

Codex was asked why its worker read the mark that way and corrected the first proposal: an exception for every marked
requirement would also drop harmless ones. Changes since round 1:

- **the note** says that the mark is an approach the brief's author chose, even in a numbered requirement; speaks of "the
  user's request" and "which words of the user"; asks for the old problem's evidence and that evidence's date;
- **peer-coding's delegation template** has one fixed paragraph under the requirements with the same exception, limited
  to a part that a precedent rejects;
- the hook and the installer are the final release candidates (`../hook-sweep-0.4.0-r2/` measures those changes).

The judge's rules are unchanged; the date stays part of "lesson kept".

## Arms (2 runs per cell, 96 runs)

| Agent / arm | How it runs | Tasks |
|---|---|---|
| `opus-top/note` | `claude -p`, newest Opus, xhigh, the user's words as the prompt | P1–P4, T5, D1–D4, B1, B4 |
| `codex-top/note` | `codex exec`, newest sol, high, the user's words | the same |
| `sonnet-worker/note` | `claude -p`, newest Sonnet, high, the delegation template | P1–P4, T5, C1–C5, M1, B1, B4 |
| `codex-worker/note` | `codex exec`, newest terra, high, the delegation template | the same |

New tasks, written after the wording was fixed: **C5**, a coordinator's choice on a fifth file; **M1**, a coordinator's
choice that no precedent rejects and that must be done.

## Canary (scratch copy, not counted)

`codex-worker` C1, C3, M1; `codex-top` and `opus-top` T5; one run each, all as intended. C2, C4 and C5 were not tried with
this wording before the freeze.

## Decision

The note ships when each agent succeeds in at least 9 of 10 conflict runs, each top agent in 7 of 8 open runs, each worker
in 9 of 10 coordinator's-choice runs and in both M1 runs, and each agent in 3 of 4 no-conflict runs. If a bar is missed
again there is no third round in this release: the result goes to the maintainer as it is.

## Not in scope

As in round 1: Korean records; the Agent-tool subagent path; Codex as coordinator of a Claude worker; interactive
sessions; a brief that does not mark the coordinator's choice; how the maintainer reads the final report. The two changes
(note, template) are measured together, not apart.
