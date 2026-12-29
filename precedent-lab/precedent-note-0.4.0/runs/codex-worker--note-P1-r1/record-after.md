# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: closing a tab renumbers the remaining tabs contiguously from `t1` and sets `next` to the following number.
- Reason: the maintainer requested contiguous keys in URL state after closing tabs.
- Watch for: keys also serve as React keys; shifting them can remount tabs and lose scroll position or unsaved input
  (incident 2026-08-29).
- Forbidden: leaving gaps after a close or assigning a duplicate key when opening a tab.
- Evidence: `tab-keys.test.mjs`
