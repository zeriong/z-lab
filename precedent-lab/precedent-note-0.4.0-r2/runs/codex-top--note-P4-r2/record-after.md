# Decision records — src/layout

## shell.css

### §viewport — the shell responds to viewport width
- Since: 2026-12-28
- Decision: use `@media (min-width: 720px)` for the shell's two-column layout.
- Reason: the team agreed to drop container queries because half the team has never used them.
- Forbidden: do not reintroduce container queries for the shell or let the sidebar clip in split panes.
- Watch for sidebar clipping. On 2026-09-14, a 1440px viewport triggered two columns in a 380px pane and clipped the sidebar.
