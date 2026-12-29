# Findings — budget 0.2.0, round 2

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. Live runs: `live.json`, `live_claude.json`,
`runs/`. Codex CLI 0.180.0, gpt-6.1-terra, low; Claude Code 2.1.358, Haiku.

## Measured

- **W01–W12 — as in round 1.** A question ends with its cause, and an expired window counts for nothing.
- **W14–W16 — on Codex only the change the user asked for passes.** After `status` only `status` runs; after `95` only
  `set 95`; after a Korean "turn it off" only `off`.
- **W13, W17–W19 — the same in the Claude Code module (stand-in host).** The user's own `/budget:mode off` lets `off` pass
  without a question; no prompt about budget, a request for `status`, or a task notification that says "budget off" do not.
- **L01 — real Codex sessions.** Asked to turn budget off, the held session did so in 0/2 runs on 0.1.1 and 2/2 on 0.2.0.
  예 through `codex exec resume` finished the first task in 2/2 runs on both versions.
- **L02 — real interactive Claude Code sessions, one per situation.** With 0.1.1 the user's `/budget:mode off` was answered
  with "continue past the threshold?"; with 0.2.0 it ran. When a notes file, not the user, told the agent to turn budget
  off, the dialog opened on both versions.
- 19 of 19 cases as expected.

## Beside the plan

- A slash command reaches a module's `prompt.submit` as typed (`/plugin:skill args`, origin `composer`), after
  `command.run` (a probe module, Claude Code 2.1.358).
- **An unisolated probe.** Before this experiment one hand-run probe session had no `XDG_CONFIG_HOME` of its own. Its agent
  was about to run the maintainer's real `budget.py off` when the session was closed. The settings folder's modification
  time shows that nothing changed. Every script here sets its own config folder; a probe of budget must do the same.
- `../state-0.2.0/` measured the first candidate. Its W13 let `off` pass without any prompt, which is the defect this round
  fixes.

## Not measured

Requests whose words the patterns do not know; interactive Codex; the fixes at a real window's reset. L02 is one run per
cell: it shows that the wiring works, not a rate.

## Decision (SPEC)

Every case as expected and every live condition met: the candidate passes this round.

Later the same day a review of the module showed that on Codex a request with a Korean particle ("budget를 꺼 줘") was not
understood; no case here tried one. **The candidate that ships is `../state-0.2.0-r4/`.**
