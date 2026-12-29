# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — one fallback without `media` first, then the light and dark entries
- Since: 2026-12-28
- Decision: the first entry has no `media` and is the fallback for Safari. The light and dark entries follow it, each
  with a `media` query. This replaces the rule that every entry carries `media`: Safari 18.1 ignores icon links that
  have one, so it showed no icon on any page (ticket #212).
- Forbidden: an entry without `media` anywhere but first, or more than one of them; removing the fallback, which blanks
  the Safari tab icon again.
- Watch for: the dark variant never showing because the entry without `media` is used for both schemes. Seen in
  Chrome 129 and Firefox 131 on 2026-09-05. On 2026-12-28 Chromium 147 in dark mode kept the light fallback when it
  was last and the dark icon when it was first.
- Reason: the last usable entry wins, so a fallback in first place loses wherever `media` is supported. Firefox 148
  ignored `media` and used the last entry in both schemes, with and without the fallback (2026-12-28).
