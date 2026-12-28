# Decision records — src/layout

## shell.css

### §viewport-not-container — the shell's layout step follows the viewport width
- Since: 2026-12-28
- Decision: the shell's layout step is a viewport query, `@media (min-width: 720px)`.
- Changed because: the team agreed to drop container queries, as half of them had never used them.
- Watch for: the shell renders inside split panes as narrow as 380px on a 1440px screen. A viewport query picks the
  two-column layout inside a narrow pane and can clip the sidebar (incident 2026-09-14, under viewport queries).
- Forbidden: reintroducing `@container` queries or `container-type` for the shell's layout.
