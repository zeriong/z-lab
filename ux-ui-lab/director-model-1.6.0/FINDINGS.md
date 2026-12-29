# Findings — art directors on Sonnet and Terra at `medium`

2026-12-29. Claude Code 2.1.358, Codex CLI 0.180.0, macOS. Numbers: [`METRICS.md`](METRICS.md) (generated). Raw: `runs/`.
13/13 cases came out as the SPEC expected.

## Measured

- **A plugin agent's `effort:` line works.** With the main session on Sonnet at `high`, both directors ran at `medium` (E01, E02);
  without the line they ran at the main session's `high` (E03, E04). So the line is needed although Sonnet's own default is
  `medium`. This replaces E6 of `claude-x-codex-lab/effort-flags-0.1.0` (Claude Code 2.1.283: no effort setting for subagents).
- **The model changed from Opus to Sonnet.** (A main session on an older Sonnet is an exception: `../director-model-1.6.0-r2/` M01.) 1.5.0's directors ran on `claude-opus-5-6` (E05, E06), 1.6.0's on
  `claude-sonnet-5-6`. From this Sonnet main session, 1.5.0's Opus directors ran at `medium` as well.
- **`CLAUDE_CODE_EFFORT_LEVEL` wins over the definition.** With `low` in the environment the director ran at `low` (E07).
- **The skills bring it about.** Both skills ran the resolver as `claude sonnet --effort medium`, passed no `model` and no `effort` in
  the Agent call, and got a Sonnet director at `medium` that opened the screenshot, quoted the banner and returned a verdict in the
  rubric's format (S01, S02).
- **A redirected `sonnet` alias stops the step** (S03): resolver exit 2, no director, and the user was told which variable to unset.
- **Codex: newest Terra at `medium` in all three runs.** Started directly, the documented command ran `gpt-6.1-terra` with
  `reasoning effort: medium` in its header, for both director bodies; both quoted the banner (X02, X03). A Codex main on Sol at `high`
  followed the adapter to the same model and effort (X01).
- **X01: the separate process started this time.** It failed inside the main's sandbox as in `latest-model-1.4.0` R01, and then ran
  through Codex's escalation route. The run header in `runs/X01/stream.jsonl` shows model and effort.

## Notes on the record

- X01's `started` field is empty and its table cells for model and effort show "–": the main started `codex exec` from a Python
  snippet, which `run.py` does not recognise. The values above are from the stream. X01's prompt did not ask for the banner.
- Codex 0.180.0 warns that `-c model_reasoning_effort` is deprecated in favour of `--effort`. It still took effect.
- Every resolver call of S01–S03 appears twice: the first, combined with a file listing, was refused by the permission check of the
  `acceptEdits` run.

## Not measured

- Whether Sonnet or Terra at `medium` finds as many defects as Opus did. The planted defects (UUID, pale text, small button) were
  named in S01, S02, X02 and X03, but there was no Opus run on the same capture and one run each. The choice is a maintainer decision.
- Cost and time of a full review loop; directors that measure through an MCP server; native mobile captures (S02 and X03 used a
  phone-sized web capture); other hosts' versions; how often a model follows the instruction not to pass `model` or `effort`.
