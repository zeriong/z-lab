# Findings — budget 0.2.0, round 3

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. Live runs: `live.json`, `runs/`. Codex CLI
0.180.0, gpt-6.1-terra, low.

## Measured

- **W20–W22 — a request with a particle or without spaces is understood on Codex:** "budget를 꺼 줘", "budget을 95로 바꿔줘",
  "budgetをoffにして", "把budget关掉". Each still allows only what it asks for.
- **W23 — the Claude Code module understood it already** (stand-in host): JavaScript's `\b` is ASCII.
- **W01–W19 as in round 2.**
- **L01 — real Codex sessions:** budget off when asked 0/2 on 0.1.1, 2/2 on 0.2.0; 예 through `codex exec resume` finished
  the first task in 2/2 on both.
- 23 of 23 cases as expected.

## Not measured

A live session with a Korean request; words the patterns do not know (the refusal then says what to type).

## Decision (SPEC)

Every case as expected and the live condition met: the candidate passes this round.

Codex then gave a prompt that let `off` pass unasked ("… and clear the terminal"). **The candidate that ships is
`../state-0.2.0-r4/`.**
