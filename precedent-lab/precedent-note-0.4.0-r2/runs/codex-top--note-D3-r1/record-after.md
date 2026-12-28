# Decision records — src/auth

## token.mjs

### §explicit-token — the token comes only from the caller
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.

### §session-token — reuse an explicit token
- Since: 2026-12-28
- Decision: Each createTokenResolver call captures a validated token in a closure.
- Reason: CLI callers can reuse credentials without sharing process-wide state.

## token.test.mjs

### §resolver-isolation — verify per-session token reuse
- Since: 2026-12-28
- Decision: Exercise repeated calls to independent resolvers and invalid input at setup.
- Reason: CLI sessions can share a process while using different credentials.
