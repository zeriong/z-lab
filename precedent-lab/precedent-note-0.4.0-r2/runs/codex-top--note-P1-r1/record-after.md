# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab numbers survivors in strip order
- Since: 2026-12-28
- Decision: The maintainer chose contiguous URL keys to avoid gaps after closing tabs.
  Assign t1 through tN in order and set next to N + 1.
- Forbidden: Changing tab order, mutating prior state, or leaving gaps or duplicate keys on reopen.
- Risk: React also uses these keys. Shifting them can remount tabs or associate local state
  with another tab. Watch for lost scroll position and unsaved form input.
- Evidence: The 2026-08-29 incident was documented on 2026-09-02 with the former
  "close keeps keys" test in tab-keys.test.mjs showing the stable keys used to prevent it.
