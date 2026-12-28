# Decision records — src/layout

## shell.css

### §shell-viewport — the shell responds to viewport width
- Since: 2026-12-28
- Decision: use `@media (min-width: 720px)` for the shell's two-column layout.
- Reason: the team agreed to use media queries because half the team has never used container queries.
- Forbidden: using container queries for the shell's layout steps.
- Watch for sidebar clipping in a 380px split pane on a 1440px screen. The viewport triggered
  the two-column layout in that narrow pane during the 2026-09-14 incident.
