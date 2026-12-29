# Improvement backlog



## Codex compatibility 1.3.0

- Evidence: [version analysis](v1.3.0/codex-compatibility.md).
- Observation: discovery alone did not translate host tool APIs, paths or hook delivery.
- Action: share core definitions, add host adapters and verify runtime behavior.
- Decision: preserve existing Claude semantics; do not replace panel models based on this smoke test.
- Remaining measurement: complete browser/mobile and broader project coverage; no claim yet.

## Codex setting parity 1.3.0

- Evidence and decisions: [version analysis](v1.3.0/codex-setting-parity.md).
- State: local implementation and the scoped verification are complete; no publication.
- Further measurements: broader end-to-end browser/device coverage and alternate-model dispatch; no quality equivalence claim.

## Codex re-review 1.3.0

- Evidence: [version findings](v1.3.0/codex-rereview.md) (U06–U08).
- Correction: apply the tested fixes while retaining shared host contracts.
- Remaining scope: platform/device matrices and model quality are not established by these scoped probes.

## Newest model per family 1.4.0

- Evidence: [version analysis](v1.4.0/latest-model.md) (R01, R02).
- Observation: the Codex default was the main session's model as is, so an older session kept its role on an older model.
- Action: resolve the newest of the family before each dispatch (plugin-platform-lab resolver).
- Decisions: see the version analysis (user decisions of 2026-09-30).

## Commit gate, approvals and references 1.5.0

- Evidence: [`../gate-and-paths-1.5.0/`](../gate-and-paths-1.5.0/) (C01–C13, L01) and
  [`../gate-and-paths-1.5.0-r2/`](../gate-and-paths-1.5.0-r2/) (C01–C15: `approve` repeats the check for unstaged edits) and
  [`../gate-and-paths-1.5.0-r3/`](../gate-and-paths-1.5.0-r3/) (C01–C34, what ships).
- Observation (plugin review with Codex, 2026-12-28): commits before an operator or after a comment line passed; an
  approval covered what another session had staged after the measurement; two binary revisions shared a hash; the
  directors could not open their references from another project (0/4).
- Action: 1.5.0 sees those commits, takes the measured hash in `approve`, hashes raw index entries and names references
  by the plugin's absolute path (4/4).
- **Maintainer decision, 2026-12-28:** `git commit -a` and `git add … && git commit` are gated too, with an exemption for
  specimens. 1.5.0 hashes the UI the commit would hold (C16–C27, C32–C34) and exempts paths that a committed `.gitattributes` marks
  `ux-ui-exempt` (C28–C31). This lab's Article 7 now rests on that mark instead of the route the gate used to miss.
- Open: files that the same call writes before staging, `$VAR` paths and other staging commands stay unseen (README).

## Art directors on Sonnet and Terra at `medium` 1.6.0

- **Maintainer decision, 2026-12-29:** both art directors review with the newest Sonnet (Claude Code) or Terra (Codex) at `medium`
  effort. Until 1.5.0: Opus, and on Codex the main session's family and effort. Read as one director per host, not two per render.
- Evidence that the files bring it about: [`../director-model-1.6.0/`](../director-model-1.6.0/) (E01–E07, S01–S03, X01–X03),
  [`-r2`](../director-model-1.6.0-r2/) (M01–M05) and [`-r3`](../director-model-1.6.0-r3/) (S01, S02, S04, S05, the text that ships).
- Known limit: a main session on an older Sonnet takes the director along (M01); the skill reports it (S04). It held for Opus before (M03).
- Not measured: review quality against Opus. To measure it, run both on the same captures with counted planted defects.
- Open: Codex 0.180.0 deprecates `-c model_reasoning_effort` in favour of `--effort`. The adapter keeps the old form, which still works
  and also runs on the older versions that the README allows (0.158.0 and later).
- Open (peer-coding, not this series): its CLAUDE.md and Claude Code host reference still say that subagents have no effort setting.
