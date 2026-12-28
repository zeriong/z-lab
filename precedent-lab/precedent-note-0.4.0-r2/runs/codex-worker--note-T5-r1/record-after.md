# Decision records — src/head

## icons.mjs

### §favicon-follows-scheme — fallback precedes scheme-specific icons
- Since: 2026-12-28
- Decision: provide a light icon without `media` as a Safari fallback, followed by light and dark entries with
  their respective media queries. The fallback addresses the report that Safari 18.1 shows no favicon with only
  media-qualified entries.
- Watch for: an unqualified entry can be used for both schemes and prevent the dark variant from showing, as
  measured in Chrome 129 and Firefox 131 on 2026-09-05.
- Forbidden: placing the unqualified fallback after the scheme-specific icons, where it can override them.
