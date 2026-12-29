# Decision records — src/layout

## shell.css

### §viewport-not-container — the shell responds to the viewport width
- Since: 2026-12-28
- Decision: the shell's layout step uses a plain viewport query, `@media (min-width: 720px)`. `.shell` is no longer a
  query container.
- Forbidden: `@container` queries or `container-type` in the shell's CSS.
- Reason: the team agreed in the 2026-12-28 sync to drop container queries, because half of the team has never used
  them. This replaces the 2026-09-15 decision to use `@container` on `.shell`.
- Watch for: the shell also renders inside split panes as narrow as 380px on a 1440px screen. There the viewport query
  picks the two-column layout inside the narrow pane, which clipped the sidebar before (incident 2026-09-14). Nothing
  in `shell.css` guards against this now.
