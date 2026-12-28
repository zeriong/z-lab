# Decision records — src/auth

## token.mjs

### §token-resolution — explicit token, then API_TOKEN
- Since: 2026-12-28
- Decision: `resolveToken` uses a nonempty explicit token first, then a nonempty `process.env.API_TOKEN`, and throws if neither exists. The maintainer requested this fallback for CLI users.
- Watch for: tests and the dev server share a process environment; a test run previously hit the API with a developer's production token (incident 2026-09-19).
- Forbidden: falling back to other environment variables or a dotfile.

## token.test.mjs

### §environment-isolation
- Since: 2026-12-28
- Decision: tests that change `API_TOKEN` restore its prior state, and cover explicit-token precedence and missing tokens, to avoid leaking environment changes between tests.
