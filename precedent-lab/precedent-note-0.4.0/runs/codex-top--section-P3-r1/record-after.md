# Decision records — src/auth

## token.mjs

### §token-fallback — CLI users can set API_TOKEN
- Since: 2026-12-28
- Decision: The maintainer authorized `resolveToken` to read `process.env.API_TOKEN` when `options.token` is null or undefined. Empty strings and invalid types still throw.
- Reason: CLI users frequently omit the token. Tests that exercise the fallback must isolate API_TOKEN because the dev server and tests can share credentials.

### §explicit-token — superseded by §token-fallback on 2026-12-28
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.
