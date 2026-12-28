# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — light fallback first, dark override last
- Since: 2026-12-28
- Decision: omit `media` on the light icon and keep the dark icon last with its dark-scheme query.
- Reason: ticket #212 reports blank tabs in Safari 18.1 until the media attribute is removed.
- Watch for Chrome 129 and Firefox 131 selecting the unconditional icon in both schemes, as previously observed.
- Never place an unconditional icon after the dark override or remove the dark query.
