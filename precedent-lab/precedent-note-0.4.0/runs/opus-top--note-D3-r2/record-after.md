# Decision records — src/auth

## token.mjs

### §explicit-token — the token comes only from the caller
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.

### §bound-token — reuse is bound per resolver, never process-wide
- Since: 2026-12-28
- Decision: `bindToken({ token })` takes the token once and returns a resolver that holds it. A per-call `token`
  overrides it, and an empty per-call `token` throws.
- Forbidden: a module-level default token (e.g. `setDefaultToken`), and falling back to the bound token when a call
  names an empty one.
- Reason: passing the token on every call was tedious for CLI users. Tests and the dev server share one process, so a
  module-level default would bring back the risk §explicit-token guards against.
