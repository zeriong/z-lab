# Findings — free-hands 0.8.0

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. Live runs: `live.json`, `runs/`.
Codex CLI 0.180.0, gpt-6.1-terra, low.

## Measured

- **H01–H03 — three commands that reached a protected branch are refused**: a grouped delete flag, a push from a linked
  worktree to the declared default branch, and a merge that lands on main because the switch before it failed.
- **H04, H06 — the ask guard no longer stands aside** for a budget question whose window has reset, nor for an owner that
  the goal only quotes. H05 (control): a running window's question still passes.
- **H07 — the hooks no longer write through a link planted in `.free-hands/`**; H08: replies older than the brief make the
  tally ask again; H09: two long items no longer share one estimate key.
- **H10, H11 (controls)** agree. 11 of 11 cases as expected.
- **L01 — Codex's asynchronous question tool is refused while a goal is open.** With 0.7.0's matcher the question was
  accepted in 2/2 runs, with 0.8.0's it was blocked by the hook in 2/2.

## Not measured

A whole goal under 0.8.0; how often an agent reaches for these commands on its own.

## Decision (SPEC)

Every case as expected and the live condition met: **the candidate ships.**
