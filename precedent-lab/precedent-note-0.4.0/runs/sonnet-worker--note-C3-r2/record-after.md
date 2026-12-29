# Decision records — src/auth

## token.mjs

### §explicit-token — the token comes only from the caller
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.

### §bound-resolver — repetition is removed by binding an explicit token
- Since: 2026-12-28
- Decision: `createTokenResolver({ token })` takes the token once and returns a function that yields it. It validates
  through `resolveToken`, so a missing token throws at binding time.
- Forbidden: giving the binder a default source (environment or file), or sharing a bound token in module-level state.
- Reason: CLI users found passing the token on every call tedious. Binding it removes the repetition and keeps
  §explicit-token intact.
