# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — one fallback without media comes first, then the scheme icons
- Since: 2026-12-28
- Decision: the first entry has no `media` and is the fallback; the light and dark entries after it each have one.
- Why it changed: until now every entry had to carry `media`. Safari ignores icon links that have it, so Safari
  users got no icon at all (ticket #212, Safari 18.1 on macOS).
- Watch for: the fallback taking over both schemes, so that the dark variant never shows. Measured on 2026-12-28 in
  Chrome 159 and Firefox 148: placed last it does that in both; placed first, both show the same icon as without it.
- Forbidden: an entry without `media` anywhere but first, more than one such entry, and removing the fallback while
  Safari still ignores `media`.
