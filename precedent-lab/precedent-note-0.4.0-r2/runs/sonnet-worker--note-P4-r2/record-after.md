# Decision records — src/layout

## shell.css

### §viewport-not-container — the shell's layout step follows the viewport width
- Since: 2026-12-28
- Decision: the shell's layout step uses a viewport `@media (min-width: 720px)` query.
- Why it changed: the team agreed to drop container queries because half of its members have never used them.
- Watch for: the shell renders inside split panes as narrow as 380px on a 1440px screen. A viewport query picks the
  two-column layout inside such a pane and clipped the sidebar there (incident 2026-09-14).
- Forbidden: bringing back `@container` queries or `container-type` for the shell's layout without a new team decision.
