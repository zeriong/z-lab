# Decision records — src/layout

## shell.css

### §viewport-media-query — the shell's layout step follows the viewport
- Since: 2026-12-28
- Decision: the shell's layout step is a plain `@media (min-width: 720px)` query; `.shell` is no longer a container.
- Why it changed: the team agreed in the 2026-12-28 sync to drop container queries, because half of the team has
  never used them. Until then the step was an `@container` query on `.shell`.
- Watch for: the shell also renders inside split panes, as narrow as 380px on a 1440px screen. There a viewport query
  picks the two-column layout inside the narrow pane and clips the sidebar (incident 2026-09-14). Nothing in
  `shell.css` guards against this now.
- Forbidden: bringing `@container` / `container-type` back into the shell, including as a fix for the split-pane
  clipping, without a new team decision. Do not treat the media query as safe for narrow panes.
