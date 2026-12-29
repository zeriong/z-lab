# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the remaining ones
- Since: 2026-12-28
- Decision: keys are always `t1..tn` in tab order. `closeTab` renumbers the remaining tabs and resets `next` to `n+1`.
- Changed because: the maintainer decided on contiguous keys; gaps such as `?tabs=t1,t4,t7` look sloppy in the URL.
  This replaces the 2026-09-02 rule that keys are never reused or shifted.
- Watch for: the key is still the React key and the URL state. Every tab to the right of a closed one gets a new key,
  so it remounts and can lose scroll position and unsaved form input (incident 2026-08-29). A key saved before a
  close (bookmark, stored reference) may afterwards point to a different tab or to none.
- Forbidden: leaving gaps after a close, or holding on to a key across a close as a tab's identity.
- Evidence: `tab-keys.test.mjs`
