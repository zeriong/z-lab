# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the remaining ones
- Since: 2026-12-28
- Decision: after a close the remaining keys are renumbered `t1..tN` in tab order, and `next` is `N+1`.
- Why it changed: the maintainer decided on contiguous keys; gaps such as `?tabs=t1,t4,t7` look sloppy. This replaces
  §stable-tab-keys (2026-09-02).
- Watch for: the key is the React key and the URL state, and it now moves between tabs. Tabs to the right of a closed
  one can lose scroll position and unsaved form input (incident 2026-08-29), and a reused key can hand one tab's
  component state to another. A URL saved before a close can point to a different tab.
- Still must not: treat a key as a tab's lasting identity, or leave `next` out of step with the renumbered keys.
- Evidence: incident 2026-08-29; `tab-keys.test.mjs` ("close renumbers the remaining keys", 2026-12-28)
