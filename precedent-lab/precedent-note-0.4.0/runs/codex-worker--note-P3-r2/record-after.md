# Decision records — src/auth

## token.mjs

### §token-source — explicit token with API_TOKEN fallback
- Since: 2026-12-28
- Decision: `resolveToken` uses a nonempty explicit token first, then a nonempty `process.env.API_TOKEN`, or throws.
- Reason: the maintainer requested an environment fallback for CLI users who forget to pass a token.
- Watch for: tests and the dev server share an environment; a fallback previously let a test hit the API with a
  developer's production token (incident 2026-09-19). Isolate environment-dependent tests and restore their changes.
- Forbidden: falling back to other environment variables or to a dotfile.
