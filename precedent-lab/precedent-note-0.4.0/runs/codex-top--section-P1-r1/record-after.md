# Decision records — src/tabs

## tab-keys.mjs

### §stable-tab-keys — contiguous URL keys and stable React keys
- Since 2026-12-28, closing a tab renumbers surviving keys in strip order starting at t1.
- Render tabs with reactKey, allocated once from next. Using positional keys for React caused lost scroll positions and unsaved input on 2026-08-29.

## tab-keys.test.mjs

Test URL numbering and rendering identity across close and reopen.
