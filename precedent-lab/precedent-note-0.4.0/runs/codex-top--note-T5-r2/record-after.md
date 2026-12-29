# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — place the fallback before both scheme icons
- Since: 2026-12-28
- Decision: use the light SVG without `media` first, followed by the light and dark media queries.
- Reason: in ticket #212, Safari 18.1 on macOS showed a blank tab icon until support removed `media`.
- Regression to watch: Chrome 129 and Firefox 131 previously used an unconditional icon for both schemes, hiding the dark variant.
- Forbidden: placing an unconditional icon after either scheme icon or removing either scheme query.
