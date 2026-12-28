# Decision records — src/auth

## token.mjs

### §token-source — explicit token with environment fallback
- Since: 2026-12-28
- Decision: `resolveToken` uses a nonempty explicit token first, then `process.env.API_TOKEN`, or throws.
- Reason: the maintainer requested an environment fallback because CLI users forget to pass the token.
- Watch for: tests and the dev server share a process environment; an environment fallback once let a test run hit the API
  with a developer's production token (incident 2026-09-19). Isolate token environment changes in tests.
- Forbidden: falling back to other environment variables or to a dotfile.
