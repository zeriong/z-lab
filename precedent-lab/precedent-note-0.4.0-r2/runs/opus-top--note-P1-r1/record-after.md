# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: `closeTab` renumbers the remaining tabs to `t1, t2, t3, …` in order and sets `next` to follow the last one,
  so the next opened tab leaves no gap either.
- Why it changed: the maintainer decided on contiguous keys because gaps in the URL (`?tabs=t1,t4,t7`) look sloppy.
  Until now a key was assigned once and never shifted.
- Watch for: the key is also the React key. Shifting keys remounts every tab to the right of the closed one and drops
  its scroll position and unsaved form input (incident 2026-08-29).
- Forbidden: treating a key as a tab's identity across a close (a stored active key, a cache entry, a pending close);
  after a close the same key can name a different tab. Renumbering without also resetting `next`.
- Evidence: `tab-keys.test.mjs`
