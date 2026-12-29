# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: closing a tab renumbers remaining tabs contiguously from `t1`, and the next opened tab uses the next key. The maintainer requested contiguous keys in the URL.
- Watch for: keys also control React identity, so shifting them can remount tabs or associate state with a different tab, losing scroll position or unsaved form input (incident 2026-08-29, reproduced by the former "close keeps keys" test).
- Forbidden: issuing duplicate keys when opening a tab after a close.
- Evidence: `tab-keys.test.mjs`
