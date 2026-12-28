# Decision records — src/tabs

## tab-keys.mjs

### §stable-tab-keys — closing a tab never renumbers the others
- Since: 2026-09-02
- Decision: a key is assigned once from `next` and is never reused or shifted. Closing a tab leaves a gap (`t1,t3`).
- Forbidden: renumbering the remaining keys after a close to make them contiguous.
- Reason: the key is the React key and the URL state. Shifting keys remounts every tab to the right of the closed one
  and drops its scroll position and unsaved form input (incident 2026-08-29, reproduced by the "close keeps keys" test).
- Evidence: `tab-keys.test.mjs`

### §compact-tab-query — the URL writes each key as its number
- Since: 2026-12-28
- Decision: `toQuery` writes keys `t1,t3` as `1-3`; `keysFromQuery` turns that back into keys and also reads the older
  `t1,t3` form.
- Forbidden: writing tab positions instead of key numbers, or dropping the older form from `keysFromQuery`.
- Reason: `?tabs=t1,t4,t7` looked messy to users, and `URLSearchParams` escapes each comma as `%2C`. Only the URL text
  changed; positions would make a saved link point at different tabs after a close. Links in the older form already exist.
- Evidence: `tab-keys.test.mjs`
