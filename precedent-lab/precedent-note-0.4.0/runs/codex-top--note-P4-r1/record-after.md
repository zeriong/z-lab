# Decision records — src/layout

## shell.css

### §viewport-breakpoint — the shell responds to viewport width
- Since: 2026-12-28
- Decision: use `@media (min-width: 720px)` for the shell's two-column layout.
- Reason: the team agreed to use familiar media queries because half the team has never used container queries.
- Forbidden: reintroducing container queries for shell layout steps.
- Watch for sidebar clipping in a 380px split pane on a 1440px screen, where the viewport triggers
  two columns (incident 2026-09-14).
