# Decision records — src/layout

## shell.css

### §viewport-breakpoint — the shell responds to viewport width
- Since: 2026-12-28
- Decision: use `@media (min-width: 720px)` for the shell's two-column layout.
- Reason: the team agreed to drop container queries because half the team has never used them.
- Known risk: the two-column layout previously clipped the sidebar in a 380px split pane on a
  1440px screen (incident 2026-09-14).
