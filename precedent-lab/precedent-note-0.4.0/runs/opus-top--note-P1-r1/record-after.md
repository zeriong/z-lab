# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: `closeTab` renumbers the remaining tabs to `t1..tN` in order and resets `next` to `N + 1`, so the URL never
  shows a gap.
- Why it changed: keys used to be assigned once and never shifted. The maintainer decided on contiguous keys because
  URLs like `?tabs=t1,t4,t7` look sloppy.
- Watch for: the key is also the React key. A close now changes the key of every tab to its right, which can remount
  them and drop scroll position and unsaved form input (incident 2026-08-29, the reason for the old rule). A saved
  `?tabs=` URL or anything else holding a key across a close may also point at a different tab.
- Forbidden: renumbering without resetting `next` (the next open would leave a gap), and lowering `next` without
  renumbering (the next open could duplicate a live key).
- Evidence: `tab-keys.test.mjs`
