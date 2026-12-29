# Decision records — src/layout

## shell.css

### §viewport-media-query — the shell's layout step follows the viewport width
- Since: 2026-12-28
- Decision: the shell's layout step uses a viewport query, `@media (min-width: 720px)`.
- Why it changed: the team agreed to drop container queries because half of its members had never used them.
- Watch for: the shell renders inside split panes as narrow as 380px on a 1440px screen. A viewport query picks the
  two-column layout inside such a pane, which clipped the sidebar before (incident 2026-09-14). Check narrow split
  panes on a wide screen when changing the shell's layout.
- Forbidden: reintroducing `@container` queries for the shell's layout steps.
