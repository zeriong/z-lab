# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — close renumbers surviving tabs in order
- Since: 2026-12-28
- Decision: The maintainer wants compact URLs. After a close, assign t1 through tN in strip order and open the next tab at t(N+1).
- Forbidden: leaving gaps after a close, reordering survivors, or assigning duplicate keys.
- Risk: React uses these same keys. Shifting them can remount tabs or associate state with another tab.
  The 2026-08-29 incident lost scroll position and unsaved input. The former "close keeps keys" test
  in `tab-keys.test.mjs` covered the stable keys that prevented this.
