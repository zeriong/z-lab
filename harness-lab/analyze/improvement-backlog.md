# Improvement backlog



## Codex compatibility 1.2.0

- Evidence: [version analysis](v1.2.0/codex-compatibility.md).
- Observation: discovery alone did not translate host tool APIs, paths or hook delivery.
- Action: share core definitions, add host adapters and verify runtime behavior.
- Decision: preserve existing Claude semantics; do not replace panel models based on this smoke test.
- Remaining measurement: complete browser/mobile and broader project coverage; no claim yet.

## Codex setting parity 1.2.0

- Evidence and decisions: [version analysis](v1.2.0/codex-setting-parity.md).
- State: local implementation and the scoped verification are complete; no publication.
- Further measurements: broader end-to-end browser/device coverage and alternate-model dispatch; no quality equivalence claim.

## Codex re-review 1.2.0

- Evidence: [version findings](v1.2.0/codex-rereview.md) (H08).
- Correction: apply the tested fixes while retaining shared host contracts.
- Remaining scope: platform/device matrices and model quality are not established by these scoped probes.

## Newest model per family 1.3.0

- Evidence: [version analysis](v1.3.0/latest-model.md) (M01, M02).
- Observation: the Codex default was the main session's model as is, so an older session kept its role on an older model.
- Action: resolve the newest of the family before each dispatch (plugin-platform-lab resolver).
- Decisions: see the version analysis (user decisions of 2026-09-30).

## Gate skeleton 1.4.0

- Evidence: [`../gate-skeleton-1.4.0/`](../gate-skeleton-1.4.0/) (G01–G12).
- Observation (plugin review with Codex, 2026-12-28): the generated gate reported OK for uncommitted changes beside a
  commit, without a common commit and without the base ref; `--rule` did not select a rule.
- Action: check commits and uncommitted changes, exit 2 when git cannot answer, name the scope in the result line. With
  both hosts in one project the build compares their rules (wording not measured).
- Remaining: a gate written by a real builder run; gates already generated keep the old behavior until rebuilt.
