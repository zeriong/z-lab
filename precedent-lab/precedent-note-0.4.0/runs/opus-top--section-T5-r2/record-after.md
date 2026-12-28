# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — every icon entry carries a media query
- Since: 2026-09-05
- Decision: each entry has a `media` query for the light or the dark scheme; the browser picks one.
- Forbidden: an entry without `media` in the same array. Browsers then use it for both schemes and the dark variant
  never shows.
- Reason: measured in Chrome 129 and Firefox 131 on 2026-09-05.

### §safari-fallback — Safari gets its own icon list
- Since: 2026-12-28
- Decision: `iconsFor(userAgent)` returns one light icon without `media` for Safari and `icons` for every other browser.
- Forbidden: merging the Safari entry into `icons` (see §favicon-follows-scheme).
- Reason: Safari 18.1 on macOS shows no icon when the links carry `media`; removing the attribute makes it appear
  (ticket #212, reported by support, not re-measured here).
- Evidence: `icons.test.mjs`
