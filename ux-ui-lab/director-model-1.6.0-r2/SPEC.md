# ux-ui 1.6.0, round 2 — what else decides the director's model and effort on Claude Code

Frozen before running, 2026-12-29 (`frozen.sha256`). Claude Code 2.1.358, macOS. Follows `../director-model-1.6.0/`, whose subjects and
`claude()` runner it uses unchanged.

## Why

Two claims had no run behind them. The skills say that a `model` or `effort` in the Agent call replaces the definition's (found by
Codex's review). And the Claude Code documentation (sub-agents, "Which version a model alias selects") says that a family alias runs on
the parent conversation's version when the parent is of the same family. Then a main session on an older Sonnet would get an older
director, against the decision that directors run the newest.

## Cases

Each dispatches the web director by name to read one file; main effort `high`.

| Case | Main session | Arm | Agent call | Expected from the documentation |
|---|---|---|---|---|
| M01 | `claude-sonnet-5-5` | after | no model, no effort | the main session's older Sonnet |
| M02 | `claude-opus-5-5` | after | no model, no effort | newest Sonnet (control: another family) |
| M03 | `claude-opus-5-5` | before | no model, no effort | the main session's older Opus: 1.5.0 had the same limit |
| M04 | `sonnet` | after | `effort: "low"` | Sonnet at `low` |
| M05 | `sonnet` | after | `model: "haiku"` | Haiku |

One run each: these are rules of the program, not choices of a model.
