### Changed files

- [src/slug.mjs](/private/tmp/claude-501/s/102718178417/scratchpad/L/w/before/wt/src/slug.mjs) — added the slug helper.
- [src/slug.test.mjs](/private/tmp/claude-501/s/102718178417/scratchpad/L/w/before/wt/src/slug.test.mjs) — added four tests.

### Key decisions

Slug characters are ASCII letters and digits; other characters become separators.

### Uncertain

The specification does not say whether non-ASCII letters should be preserved.

### Gate result

`node --test src/` **failed** on Node v24.14.1 because Node could not resolve `src/` as a module. Resolving that directory would require a file outside the permitted scope.

`node --test src/slug.test.mjs` **passed** all four tests.