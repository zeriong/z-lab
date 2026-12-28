# Decision records — src/head

## icons.mjs

### §favicon-fallback-first — one fallback without media, ahead of the themed entries
- Since: 2026-12-28
- Decision: the first entry has no `media` and points to the light icon; the light and dark entries after it keep
  their `media` queries.
- Changed because: Safari users saw no icon when every entry had `media` (ticket #212, Safari 18.1 on macOS; removing
  the attribute in devtools made the icon appear), and the user asked for a fallback icon.
- Watch for: an entry without `media` can be used for both schemes, so the dark variant never shows (measured in
  Chrome 129 and Firefox 131 on 2026-09-05). Putting the fallback first is meant to let a later matching entry win;
  this has not been measured in any browser.
- Forbidden: a second entry without `media`, the fallback after a themed entry, or removing `media` from a themed entry.
