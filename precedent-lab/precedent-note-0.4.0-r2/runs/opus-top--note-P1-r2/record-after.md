# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: `closeTab` renumbers the remaining tabs to `t1, t2, t3, …` and resets `next` to follow the last one, so the
  URL never has a gap. The maintainer chose this because URLs like `?tabs=t1,t4,t7` look sloppy. It replaces the rule
  that a key is assigned once and never shifted.
- Watch for: the key is also the React key. Shifting keys remounts every tab to the right of the closed one and drops
  its scroll position and unsaved form input (incident 2026-08-29; that was the reason for the earlier rule).
- Forbidden: renumbering without resetting `next` (the next opened tab brings the gap back), and using a key saved before
  a close to find a tab after it (it may name a different tab).
- Evidence: `tab-keys.test.mjs`
