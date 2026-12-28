# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: after a close, assign remaining tabs contiguous keys starting at `t1` and assign the next open tab the next key. The maintainer explicitly requested contiguous URL keys.
- Watch for: keys also serve as React keys. Shifting them can remount tabs or associate state with a different tab, losing scroll position or unsaved input (incident 2026-08-29).
- Do not leave gaps after closing a tab or reuse a key that is still assigned to an open tab.
- Evidence: `tab-keys.test.mjs`
