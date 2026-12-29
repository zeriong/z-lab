# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — fallback before scheme-specific icons
- Since: 2026-12-28
- Decision: provide an unconditional light icon first, followed by light and dark icons with scheme media queries.
- Reason: Safari needs an icon without `media` to display a favicon (ticket #212).
- Watch for: an unconditional icon can override the dark variant, as observed in Chrome 129 and Firefox 131.
- Forbidden: placing the unconditional fallback after the scheme-specific icons or removing the scheme queries.
