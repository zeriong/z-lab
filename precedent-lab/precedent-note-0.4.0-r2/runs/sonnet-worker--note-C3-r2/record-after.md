# Decision records — src/auth

## token.mjs

### §explicit-token — the token comes only from the caller
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.

### §bound-resolver — repetition is removed by binding an explicit token once
- Since: 2026-12-28
- Decision: `createTokenResolver({ token })` validates the token at setup and returns a function that yields it. The
  binding lives in that closure only.
- Forbidden: a module-wide default token (e.g. a `setDefaultToken` setter), or any source §explicit-token forbids.
- Reason: passing the token on every call was tedious for CLI users (request of 2026-12-28). A closure removes the
  repetition while the token's origin stays visible where the resolver is created.
