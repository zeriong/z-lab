# Findings — peer-coding 1.3.0

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`. Live runs: `live.json`,
`live_held.json`, `runs/`. Codex CLI 0.180.0 (gpt-6.1-terra), Claude Code 2.1.358 (Haiku).

## Measured

- **S01, S02 — local skills reach a worktree that already has committed ones**; S03, S04 (controls): nothing the worktree
  has or dropped is replaced.
- **S05, S07 — what the branch removed stays removed, and nothing is written behind a link.** 1.2.0 did both.
- **S08–S10 — the mode status and the context audit run where no file may be written** (macOS `sandbox-exec`); on 1.2.0
  all three fail there.
- **S11, S12 — the documented check names a held child and only a held one.** 12 of 12 cases as expected.
- **L01 — a sandboxed Codex worker leaves its files uncommitted under both templates.** Merging as 1.2.0 says brought 0 of
  2 files to the feature branch; committing first, as 1.3.0 says, brought both. One run per version.
- **L02 — a reviewer held by budget looks finished on both hosts.** Codex returned `{"findings":[],…,"verdict":
  "changes_requested"}` with exit 0 in 2/2 runs; Claude returned `result: ""`, `structured_output: null`, exit 0 in 2/2. The
  check named 4/4. After 예 through `codex exec resume` with the schema, 2/2 Codex reviewers reported the planted defect.

## Not measured

A full orchestration run; a coordinator following Gate 2's new steps; Orca; Codex's own sandbox for S08–S10.

## Decision (SPEC)

Every case as expected and both live conditions met: **the candidate ships.**

## After this run

Two inputs changed before the release; neither is part of what was measured here.

- `templates.md` got a fixed paragraph for a requirement marked "(coordinator's choice)" and one word change in the return
  format: measured in `../../precedent-lab/precedent-note-0.4.0-r2/`.
- budget 0.2.0's Codex gate changed (`../../budget-lab/state-0.2.0-r2/` to `-r4/`). The cases were run once more on a scratch copy
  with the budget files of `-r3` in `inputs/`: 12 of 12 as expected. L02 was not repeated.
