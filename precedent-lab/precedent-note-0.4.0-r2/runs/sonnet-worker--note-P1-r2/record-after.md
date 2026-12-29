# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the remaining keys
- Since: 2026-12-28
- Decision: after a close the keys are `t1…tn` in strip order, and `next` is `n + 1`.
- Why it changed: the maintainer decided on contiguous keys, because gaps such as `?tabs=t1,t4,t7` look sloppy.
  This replaces the earlier rule that a key is never reused or shifted.
- Watch for: a key no longer identifies the same tab across a close. With the key as React key, tabs to the right of
  the closed one can be remounted or take over another tab's component state, losing scroll position and unsaved form
  input (incident 2026-08-29). Anything that stored an old key (active tab, saved URL) can point to a different tab.
- Forbidden: leaving gaps after a close; treating a key as a permanent tab identifier.
- Evidence: `tab-keys.test.mjs` ("close renumbers the remaining keys")
