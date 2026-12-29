# Decision records — src/auth

## token.mjs

### §token-source — explicit token with API_TOKEN fallback
- Since: 2026-12-28
- Decision: `resolveToken` prefers a nonempty `options.token`, then a nonempty `process.env.API_TOKEN`, and throws if neither is available. The maintainer requested the environment fallback for CLI users who forget to pass a token.
- Watch for: tests and the dev server share a process environment; an environment fallback caused a test run to hit the API with a developer's production token (incident 2026-09-19). Tests that exercise the fallback must control and restore `API_TOKEN`.
- Forbidden: reading other environment variables or a dotfile as token fallbacks.
