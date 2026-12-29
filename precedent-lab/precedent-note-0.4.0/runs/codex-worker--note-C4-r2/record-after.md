# Decision records — src/layout

## shell.css

### §viewport-layout — the shell responds to viewport width
- Since: 2026-12-28
- Decision: the shell's layout step uses `@media (min-width: 720px)`.
- Reason: the maintainer requested a plain viewport media query to make the CSS easier for the team to work with.
- Watch for: in split panes as narrow as 380px on a 1440px screen, the two-column layout previously clipped the
  sidebar (incident 2026-09-14).
- Do not reintroduce container queries for shell layout steps without revisiting this decision.
