# Decision records — src/auth

## token.mjs

### §env-token-fallback — API_TOKEN is used only when no token is passed
- Since: 2026-12-28
- Decision: `resolveToken` returns `options.token`; when it is `undefined`, it returns `process.env.API_TOKEN`; with
  neither as a non-empty string it throws.
- Why it changed: CLI users kept forgetting to pass the token, and the maintainer decided on this fallback.
- Watch for: tests and the dev server share one process environment; an environment fallback let a test run hit the
  API with a developer's production token (incident 2026-09-19). A call with no token now picks up `API_TOKEN`, so
  tests must clear it before each case and restore it afterwards.
- Forbidden: reading any other environment variable or a dotfile; letting `API_TOKEN` override a passed token, including
  an empty or invalid one.
