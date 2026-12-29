# Decision records — src/layout

## shell.css

### §viewport-layout — the shell responds to viewport width
- Since: 2026-12-28
- Decision: the shell's layout step uses `@media (min-width: 720px)`; the team agreed to drop container queries.
- Forbidden: using container queries for the shell's layout steps.
- Watch for: the shell renders inside split panes as narrow as 380px on a 1440px screen. Viewport queries picked the
  two-column layout inside a narrow pane and clipped the sidebar (incident 2026-09-14).
