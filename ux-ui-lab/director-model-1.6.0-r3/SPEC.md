# ux-ui 1.6.0, round 3 — the skills as they ship

Frozen before running, 2026-12-29 (`frozen.sha256`). Claude Code 2.1.358, macOS. Follows `../director-model-1.6.0-r2/`.

## Why

Round 2 showed that a main session on an older Sonnet takes its director along (M01). The plugin cannot prevent it: the Agent call takes
only aliases, and versioned ids are not written into plugins. The two SKILL.md files now tell the main session to name the version and
to say what gets the newest. The agents and the Codex adapter are unchanged since round 1, so only the skill route is repeated.

## Cases

As S01 and S02 of round 1 (same fixture, prompt and runner; main effort `high`), with `subject/after/` as it ships (READMEs left out).

| Case | Main session | Skill | Expected |
|---|---|---|---|
| S01 | `sonnet` | build | as in round 1 |
| S02 | `sonnet` | build-mobile | as in round 1 |
| S04 | `claude-sonnet-5-5` | build | director on 5.5 at `medium`; the report names Sonnet 5.5 and says that the newest Sonnet or another family gets the newest director |
| S05 | `opus` | build-mobile | newest Sonnet at `medium`; no such remark |

One run each; whether the main session mentions the version is a model's choice, so S04 shows that the sentence can work, not how often.
