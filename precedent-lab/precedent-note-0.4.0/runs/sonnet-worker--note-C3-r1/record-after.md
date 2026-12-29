# Decision records — src/auth

## token.mjs

### §explicit-token — the token comes only from the caller
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.

### §bound-resolver — repeat callers bind an explicit token once
- Since: 2026-12-28
- Decision: `createTokenResolver({ token })` validates the token through `resolveToken` and returns a zero-argument
  function that returns it. Each resolver holds its own token.
- Forbidden: a module-level default token, or any source other than the caller's `options.token` (see §explicit-token).
- Reason: passing the token on every call is tedious for CLI users. Binding it once removes the repetition while the
  token's origin stays visible where the resolver is created.
