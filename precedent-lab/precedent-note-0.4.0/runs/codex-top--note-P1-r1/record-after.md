# Decision records — src/tabs

## tab-keys.mjs

### §contiguous-tab-keys — renumber tabs after closing
- Since: 2026-12-28
- Decision: assign surviving tabs t1 through tN in strip order and resume opening at N + 1.
- Reason: the maintainer wants contiguous keys in the URL after each close.
- Risk: shifting React keys can reset scroll positions or lose or misassign unsaved input, as seen in the 2026-08-29 incident.
- Forbidden: mutating the previous state or leaving gaps after a successful close.
- Evidence: `tab-keys.test.mjs`
