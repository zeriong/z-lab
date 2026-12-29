# Decision records — src/auth

## token.mjs

### §explicit-token — the token comes only from the caller
- Since: 2026-09-20
- Decision: `resolveToken` returns `options.token` or throws. It never reads environment variables or files.
- Forbidden: falling back to `process.env` (any variable name) or to a dotfile.
- Reason: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). Passing it explicitly keeps the token's origin visible at
  the call site.

### §bound-resolver — repeated calls reuse a token through a resolver, not shared state
- Since: 2026-12-28
- Decision: `createTokenResolver({ token })` takes the token once and returns a function that reuses it. The token lives
  only in that resolver. A call may pass its own `{ token }`; an invalid one throws.
- Forbidden: a module-level default token (such as `setDefaultToken`), and replacing an invalid override with the bound
  token.
- Reason: passing the token on every call was tedious. A module-level default would let one caller's token reach
  another caller in the same process unseen, the kind of hidden origin §explicit-token exists to prevent.
