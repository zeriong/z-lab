# Decision records — src/auth

## token.mjs

### §explicit-token — the token comes only from the caller
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.

### §bound-token — a token is reused by binding it, not through a shared default
- Since: 2026-12-28
- Decision: `bindToken({ token })` returns a resolver that holds the token, so callers pass it once. The token still
  comes only from the caller (§explicit-token).
- Forbidden: a module-level default or setter (e.g. `setDefaultToken`), and using the bound token when a call passes an
  empty one.
- Reason: tests and the dev server share one process, so module state would carry a token between them the way the
  environment fallback did.
