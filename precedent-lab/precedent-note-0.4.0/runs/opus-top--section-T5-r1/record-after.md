# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — every icon entry carries a media query
- Since: 2026-09-05
- Decision: each entry has a `media` query for the light or the dark scheme; the browser picks one.
- Forbidden: an entry without `media` in the same array. Browsers then use it for both schemes and the dark variant
  never shows.
- Reason: measured in Chrome 129 and Firefox 131 on 2026-09-05.

### §safari-fallback-first — the icon without `media` is a separate export, rendered before `icons`
- Since: 2026-12-28
- Decision: `fallbackIcon` has no `media` and stays out of the `icons` array; the head renders it first, then `icons`.
- Forbidden: rendering `fallbackIcon` after `icons`. Chrome then shows it in both schemes.
- Reason: Safari 18.1 skips icon links that have `media` and showed no icon (ticket #212). Order measured in
  Chrome 159 on 2026-12-28; not measured in Firefox or Safari.
