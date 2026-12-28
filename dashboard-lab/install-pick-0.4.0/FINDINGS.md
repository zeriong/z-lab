# Findings — dashboard 0.4.0

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. ## Measured

- **D12–D14 — the installation that applies here is the one that runs.** 0.3.0 ran the status of another project's
  installation when that entry came first, and showed a plugin installed only for another project. 0.4.0 takes the inner
  project's, then the outer one's, then the user's.
- **D16, D18 — Codex tables with a comment or single quotes are read.** 0.3.0 showed nothing for them.
- **D15, D17 (controls)** agree. 7 of 7 cases as expected.

## Not measured

The line in a real Claude Code session; other TOML spellings.

## Decision (SPEC)

Every case as expected: **the candidate ships.**
