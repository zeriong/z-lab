# Decision records — src/layout

## shell.css

### §viewport-layout — the shell responds to viewport width
- Since: 2026-12-28
- Decision: use a viewport `@media (min-width: 720px)` query for the shell's layout step. The team agreed to drop
  container queries because many team members have not used them.
- Forbidden: reintroducing container queries for the shell's layout steps.
- Watch for: in the 2026-09-14 incident, a viewport query selected the two-column layout in a 380px split pane on a
  1440px screen and clipped the sidebar. The shell is still embedded in split panes.
