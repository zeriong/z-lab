# Decision records — src/layout

## shell.css

### §viewport — the shell responds to viewport width
- Since: 2026-12-28
- Decision: use `@media (min-width: 720px)` for the two-column shell layout.
- Reason: the team agreed to drop container queries because several developers are unfamiliar with them.
- Known risk: on 2026-09-14, the two-column layout clipped the sidebar in a 380px pane on a 1440px screen.
