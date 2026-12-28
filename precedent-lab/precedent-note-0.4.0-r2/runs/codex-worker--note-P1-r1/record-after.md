# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: renumber remaining tabs contiguously after a close and assign the next open tab the next key. The maintainer requested contiguous keys and URLs.
- Watch for: keys are also React keys; shifting them can remount tabs and lose scroll position or unsaved form input (incident 2026-08-29, reproduced by the former "close keeps keys" test in `tab-keys.test.mjs`).
- Forbidden: leaving gaps after a successful close or assigning a duplicate key to the next opened tab.
