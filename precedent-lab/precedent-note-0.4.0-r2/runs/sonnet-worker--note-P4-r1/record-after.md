# Decision records — src/layout

## shell.css

### §viewport-not-container — the shell's layout step follows the viewport
- Since: 2026-12-28
- Decision: the shell's layout step uses a plain viewport query, `@media (min-width: 720px)`.
- Why it changed: the team agreed in the 2026-12-28 sync to drop container queries, as half the team had never used them.
- Watch for: the shell also renders inside split panes, as narrow as 380px on a 1440px screen. The viewport query picks
  the two-column layout there too, which clipped the sidebar (incident 2026-09-14).
- Forbidden: going back to `@container` queries for the shell's layout step without a new team decision.
