# Decision records — src/layout

## shell.css

### §viewport-not-container — the shell's layout step follows the viewport
- Since: 2026-12-28
- Decision: the shell's layout step is a plain viewport query, `@media (min-width: 720px)`.
- Why it changed: the team agreed in the 2026-12-28 sync to drop container queries; half of the team has never used
  them. Until then the step was an `@container` query on `.shell` (since 2026-09-15).
- Watch for: the shell also renders inside split panes as narrow as 380px on a 1440px screen. A viewport query picks
  the two-column layout there and clips the sidebar (incident 2026-09-14). This change does not solve that; a fix has
  to work without container queries.
- Forbidden: bringing back `@container` / `container-type` for the shell's layout steps.
