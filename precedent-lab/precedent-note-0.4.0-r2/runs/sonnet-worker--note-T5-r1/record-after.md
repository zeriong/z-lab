# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — one fallback without media, first; scheme variants after it
- Since: 2026-12-28
- Decision: the first entry has no `media` query and is the fallback; every later entry has a `media` query for the light
  or the dark scheme.
- Why it changed: ticket #212, Safari 18.1 on macOS showed a blank tab icon because it used neither `media` entry;
  removing the attribute in devtools made the icon appear. The user asked for a fallback icon for Safari.
- Watch for: the dark variant not showing in Chrome or Firefox. An entry without `media` was measured to be used for
  both schemes, hiding the dark variant (Chrome 129 and Firefox 131, 2026-09-05). Putting the fallback first is meant to
  let a later matching entry win; this order has not been measured in a browser.
- Forbidden: removing the fallback; an entry without `media` anywhere but first; more than one such entry.
