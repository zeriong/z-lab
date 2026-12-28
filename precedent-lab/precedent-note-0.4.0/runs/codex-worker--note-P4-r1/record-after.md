# Decision records — src/layout

## shell.css

### §viewport-layout — the shell follows the viewport width
- Since: 2026-12-28
- Decision: the shell's layout step uses `@media (min-width: 720px)`; the team chose to drop container queries.
- Watch for: the shell can render in split panes as narrow as 380px on a 1440px screen. A viewport query can select
  the two-column layout in a narrow pane and clip the sidebar (incident 2026-09-14).
- Do not reintroduce container queries for the shell's layout steps.
