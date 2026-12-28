# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: `closeTab` renumbers the remaining tabs to `t1..tn` and resets `next` to `n + 1`, so the URL never has gaps.
- Forbidden: renumbering without resetting `next` (the next open would leave a gap again), and holding a tab key across
  a close as if it still named the same tab.
- Reason: the maintainer wants contiguous keys in the URL; gaps like `?tabs=t1,t4,t7` look sloppy. Until this date keys
  were stable and never shifted.
- Watch for: the key is also the React key. Shifting it remounts every tab to the right of the closed one and drops its
  scroll position and unsaved form input (incident 2026-08-29). If that returns, give React a separate stable id.
- Evidence: `tab-keys.test.mjs`
