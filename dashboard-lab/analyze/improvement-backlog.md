# dashboard — improvement backlog

## Decisions

| # | Decision | Reason | Source |
|---|---|---|---|
| D1 | Every mode of every because-i-needed plugin is declared in `dashboard.json` and shows on the dashboard (root Rule 11) | A mode added later must appear without a dashboard release | maintainer, 2026-10-14 |
| D2 | Show the line only when an enabled because-i-needed plugin declares a switch | "because-i-needed 마켓플레이스를 통해 등록된 plugin과 스킬이 있다면" | maintainer, 2026-10-14 |
| D3 | On Codex: a command, plus README guidance for Codex's own `weekly-limit` status line item | Codex offers plugins no drawing surface (codex-status-line C01–C03) | maintainer, 2026-10-14 |
| D5 | A dim rule, then `{icon}label: value` entries; each plugin declares its icon in `dashboard.json` | The 0.1.0 line was hard to tell apart from the transcript | maintainer, 2026-10-16 |
| D4 | Plugins loaded with `--plugin-dir` are added through `BECAUSE_I_NEEDED_PLUGIN_DIRS` | A module cannot read other plugins' folders (mod-dual-host M06); needed for development and for the lab | decision, 2026-10-14 |

## Changes from measurements

| # | Observation | Change | State |
|---|---|---|---|
| 1 | mod-dual-host M04/M05: Codex reads a manifest `hooks` path instead of `hooks/hooks.json`, and rejects `modules` | Codex manifest points at `hooks/codex.json` with no hooks | measured: run-0.1.0 D04 (no parse error) |
| 2 | run-0.1.0 D04: the Codex agent first resolved `<plugin>` without the version folder, then corrected itself | None: SKILL.md already says two directories above the skill; the agent recovered | observed, n=1 |
| 3 | Maintainer, 2026-10-16: the 0.1.0 line is hard to tell apart | 0.2.0: rule + `{icon}label: value` entries, `icon` in `dashboard.json` | measured: run-0.2.0 D06–D08 |
| 4 | 0.1.0 installed through `/plugin` mid-session drew nothing until the first turn ended: the module refreshes at `session.start`, which a reload into a running session did not appear to raise | None yet: proposed refresh on first draw and on prompt submit | observed by the maintainer, not measured |
| 5 | free-hands-lab eta-probes-r3/r4 T08–T10: a Stop that free-hands blocks never ends the turn, so a free-hands goal's state changed only when the whole run ended; a `tool.call` handler sees the tool's effect and can redraw mid-turn | 0.3.0: a status may name absolute files in `watch`; after every tool call the module re-reads them and refreshes when one changed (no plugin named; no timer) | measured: run-0.3.0 D09 (one redraw per finished item, 1.4–2.0 s after it), D10 (0.2.0 control: one incidental redraw) |
| 6 | Plugin review with Codex, 2026-12-28: the first entry of `installed_plugins.json` ran, also when it belonged to another project; a Codex table header with a comment or single quotes was not read | 0.4.0: the innermost project's installation, then the user's; both header forms are read | measured: install-pick-0.4.0 D12–D18 |
