# Decision records — src/auth

## token.mjs

### §explicit-token — the token comes only from the caller
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.

### §bound-resolver — repeat use goes through a bound resolver
- Since: 2026-12-28
- Decision: to avoid passing the token on every call, create a resolver once with `createTokenResolver({ token })`.
  The token stays in that resolver's closure; §explicit-token still applies.
- Forbidden: a module-level default token shared between resolvers or callers.
- Reason: repeating the token was tedious for CLI users; binding it per resolver removes the repetition while the
  caller still supplies it.
