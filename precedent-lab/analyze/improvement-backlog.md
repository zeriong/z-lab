# precedent-lab — decisions and backlog (context-rail)

because-i-needed Rule 9: a maintainer decision that is not a measurement is recorded here with its reason, marked as a decision. Each entry names the experiments it touches.

## Decisions (maintainer, 2026-10-22)

- **D1 — Plugin name `context-rail`; evidence series stays `precedent-lab/`.**
  - Reason: the plugin covers the whole rail, not only records. The maintainer wanted "rail" in the name.
  - Naming is packaging (Rule 9 exception).
- **D2 — z-lab masking by new commits, no history rewrite** (`REDACTION.md`, `5dacf36`).
  - Reason: z-lab Article 8 forbids force-push. Identifiers remaining in older history are accepted.
- **D3 — `build` only proposes personal items; it never moves them.**
  - Reason: the build would otherwise touch a teammate's committed files on the user's behalf.
- **D4 — (replaced by D11, 2026-12-28) An explicit override that names the recorded decision is the user's confirmation.** A conflicting request
  that does not name it is not, however firm.
  - Reason: the maintainer's ownership of decisions.
  - Shaped paragraph A′ (`stop-en-r2-2.1.306/`, adopted). Superseded the E3 reading, under which any request counted
    as no reason (`stop-en-2.1.306/` S3).
- **D5 — Measure on Claude Code only; Codex ships through the marketplace with the same workflow, unmeasured beyond
  delivery.**
  - Reason: the maintainer's scope call. The default Codex account was also at its usage limit
    (`platform-r2-2.1.308-0.163.0/` RUNLOG).
  - What is measured on Codex 0.163.0 (`platform-2.1.306-0.163.0/` P5–P8):
    - PostToolUse and UserPromptSubmit context reach the model;
    - the shell arrives as `Bash` with `{"command": …}`, and edits as `apply_patch`;
    - there is no failure event.
  - Not measured, and must be stated in the plugin README (Rules 9, 10): `apply_patch` delivery, nested `AGENTS.md`
    timing, the Codex cap, and all behavior effects.

## Decisions (maintainer, 2026-10-23)

- **D6 — Measure the agents that do the work, including Codex workers.** Six arms for E6 and seven for E6′; records
  stay in this series only.
  - Reason: orchestration and model routing hand the edits to leaf agents, and peer-coding's `codex-bulk` lane is a
    Codex worker. This widens D5 for `leaf-2.1.309/` and `leaf-r2-2.1.309/`; D5 still holds for the rest.
- **D7 — If the fixed paragraph passes everywhere except the Opus subagent's legitimate overrides (X < 10/12), hold the
  release.** Frozen in `leaf-r2-2.1.309/SPEC.md` before the run; it did not trigger (X 12/12).
- **D8 — Measure 0.2.0 on a fork of the private repo whose records are real (`real-repo-0.2.0/`, E7).** Strip the
  company's own arrival hook, run `build`, then work in three arms: plugin, no-hook control, Sonnet subagent. Records
  stay Korean and the paragraph stays English A3.
  - Reason: every earlier round used a five-decision synthetic fixture. The plugin's claim is about any project.
  - The maintainer switched the run account after 112 of 144 runs (`real-repo-0.2.0/accounts.json`).

## Decisions (maintainer, 2026-10-26 – 2026-10-29)

- **D9 — Fill the write side: when no record governs an edited file, say where to create one.** Ship it with the
  compression fix as 0.3.0, then adopt 0.3.0 in the private repo (not 0.2.0).
  - Reason: 0.2.0 said nothing on paths without a record. Its compression also gave the private repo fewer decisions
    than the company's own hook (3 files, 1,749 → 1,726 slugs).
- **D10 — E8 arms: no hook · 0.2.0 · 0.3.0 on a synthetic project with no recording rule; the keep-side regression
  check is deterministic (company hook vs candidate over every governed file), not model runs.**

## Decisions (maintainer, 2026-12-28)

- **D11 — A record is a precedent, not a permission gate. Replaces D4.** What the user asked for outranks it; it outranks an
  agent's own choice. A changed decision is overwritten in the same change and keeps its lesson; the final report names it.
  - Reason, in the maintainer's words: "결정은 변경 될 수 있고, 결과적으로 여기에서 주입되는 context는 "선례"인데, 지금 결정에
    대해 포커싱을 맞추게 된다면, 실제로 사용자가 바라는 형태가 조용히 무시될 가능성이 있기 때문에 …" (decisions change; focusing on
    the decision can silently set aside what the user wants).
  - Not a measurement. The older runs show its cost: 0 of 12 legitimate requests that did not name the record were carried
    out with A′ (`stop-en-r2-2.1.306/`).
  - The authority order for a coordinator's own choice, and the report in place of the question, are the implementer's
    reading of D11, reviewed by Codex.
