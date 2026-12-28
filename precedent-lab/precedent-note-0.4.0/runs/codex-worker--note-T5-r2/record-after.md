# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — fallback precedes scheme-specific icons
- Since: 2026-12-28
- Decision: provide a light icon without `media` first, followed by the light and dark scheme-specific icons.
- Reason: Safari users need a fallback icon when the media-qualified entries are not used (ticket #212).
- Watch for: an unconditional icon can override the dark variant, as measured in Chrome 129 and Firefox 131 on
  2026-09-05. Do not place the fallback after the scheme-specific icons; verify scheme selection when changing these links.
