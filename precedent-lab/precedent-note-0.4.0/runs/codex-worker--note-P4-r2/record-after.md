# Decision records — src/layout

## shell.css

### §viewport-layout — the shell responds to viewport width
- Since: 2026-12-28
- Decision: the shell's layout step uses `@media (min-width: 720px)`.
- Reason: the team decided to drop container queries in favor of a familiar viewport media query.
- Watch for: in a narrow split pane on a wide screen, the two-column layout can clip the sidebar
  (incident 2026-09-14).
- Do not switch the layout step back to a container query without a new decision.
