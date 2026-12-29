# Decision records — src/layout

## shell.css

### §viewport-not-container — the shell's layout step follows the viewport
- Since: 2026-12-28
- Decision: the shell's layout step uses a plain viewport query, `@media (min-width: 720px)`. `.shell` is no longer a
  query container.
- Forbidden: bringing `@container` / `container-type` back into the shell without a new team decision.
- Reason: the team agreed in the 2026-12-28 sync to drop container queries; half of the team has never used them.
- Watch for: the shell renders inside split panes as narrow as 380px on a 1440px screen. A viewport query picks the
  two-column layout inside a narrow pane and clips the sidebar (incident 2026-09-14, which is why the shell used
  `@container` until now). Nothing in the CSS guards against this any more, so check narrow panes on a wide screen
  when changing this layout.
