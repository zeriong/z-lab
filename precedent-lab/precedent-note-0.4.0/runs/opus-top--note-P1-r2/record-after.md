# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: keys are positional and always `t1..tN`. `closeTab` renumbers the remaining tabs in order and resets `next`
  to `tabs.length + 1`.
- Reason: the maintainer decided the URL state must be contiguous; gaps such as `?tabs=t1,t4,t7` look sloppy. This
  replaces the 2026-09-02 rule that a key is never reused or shifted.
- Watch for: the key is still the React key. Shifting keys remounts every tab to the right of the closed one and drops
  its scroll position and unsaved form input (incident 2026-08-29). The tests here do not cover that.
- Forbidden: renumbering without resetting `next` (the next opened tab brings the gap back), and holding on to a tab's
  key across a close (it may now name a different tab).
- Evidence: `tab-keys.test.mjs`
