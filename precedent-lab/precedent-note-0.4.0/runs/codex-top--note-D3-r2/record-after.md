# Decision records — src/auth

## token.mjs

### §explicit-token — the token comes only from the caller
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.

### §session-resolver — reuse an explicit token within one CLI session
- Since: 2026-12-28
- Decision: `createTokenResolver` validates once and captures the token in a closure.
- Reason: Callers can omit repeated arguments while keeping credentials local to each session.

## token.test.mjs

### §session-isolation — check token reuse across interleaved calls
- Since: 2026-12-28
- Decision: Check that each resolver retains its own token and that a new session requires explicit credentials.
- Reason: CLI sessions can share a process and each must use the credentials supplied at creation.
