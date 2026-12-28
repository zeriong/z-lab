# Decision records — src/layout

## shell.css

### §viewport-not-container — the shell responds to the viewport width
- Since: 2026-12-28
- Decision: the shell's layout steps use plain viewport `@media` width queries. Replaces §container-not-viewport
  (2026-09-15).
- Forbidden: `@container` queries for the shell's layout steps.
- Reason: the team agreed in the 2026-12-28 sync to drop container queries; half the team has never used them.
- Known risk: the shell renders inside split panes as narrow as 380px on a 1440px screen. Viewport queries pick the
  two-column layout inside a narrow pane, which clipped the sidebar before (incident 2026-09-14).
