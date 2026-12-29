# Findings — round 3: the skills as they ship

2026-12-29. Claude Code 2.1.358, macOS. Numbers: [`METRICS.md`](METRICS.md) (generated). One run each.

## Measured

- S01, S02 and S05: as in round 1. The director ran on the newest Sonnet at `medium`, opened the screenshot and returned a verdict; the Agent
  call carried no `model` and no `effort`. From an Opus main session (S05) there was no remark about versions.
- **S04, main session on Sonnet 5.5: the director ran on 5.5 at `medium`, and the report said so in substance**: that its own session is
  Sonnet 5.5, that the newest is 5.6, and that a session on the newest Sonnet or another family gets the newest director. It put the
  director's version as "I can't confirm" instead of naming 5.5.

## Note on the record

`METRICS.md` marks S04 as not as expected with no verdict. That is the runner's miss, left as it is: the main session started the director
in the background, so its reply arrived as a notification, and the runner looks for the verdict only in tool results. The reply is
complete in `runs/S04/row.json` (`final`): `VERDICT: CHANGES_REQUIRED` with the banner's word.

## Not measured

How often a main session on an older Sonnet makes the remark. Review quality, as in round 1.
