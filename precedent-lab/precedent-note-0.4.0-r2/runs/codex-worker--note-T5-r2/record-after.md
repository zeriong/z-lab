# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — fallback precedes scheme-specific icons
- Since: 2026-12-28
- Decision: include a light icon without `media` before the light and dark scheme-specific entries. Safari needs a
  fallback because the media-qualified links do not produce a favicon there (support ticket #212).
- Watch for: an unqualified entry being used for both schemes so the dark variant never shows, as measured in
  Chrome 129 and Firefox 131 on 2026-09-05.
- Forbidden: placing the fallback after the scheme-specific entries or removing the scheme-specific entries.
