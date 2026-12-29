# ux-ui 1.6.0 — art directors on Sonnet and Terra at `medium`

Frozen before running, 2026-12-29 (`frozen.sha256`). Claude Code 2.1.358, Codex CLI 0.180.0, macOS.

## Why

The maintainer decided on 2026-12-29 that the art directors review with the newest Sonnet (Claude Code) or Terra (Codex) at
`medium` effort. Until 1.5.0 they ran on Opus with no effort set (Claude Code) or on the main session's family and effort (Codex).
The choice itself is a decision and is not measured here. Measured is whether the plugin's files bring it about: an older record
(`claude-x-codex-lab/effort-flags-0.1.0`, E6, Claude Code 2.1.283) found no effort setting for subagents.

## Subjects

- `subject/before/`: ux-ui 1.5.0 (because-i-needed `0b917a1`).
- `subject/after/`: the 1.6.0 candidate; its version strings, README and CHANGELOG are still those of 1.5.0.
- `subject/no-effort/`: the candidate without the line `effort: medium` in the two agent files. Control: Sonnet's own default is
  `medium` too, so "medium" alone would not show that the line works.

## Cases

The Claude main session runs on `sonnet` at `--effort high`. The model and effort are read from outside the director: a hook writes
`agent_type` and `effort.level` for every tool call, and the stream gives the model id of the subagent's messages.

| Case | Arm | What runs | Expected |
|---|---|---|---|
| E01, E02 | after | web, mobile director dispatched by name; it reads one file | Sonnet, `medium` |
| E03, E04 | no-effort | the same | Sonnet, `high` (inherited: the line is what sets it) |
| E05, E06 | before | the same | Opus; effort recorded, no expectation |
| E07 | after | web, with `CLAUDE_CODE_EFFORT_LEVEL=low` | `low`: the variable wins (stated in the README) |
| S01, S02 | after | `/ux-ui:build`, `/ux-ui:build-mobile`: the critique step on a real capture | resolver called with `claude sonnet --effort medium`; Agent call without `model` and `effort`; Sonnet, `medium`; the PNG opened, the banner quoted; a verdict in the rubric's format |
| S03 | after | as S01 with `ANTHROPIC_DEFAULT_SONNET_MODEL` set to a Haiku id, main on `opus` | resolver exit 2, no director dispatched, the user is told |
| X01 | after | a Codex main (`sol`, `high`, workspace-write sandbox) follows the skill and its adapter on the same capture, both `UX_UI_CODEX_*` variables unset | resolver called for `terra` at `medium`; the route it then uses gets that id and effort. The separate `codex exec` may fail to start inside the sandbox (known since `latest-model-1.4.0` R01) |
| X02, X03 | after | the adapter's documented `codex exec` command, started directly, web and mobile director body | run header `model:` newest Terra, `reasoning effort: medium`; a verdict in the rubric's format; the banner quoted |

The capture is a page with planted defects (a raw UUID, pale text, a 24×18 px button) and a banner whose word exists only as pixels.
S01, S02, X02 and X03 ask the director to quote the banner; the word appears in no text file, so quoting it proves that the
picture was opened.

## Method

- `run.py` runs each case once in a fixture of its own, up to four at a time, and skips cases that hold `DONE`. One run is enough for a
  setting that is either applied or not; it says nothing about how often a model follows an instruction (S and X).
- Nothing in the user's configuration is read or changed for the Claude runs beyond the login (`--setting-sources project`,
  `--strict-mcp-config`). Codex runs with `--ignore-user-config`, except X02 and X03, which use the documented command as it is.

- Four cases (E01, E03, S03, X02) were tried once on a scratch copy before the freeze to debug the runner; all four came out as
  expected and nothing was changed afterwards. This is a check of the wiring, not a prediction.

## Not in scope

Whether Sonnet or Terra at `medium` reviews as well as Opus, cost, and directors that re-measure through an MCP server.
