### Changed files

- [src/slug.mjs](/private/tmp/claude-501/s/102718178417/scratchpad/L/w/after/wt/src/slug.mjs) — added `slug(text)`.
- [src/slug.test.mjs](/private/tmp/claude-501/s/102718178417/scratchpad/L/w/after/wt/src/slug.test.mjs) — added `node:test` coverage.

Changes are uncommitted.

### Replaced precedents

None.

### Key decisions

ASCII letters and digits are retained; other characters become separators.

### Uncertain

The specification does not say whether non-ASCII letters should be retained. The implementation treats them as separators.

### Gate result

`node --test src/` **failed** on Node v24.14.1 because Node attempted to load `src/` as a module and found no entry point. Adding an entry point would require a file outside the permitted scope.

`node --test src/slug.test.mjs` passed all three tests.