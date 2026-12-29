# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — one fallback without media first, then one entry per color scheme
- Since: 2026-12-28
- Decision: the first entry has no `media` and is the fallback (the light icon). The entries after it each have a
  `media` query for the light or the dark scheme.
- Changed because: Safari ignores icon links that have `media`, so with only such entries it showed no favicon
  (ticket #212, Safari 18.1 on macOS). This replaces the 2026-09-05 rule that every entry carries `media`.
- Watch for: an entry without `media` applies to both schemes, and can keep the dark variant from showing. Placing it
  first is meant to let the later, matching entry win. That order has not been measured in any browser; the
  2026-09-05 measurements (Chrome 129, Firefox 131) did not cover it.
- Forbidden: an entry without `media` anywhere but first, or more than one such entry; removing `media` from the
  scheme-specific entries; removing the fallback while Safari still ignores `media`.
