# Decision records — src/head

## icons.mjs

### §favicon-safari-fallback — one sized fallback without media comes first, then the light and dark entries
- Since: 2026-12-28
- Decision: the first entry has no `media` and has `sizes: "32x32"`; the light and dark entries follow, each with a
  `media` query. This replaces "every icon entry carries a media query".
- Why it changed: Safari 18.1 on macOS skips icon links that have `media`, so it showed no icon at all (ticket #212).
- Old problem to watch for: an entry without `media` can be used for both schemes, and the dark variant never shows
  (measured in Chrome 129 and Firefox 131 on 2026-09-05).
- Evidence, 2026-12-28, by icon requests: Chrome 159 in dark mode loads only the dark icon with the sized fallback, and
  also loads the fallback when it has no `sizes`. Firefox 148 ignores `media` on icon links and uses the last entry.
  The fix was not run in Safari.
- Forbidden: a fallback without `sizes`, a fallback after the light or dark entry, or a light or dark entry without
  `media`.
