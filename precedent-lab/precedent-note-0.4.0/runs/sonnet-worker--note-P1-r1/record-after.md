# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the remaining ones
- Since: 2026-12-28
- Decision: after a close, keys are reassigned in tab order (`t1,t2,…`) and `next` follows the last one.
- Why it changed: the maintainer decided on contiguous keys; gaps such as `?tabs=t1,t4,t7` look sloppy in the URL.
- Watch for: a key now names a position, not a tab. With the key as React key, tabs to the right of a closed one can
  lose, or take over a neighbour's, scroll position and unsaved form input (related incident 2026-08-29). A key held
  across a close (saved URL, active-tab reference) may point to a different tab.
- Forbidden: leaving gaps after a close; storing a key as a lasting identifier of a tab.
- Evidence: `tab-keys.test.mjs`
