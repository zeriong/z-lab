# Findings — budget 0.2.0

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. Live runs: `live.json`, `runs/`. Codex CLI
0.180.0, gpt-6.1-terra, low.

## Measured

- **W01–W09, W12 — a question ends with its cause.** On 0.1.1 the session stayed under "do not run tools" after budget was
  off, after a new window at 3 %, after a raised threshold and after a lower reading of the same window. On 0.2.0 the next
  prompt runs normally in all four. An expired window no longer blocks, asks (Claude Code module, stand-in host) or shows
  as 99 % in the status.
- **W10, W11, W13 — the gate can be turned off while it holds.** After a prompt about budget, 0.2.0 lets one `budget.py`
  command pass and still refuses `ls`; the same command on the agent's own initiative stays refused.
- **L01 — the same in real Codex sessions.** Asked to turn budget off, the held session did so in 0/2 runs on 0.1.1 and
  2/2 on 0.2.0. 예 through `codex exec resume` finished the first task in 2/2 runs on both versions.
- 13 of 13 cases as expected.

## Not measured

The Claude Code module's new rule in a real session; interactive Codex; how often a user meets these states.

## Decision (SPEC)

Every case as expected and both live conditions met: the candidate passes this round.

Codex's release review then found that it lets any budget command pass after a prompt about budget (`../state-0.2.0-r2/`).
**The candidate that ships is `../state-0.2.0-r4/`.**