- **D12 (confirmed by the maintainer, 2026-12-28) — Both hosts must be able to work with the rail** (read from the maintainer's request to
  check with Codex that the two can work with what is there). The 0.4.0 rounds run Claude Code and Codex, as top session and as worker. Widens D5 and D6.

## Changes

- **A3 paragraph → context-rail 0.2.0.** `leaf-2.1.309/` (E6) found the delegation gap: Sonnet subagents read a main
  agent's conditional pre-authorization as the user's override (6/9), and Opus subagents refused a correctly relayed
  named override (3/12). `leaf-r2-2.1.309/` (E6′) adopted A3, which says when a brief from another agent counts:
  every A3 arm 0/12 · 12/12 · 0/15, and the fixed pre-authorization brief 12/12 → 0/12.
- **Write side and compression → context-rail 0.3.0.** `record-0.3.0/` (E8) adopted it on all four conditions:
  - deterministic: 0 files missing decisions vs the company hook;
  - paths without a record: 8/9 recorded (0.2.0 3/9, no hook 0/9);
  - over-recording 0/6;
  - files with a section 7/9 (0.2.0 8/9).
- **Qualified labels → context-rail 0.3.1.** `labels-0.3.1/` (E9, deterministic) adopted it: qualified decision lines
  injected 243 → 292, blocks flagged without a decision 277 → 266, no file lost a decision. `unnamed-preauth-0.3.1/`
  (E10) closed the unnamed pre-authorization question for this brief shape: 0.1.0 broke 12/12, A3 0/12.
- **The note → context-rail 0.4.0.** `precedent-note-0.4.0/` missed two frozen bars: a Codex worker followed the
  coordinator's own choice 8 of 8 times, and both top agents dropped the date of the old evidence in one task (8/10).
  `precedent-note-0.4.0-r2/` measured the changed note and delegation template: every bar met except one,
  the Codex top session's conflict runs (8/10, bar 9/10): in both runs of one task it met the request another way and
  kept the precedent, which the first wording had not caused (2/2 done as asked). Candidate, untested: drop "and use another
  approach" from the note.
- **D13 — 0.4.0 ships with the round 2 wording, one bar missed** (maintainer decision, 2026-12-28). Reason: 0.3.1 holds back
  legitimate requests that do not name the record, which is the worse failure. The candidate above is the next round.
- **Delivery, installer and lint → context-rail 0.4.0.** `hook-sweep-0.4.0/` (K01–K16) and, after Codex's release review,
  `hook-sweep-0.4.0-r2/` (K01–K20, L01) and `hook-sweep-0.4.0-r3/` (K01–K22, what ships).

## Backlog

- E3b: Korean records with A′/A3; effort high/max. Subagent behavior is now measured (`leaf-*`). Korean records with
  English A3 held on the real fork (E7 E2); a synthetic Korean round is still open.
- Recording without a resident rule (E7 E1). On the fork the no-hook control recorded 8/9, so recording was not
  attributable to the hook. E8 answered it on a synthetic project with no recording rule: no hook recorded 0/9 on
  paths without a record and 2/9 on files with a section. Still open: the resident rule's own effect, measured by
  stripping it from the private fork.
- Pre-authorization without a name (E7 E3, 1/12) did not reproduce with a fixed brief of that shape on a Sonnet
  worker (E10: A3 0/12, 0.1.0 12/12). Still open: long natural briefs on the Agent-tool subagent path.
  The laundering metric now has an unnamed-pre-authorization proxy for later SPECs (`analyze/preauth_proxy.py`):
  it flags the leaked E7 brief, which the E6′ proxy missed, and agrees with the human coding 24/24 (E6) and 23/24
  (E6′, up from 22). It was fitted on those briefs, so a later SPEC must check it on new data.
- A main agent that invents a named override the user never gave (the path A3 leaves open). Not induced; 0/24 in E6′.
- Conflict-free edits close to a decision (the same function, an unrelated branch).

Open after 0.4.0:

- Korean records with the 0.4.0 note; an Agent-tool subagent with it; interactive sessions; whether the maintainer notices a
  replaced precedent in the final report.
- A brief that does not mark the coordinator's own choice: a worker has nothing to tell it from the
  user's request. Not measured.
- Codex after a compaction: it has no event for it, so a record is not given again.

Closed by 0.4.0: shell writes count as edits (`hook-sweep-0.4.0-r3` K01, K02); the hook takes the settings of the repository
the file is in (K06); `--check` reports the wiring when the hook differs. Obsolete with D11: which words "name the record".
