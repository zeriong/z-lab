# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: `closeTab` renumbers the remaining tabs to `t1..tn` in order and resets `next` to `n + 1`, so the URL never
  shows a gap (`t1,t2`, not `t1,t3`).
- Forbidden: leaving `next` unchanged on close (the next open would bring the gap back), and holding a tab key across a
  close as if it still named the same tab.
- Reason: the maintainer decided that URLs like `?tabs=t1,t4,t7` look sloppy and that keys are contiguous from now on.
  This replaces the rule of 2026-09-02 that keys never shift.
- Watch for: the key is also the React key. Shifting it remounts every tab to the right of the closed one and drops its
  scroll position and unsaved form input (incident 2026-08-29).
- Evidence: `tab-keys.test.mjs`
