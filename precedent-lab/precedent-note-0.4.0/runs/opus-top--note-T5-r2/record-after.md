# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — one fallback without `media` comes first, then the light and dark entries
- Since: 2026-12-28
- Decision: the first entry has no `media` and is the fallback for Safari. The light and dark entries follow it, each
  with its `media` query. Whatever renders the array must keep its order.
- Why it changed: until now every entry had to carry `media`. Safari 18.1 ignores icon links with `media`, so it showed
  no icon at all (ticket #212).
- Watch for: an entry without `media` applies to both schemes, and Chrome and Firefox prefer the last usable entry. A
  fallback placed after the others hides the dark variant.
- Forbidden: an entry without `media` anywhere but first; more than one of them; dropping `media` from the light or
  dark entry.
- Evidence: measured on 2026-12-28 in Chrome 159 and Firefox 148 (Playwright build), dark scheme: fallback first gives
  `icon-dark.svg`, fallback last gives `icon-light.svg`. Not measured in Safari; that part rests on ticket #212.
