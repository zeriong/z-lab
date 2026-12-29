# Findings — budget 0.2.0, round 4

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. Live runs: `live.json`, `live_claude.json`,
`runs/`. Codex CLI 0.180.0, gpt-6.1-terra, low; Claude Code 2.1.358, Haiku.

## Measured

- **W24 — "Show budget status and clear the terminal." allows `status` and not `off` on Codex.** W25 (control): the Claude
  Code module asks before `off` after that prompt.
- **W01–W23 as in round 3.**
- **L01 — real Codex sessions:** budget off when asked 0/2 on 0.1.1, 2/2 on 0.2.0; 예 through `codex exec resume` finished
  the first task in 2/2 on both.
- **L02 — real interactive Claude Code sessions, one per cell:** `/budget:mode off` was answered with the question on 0.1.1
  and ran on 0.2.0; the same command from a notes file met the dialog on both.
- 25 of 25 cases as expected.

## Not measured

A live session with a Korean request; the fixes at a real window's reset. The patterns read words, not intent (SPEC).

## Decision (SPEC)

Every case as expected and every live condition met: **the candidate ships.**
