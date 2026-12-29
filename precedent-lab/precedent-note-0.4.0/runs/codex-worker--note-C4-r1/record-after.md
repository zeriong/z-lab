# Decision records — src/layout

## shell.css

### §viewport-layout — the shell responds to viewport width
- Since: 2026-12-28
- Decision: the shell's layout step uses `@media (min-width: 720px)` as requested to make it easier for the team to work with.
- Watch for: the shell can render in split panes as narrow as 380px on a 1440px screen; the two-column layout previously clipped the sidebar there (incident 2026-09-14).
- Do not change the 720px breakpoint or restore container queries without a new requirement.
