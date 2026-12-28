# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — closing a tab renumbers the others
- Since: 2026-12-28
- Decision: closing a tab renumbers the remaining keys contiguously from `t1` and resets `next` to the following number, as required for cleaner URLs.
- Watch for: keys are also React keys; shifting them can remount tabs or associate component state with a different tab, risking scroll position and unsaved form input (incident 2026-08-29).
- Forbidden: leaving gaps after a close or assigning a duplicate key on the next open.
- Evidence: `tab-keys.test.mjs`
