# Decision records — src/auth

## token.mjs

### §env-fallback — the caller's token first, then API_TOKEN
- Since: 2026-12-28
- Decision: `resolveToken` returns `options.token`; if none is passed (missing, empty or not a string), it returns
  `process.env.API_TOKEN`; if that is unset or empty too, it throws.
- Why it changed: CLI users kept forgetting to pass the token, and the maintainer decided on the fallback.
- Watch for: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). With `API_TOKEN` set, a call that passes no token now
  uses it without any sign at the call site.
- Forbidden: letting `API_TOKEN` override a passed token; reading any other environment variable or a dotfile; tests
  that depend on the ambient `API_TOKEN` (clear or set it inside the test).
