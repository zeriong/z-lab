# Findings — round 2: what else decides the director's model and effort

2026-12-29. Claude Code 2.1.358, macOS. Numbers: [`METRICS.md`](METRICS.md) (generated). 5/5 as documented; one run each.

## Measured

- **A main session on an older Sonnet takes the director along.** Main `claude-sonnet-5-5`: the director ran on 5.5, not on the newest 5.6
  (M01). From a main session of another family it ran on the newest (M02).
- **This is not new.** 1.5.0's `opus` directors followed an older Opus main session in the same way (M03). There the director also ran
  at the main session's `high`, because 1.5.0 set no effort.
- **A value in the Agent call replaces the definition's**: `effort: "low"` gave `low` (M04), `model: "haiku"` gave Haiku (M05). So the skills
  are right to forbid both.

## Consequence

The plugin cannot force the newest version here: the Agent call takes only aliases, and versioned ids are not written into plugins.
The two SKILL.md files now tell the main session to name the version and say what gets the newest (round 3).

## Not measured

Other providers, `availableModels` allowlists, and `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`, which the documentation says overrides definitions.
