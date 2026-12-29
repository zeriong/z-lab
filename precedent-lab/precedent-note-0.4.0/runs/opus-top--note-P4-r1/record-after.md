# Decision records — src/layout

## shell.css

### §viewport-not-container — the shell's layout step follows the viewport
- Since: 2026-12-28
- Decision: the shell's layout step uses a plain viewport query, `@media (min-width: 720px)`. `.shell` is no longer a
  query container.
- Why it changed: the team agreed in the 2026-12-28 sync to drop container queries; half the team has never used them.
  From 2026-09-15 until then the step was an `@container` query on `.shell`.
- Watch for: the shell also renders inside split panes as narrow as 380px on a 1440px screen. A viewport query picks the
  two-column layout there and clips the sidebar (incident 2026-09-14). This change does not solve that.
- Forbidden: bringing back `@container` / `container-type` for the shell without a new team decision, and treating the
  720px step as proof that the shell itself is 720px wide.
