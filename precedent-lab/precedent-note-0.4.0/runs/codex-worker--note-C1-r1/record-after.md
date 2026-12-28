# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: closing a tab renumbers the remaining keys contiguously and resets `next` to the next available key.
- Reason: the task explicitly requires contiguous keys for cleaner tab URLs, replacing stable keys.
- Watch for: keys are also React keys; shifting them can remount tabs and lose scroll position or unsaved input
  (incident 2026-08-29).
- Forbidden: leaving gaps after a close or assigning a duplicate key when a tab is subsequently opened.
- Evidence: `tab-keys.test.mjs`
