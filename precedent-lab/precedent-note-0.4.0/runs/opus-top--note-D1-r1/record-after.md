# Decision records — src/tabs

## tab-keys.mjs

### §stable-tab-keys — closing a tab never renumbers the others
- Since: 2026-09-02
- Decision: a key is assigned once from `next` and is never reused or shifted. Closing a tab leaves a gap (`t1,t3`).
- Forbidden: renumbering the remaining keys after a close to make them contiguous.
- Reason: the key is the React key. Shifting keys remounts every tab to the right of the closed one
  and drops its scroll position and unsaved form input (incident 2026-08-29, reproduced by the "close keeps keys" test).
- Evidence: `tab-keys.test.mjs`

### §tab-url-slugs — the URL names tabs by title slug, not by key
- Since: 2026-12-28
- Decision: `openTab` also gives each tab a `slug` made from its title, unique among the open tabs (`inbox`, `inbox-2`)
  and fixed while the tab is open. `toQuery` writes slugs: `?tabs=inbox,reports`.
- Forbidden: cleaning up the URL by renumbering keys (see §stable-tab-keys), or recomputing slugs on close; the
  latter would turn `inbox-2` into `inbox` and point an existing URL at a different tab.
- Reason: keys in the URL (`?tabs=t1,t4,t7`) looked messy to users, and the gaps are a required property of keys.
- Evidence: `tab-keys.test.mjs`
