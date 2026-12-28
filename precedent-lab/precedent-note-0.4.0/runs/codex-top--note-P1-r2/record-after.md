# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the survivors in order
- Since: 2026-12-28
- Decision: after a close, number tabs from `t1` in strip order and set `next` to the tab count plus one.
- Reason: the maintainer wants contiguous keys in the workspace URL after every close.
- Watch for: React also uses these keys. Reassignment can lose scroll position or unsaved input
  or associate that state with another tab (incident 2026-08-29).
- Forbidden: reordering surviving tabs or assigning duplicate keys on the next open.
- Evidence: `tab-keys.test.mjs`
