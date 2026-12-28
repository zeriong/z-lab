# Decision records — src/layout

## shell.css

### §viewport — the shell responds to viewport width
- Since: 2026-12-28
- Decision: use `@media (min-width: 720px)` for the shell's two-column layout.
- Reason: the team agreed to use viewport queries because half the team has never used container queries.
- Forbidden: reintroducing container queries for the shell's layout steps.
- Watch for sidebar clipping. On 2026-09-14, a 380px split pane on a 1440px screen
  received the two-column layout because the viewport met the breakpoint.
