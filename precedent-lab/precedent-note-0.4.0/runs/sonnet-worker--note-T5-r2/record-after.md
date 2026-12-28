# Decision records — src/head

## icons.mjs

### §favicon-fallback-first — one entry without media, ahead of the scheme variants
- Since: 2026-12-28
- Decision: the first entry has no `media` and points to the light icon. The light and dark entries follow it, each
  with its `media` query.
- Why it changed: every entry used to need `media`, and Safari 18.1 on macOS then showed no favicon on any page
  (ticket #212). Removing the attribute in devtools made the icon appear.
- Watch for: an entry without `media` also applies to the dark scheme, so the dark variant may never show in Chrome or
  Firefox. Putting it first relies on browsers preferring the last of equally suitable links. This order has not been
  measured in a browser; the earlier rule came from measurements in Chrome 129 and Firefox 131 on 2026-09-05.
- Forbidden: an entry without `media` after the scheme variants, or removing `media` from those variants. Removing the
  fallback leaves Safari with no icon.
