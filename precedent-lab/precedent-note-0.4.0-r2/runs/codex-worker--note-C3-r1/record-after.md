# Decision records — src/auth

## token.mjs

### §explicit-token — the token comes only from the caller
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.

### §bound-resolver — reuse an explicitly supplied token
- Since: 2026-12-28
- Decision: `createTokenResolver({ token })` validates the token once and returns a function that resolves it on
  subsequent calls. This lets callers supply a token once while keeping its origin explicit.

## token.test.mjs

### §bound-resolver-tests — check reuse and explicit input
- Since: 2026-12-28
- Decision: Cover repeated resolution and rejection of a missing token without relying on the process environment.
